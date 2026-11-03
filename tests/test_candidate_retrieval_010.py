"""Research 010: unit tests for synthetic candidate retrieval, NOT Google parity."""
import unittest

from implementations.candidate_retrieval_010 import (
    CandidateIndex, CanonicalDocument, recall_at_k, tokenize,
)
from implementations.indexing_pipeline_007 import (
    Batch, ObservedPage, IndexingExperiment,
)
from implementations.link_graph_004 import Link
from implementations.crawl_render_008 import CrawlRenderExperiment, ResponseFixture

A = "https://demo.test/search"
B = "https://demo.test/page"
C = "https://demo.test/garden"
D = "https://demo.test/unused"
OLD = "http://demo.test/old"
T = "2026-11-03T09:00:00+00:00"


def doc(url, body, title="", anchors=(), lang="en", pr=None):
    return CanonicalDocument(url, body, title, anchors, lang, pr)


def sample():
    return CandidateIndex([
        doc(A, "search engines crawl and index documents and crawl website pages", "Search indexing", ("index search",), pr=0.1),
        doc(B, "graph algorithms estimate significance from hyperlinks", "Link graph", ("search navigation",), pr=0.7),
        doc(C, "plants photosynthesize sunlight to make sugar", "Botanical garden", pr=0.2),
    ])


class CandidateRetrieval010Tests(unittest.TestCase):
    def test_tokenization_unicode_nfkc(self):
        self.assertEqual(tokenize("Ｆｕｌｌｗｉｄｔｈ CAFÉ Гугл 검색"),
                         ("fullwidth", "café", "гугл", "검색"))

    def test_empty_query(self):
        a = sample().search("!? ,.  ")
        self.assertEqual(a.total_candidates, 0)
        self.assertEqual(a.terms, ())

    def test_no_match(self):
        self.assertEqual(sample().search("quantum vacuum").results, ())

    def test_or_union(self):
        a = sample().search("crawl graph")
        self.assertEqual({c.url for c in a.results}, {A, B})

    def test_and_intersection(self):
        a = sample().search("crawl graph", mode="AND")
        self.assertEqual(a.results, ())
        b = sample().search("search index", mode="AND")
        self.assertEqual(tuple(r.url for r in b.results), (A,))

    def test_anchor_only_retrieval(self):
        a = CandidateIndex([doc(A, "no shared tokens", anchors=("secret anchor label",)),
                            doc(B, "no shared tokens")])
        self.assertEqual(tuple(r.url for r in a.search("secret").results), (A,))
        self.assertEqual(a.search("secret").results[0].contributions[0].field, "anchor")

    def test_title_only_retrieval(self):
        a = CandidateIndex([doc(A, "unrelated body", title="Hydrology")])
        self.assertEqual(a.search("hydrology").results[0].url, A)

    def test_title_field_weight(self):
        a = CandidateIndex([doc(A, "unrelated", "neutrino"), doc(B, "neutrino", "unrelated")])
        self.assertEqual(a.search("neutrino").results[0].url, A)

    def test_field_weight_sensitivity_explicit(self):
        docs = [doc(A, "some words", "signal"), doc(B, "signal", "some words")]
        a = CandidateIndex(docs)
        b = CandidateIndex(docs, field_weights={"title": 0, "body": 3, "anchor": 0})
        self.assertEqual(a.search("signal").results[0].url, A)
        self.assertEqual(b.search("signal").results[0].url, B)

    def test_phrase_contiguous_in_body(self):
        a = CandidateIndex([doc(A, "search indexing engine"),
                            doc(B, "search production indexing engine")])
        self.assertEqual(tuple(r.url for r in a.search("search indexing", phrase=True).results), (A,))

    def test_phrase_respects_query_order(self):
        a = sample()
        self.assertFalse(a.search("graph link", phrase=True).results)
        self.assertEqual(a.search("link graph", phrase=True).results[0].url, B)

    def test_phrase_not_spanning_title_body(self):
        a = CandidateIndex([doc(A, "engine", title="search")])
        self.assertFalse(a.search("search engine", phrase=True).results)

    def test_phrase_not_spanning_anchor_segments(self):
        a = CandidateIndex([doc(A, "irrelevant", anchors=("blue", "sky"))])
        self.assertFalse(a.search("blue sky", phrase=True).results)
        b = CandidateIndex([doc(A, "irrelevant", anchors=("blue sky",))])
        self.assertTrue(b.search("blue sky", phrase=True).results)

    def test_phrase_with_repeated_terms(self):
        a = CandidateIndex([doc(A, "one one two"), doc(B, "one two")])
        self.assertEqual(tuple(x.url for x in a.search("one one", phrase=True).results), (A,))

    def test_repeated_query_tokens_do_not_double_count(self):
        a = sample()
        self.assertEqual(a.search("crawl").results[0].matched_terms, a.search("crawl crawl").results[0].matched_terms)
        self.assertEqual(a.search("crawl").results[0].score, a.search("crawl crawl").results[0].score)

    def test_idf_rare_term_higher_than_common(self):
        a = CandidateIndex([doc(A, "common rare"), doc(B, "common"), doc(C, "common")])
        self.assertGreater(a._idf("rare"), a._idf("common"))

    def test_tf_and_bm25_contributions(self):
        a = CandidateIndex([doc(A, "apple apple apple"), doc(B, "apple")], b=0)
        result = a.search("apple")
        self.assertGreater(next(x for x in result.results if x.url == A).score,
                           next(x for x in result.results if x.url == B).score)
        self.assertEqual(next(x for x in result.results if x.url == A).contributions[0].frequency, 3)

    def test_bm25_length_normalization(self):
        a = CandidateIndex([doc(A, "apple"), doc(B, "apple plus a great many words in another topic")])
        self.assertEqual(a.search("apple").results[0].url, A)

    def test_pagerank_not_blended(self):
        a = CandidateIndex([doc(A, "index", pr=0.01), doc(B, "index", pr=0.99)])
        matches = a.search("index").results
        self.assertEqual([r.url for r in matches], sorted([A, B]))
        self.assertEqual(next(r for r in matches if r.url == B).pagerank_proxy, 0.99)

    def test_deterministic_input_order(self):
        docs = [doc(A, "same term"), doc(B, "same term")]
        self.assertEqual(CandidateIndex(docs).search("term"), CandidateIndex(reversed(docs)).search("term"))

    def test_topk_and_total(self):
        answer = sample().search("search graph", top_k=1)
        self.assertEqual(len(answer.results), 1)
        self.assertEqual(answer.total_candidates, 2)

    def test_language_filter(self):
        a = CandidateIndex([doc(A, "search", lang="en"), doc(B, "search", lang="ko")])
        self.assertEqual([x.url for x in a.search("search", language="ko").results], [B])
        self.assertEqual(len(a.search("search", language="fr").results), 0)

    def test_korean_russian_exact_terms(self):
        a = CandidateIndex([doc(A, "검색 결과 페이지", lang="ko"), doc(B, "поисковая выдача", lang="ru")])
        self.assertEqual(a.search("검색").results[0].url, A)
        self.assertEqual(a.search("выдача").results[0].url, B)

    def test_replace_documents_removes_stale_postings(self):
        idx = CandidateIndex([doc(A, "old keyword"), doc(B, "new keyword")])
        idx.replace_documents([doc(A, "fresh content"), doc(B, "new keyword")])
        self.assertEqual(idx.search("old").results, ())
        self.assertEqual(idx.search("fresh").results[0].url, A)

    def test_rebuild_empty(self):
        idx = sample()
        idx.replace_documents([])
        self.assertEqual(idx.search("crawl").total_documents, 0)
        self.assertEqual(idx.search("crawl").results, ())

    def test_duplicate_url_rejected_no_mutation(self):
        idx = sample()
        with self.assertRaises(ValueError):
            idx.replace_documents([doc(A, "foo"), doc(A, "bar")])
        self.assertTrue(idx.search("crawl").results)

    def test_invalid_configuration(self):
        with self.assertRaises(ValueError): CandidateIndex(k1=0)
        with self.assertRaises(ValueError): CandidateIndex(b=1.5)
        with self.assertRaises(ValueError): CandidateIndex(field_weights={"body": 1})
        with self.assertRaises(ValueError): CandidateIndex([doc(A, "some", pr=float("inf"))])
        with self.assertRaises(ValueError): sample().search("hi", mode="random")
        with self.assertRaises(ValueError): sample().search("hi", top_k=0)

    def test_recall_at_k(self):
        idx = sample()
        m = recall_at_k(idx, {"crawl": {A}, "graph": {B, C}, "unknown": set()}, k=3)
        self.assertEqual(m, {"crawl": 1.0, "graph": 0.5})

    def test_state_integration_excludes_301_alias_and_duplicate(self):
        text = "an extensive document about indexing and retrieval for a search engine"
        html = f"<main>{text}</main>"
        e = IndexingExperiment()
        state = e.ingest(Batch(T, (
            ObservedPage(A, html, canonical_to=A, in_sitemap=True),
            ObservedPage(B, html, canonical_to=A),
            ObservedPage(OLD, status=301, redirect_to=A),
            ObservedPage(C, "<main>plants and gardens grow</main>", language="en"),
        ), (Link(C, B, anchor="research anchor"),)))
        idx = CandidateIndex.from_index_state(state, titles={A:"Research indexing"})
        self.assertEqual(set(idx.documents), {A,C})
        self.assertNotIn(B, idx.documents)
        self.assertNotIn(OLD, idx.documents)
        self.assertEqual(idx.search("indexing").results[0].url, A)
        self.assertEqual(idx.search("research").results[0].url, A)

    def test_state_integration_tracks_changed_canonical(self):
        txt = "a full educational demonstration of crawl and processing system"
        h = lambda x: f"<main>{x}</main>"
        exp = IndexingExperiment()
        first = exp.ingest(Batch(T, (
            ObservedPage(A, h(txt), canonical_to=A),
            ObservedPage(B, h(txt), canonical_to=A),
        )))
        self.assertEqual(set(CandidateIndex.from_index_state(first).documents), {A})
        second = exp.ingest(Batch("2026-11-04T09:00:00+00:00", (
            ObservedPage(B, h("A completely different page on ocean kayaking"), canonical_to=B),
        )))
        idx = CandidateIndex.from_index_state(second)
        self.assertEqual(set(idx.documents), {A,B})
        self.assertEqual(idx.search("kayaking").results[0].url, B)

    def test_render_queue_delays_retrieval(self):
        exp = CrawlRenderExperiment(render_delay=2)
        exp.set_fixture(ResponseFixture(A, html="<main>unique searchable foobar documentation</main>"))
        exp.discover(A)
        exp.step(0)
        self.assertIsNone(exp.index_state)
        exp.step(1)
        self.assertIsNone(exp.index_state)
        exp.step(2)
        idx = CandidateIndex.from_index_state(exp.index_state)
        self.assertEqual(idx.search("foobar").results[0].url, A)


if __name__ == '__main__':
    unittest.main()
