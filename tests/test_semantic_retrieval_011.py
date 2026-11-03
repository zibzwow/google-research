"""Research 011: deterministic *local* retrieval hypotheses; not Google model tests."""
import math
import unittest

from implementations.candidate_retrieval_010 import CanonicalDocument, CandidateIndex
from implementations.semantic_retrieval_011 import (
    QueryPlanner, RewriteRule, InjectedVectorSource, HybridCandidateRetriever,
    normalize, identifiers, has_exact_identifier, script_hints, recall_at_k,
)

BASE = 'https://lab.test/'
D301, D302, DKO, DID, DVN, DSELF, DOTHER, DA1, DA11, DJS, DJAVA = (
    BASE+x for x in ('301','302','ko','id','vi','self','other','alpha1','alpha11','javascript','java-island'))
DOCS = (
    CanonicalDocument(D301, 'Nginx 301 redirect configuration for websites', 'Permanent HTTP redirect', language='en'),
    CanonicalDocument(D302, 'Temporary HTTP 302 redirect tutorial with examples', 'Temporary move', language='en'),
    CanonicalDocument(DKO, 'Nginx 301 영구 리디렉션 설정 방법', '영구 리디렉션', language='ko'),
    CanonicalDocument(DID, 'Panduan pengalihan permanen HTTP 301 menggunakan Nginx', language='id'),
    CanonicalDocument(DVN, 'Hướng dẫn chuyển hướng vĩnh viễn 301 với Nginx', language='vi'),
    CanonicalDocument(DSELF, 'Picking up my own prescription refill at a pharmacy', language='en'),
    CanonicalDocument(DOTHER, 'Collecting prescription medicine for another person at a pharmacy', language='en'),
    CanonicalDocument(DA1, 'ALPHA-1 login guide and setup', language='en'),
    CanonicalDocument(DA11, 'ALPHA-11 login guide and setup', language='en'),
    CanonicalDocument(DJS, 'Fix JavaScript memory leak and garbage collection', language='en'),
    CanonicalDocument(DJAVA, 'Plan a hiking trip to Java island', language='en'),
)
RULES = (
    RewriteRule('r-permanent', 'permanent move', '301 redirect', 'curated:synthetic-011'),
    RewriteRule('r-id', 'mengalihkan halaman secara permanen', 'pengalihan permanen http 301', 'curated:synthetic-011'),
    RewriteRule('r-vi', 'chuyển hướng trang web vĩnh viễn', 'chuyển hướng vĩnh viễn 301', 'curated:synthetic-011'),
    RewriteRule('r-ko', 'nginx 영구 리디렉션', 'nginx 301 영구 리디렉션', 'curated:synthetic-011'),
)


def vector_source():
    # Values intentionally and visibly hand-authored for synthetic tests.
    return InjectedVectorSource({D301:(1,0,0), D302:(-1,0,0), DKO:(.9,.1,0),
                                 DID:(.88,.1,0), DVN:(.88,.1,0),
                                 DOTHER:(0,1,0), DSELF:(0,.3,.7),
                                 DJS:(0,0,1), DJAVA:(0,0,-1)},
                                {'how to change a page permanently':(1,0,0),
                                 'collect medicine for someone else':(0,1,0),
                                 'translate permanent redirect':(.95,.05,0)},
                                model_id='hand-authored-fixture-v1')


class QueryPlanner011Tests(unittest.TestCase):
    def test_normalize_unicode(self):
        self.assertEqual(normalize('ＡＬＰＨＡ-１'), 'alpha-1')

    def test_korean_script(self):
        self.assertIn('hangul', script_hints('nginx 영구 리디렉션'))
        self.assertIn('latin', script_hints('nginx 영구 리디렉션'))

    def test_thai_script(self):
        self.assertIn('thai', script_hints('ทดสอบ'))

    def test_cyrillic_script(self):
        self.assertIn('cyrillic', script_hints('редирект'))

    def test_identifier_exact(self):
        self.assertEqual(identifiers('ALPHA-1 ALPHA-11 ALPHA-1'), ('alpha-1','alpha-11'))
        self.assertTrue(has_exact_identifier('Name ALPHA-1 here', 'alpha-1'))
        self.assertFalse(has_exact_identifier('Name ALPHA-11 here', 'alpha-1'))

    def test_query_original_retained(self):
        q = QueryPlanner(RULES).plan('Nginx permanent move config', locale='en-US')
        self.assertEqual(q.variants[0].text, 'Nginx permanent move config')
        self.assertEqual(q.locale, 'en-US')

    def test_rewrite_explicit_provenance(self):
        q = QueryPlanner(RULES).plan('nginx permanent move configuration')
        self.assertEqual(q.variants[1].variant_id, 'r-permanent')
        self.assertEqual(q.variants[1].provenance, 'curated:synthetic-011')
        self.assertIn('301 redirect', q.variants[1].text)

    def test_no_multihop_rewrite(self):
        rules = (RewriteRule('one','alpha','beta','curated'),
                 RewriteRule('two','beta','gamma','curated'))
        q = QueryPlanner(rules).plan('alpha')
        self.assertEqual([v.text for v in q.variants], ['alpha','beta'])

    def test_no_rewrite_of_negated_term(self):
        q = QueryPlanner((RewriteRule('x','permanent redirect','301 redirect','curated'),)).plan('not permanent redirect')
        self.assertEqual(len(q.variants),1)
        self.assertEqual(q.negated_terms, ('permanent',))

    def test_protected_identifier_survives_rewrite(self):
        q = QueryPlanner((RewriteRule('drop','ALPHA-1','ALPHA-11','curated'),)).plan('ALPHA-1 login')
        self.assertEqual(len(q.variants),1)

    def test_protected_phrase_boundaries(self):
        q = QueryPlanner((RewriteRule('x','ALPHA-1','ALPHA-1 help','curated'),)).plan('ALPHA-11 login')
        self.assertEqual(len(q.variants),1)

    def test_no_variants_without_match(self):
        self.assertEqual(len(QueryPlanner(RULES).plan('unrelated query').variants),1)

    def test_variant_cap(self):
        p=QueryPlanner((RewriteRule('a','foo','one','a'),RewriteRule('b','foo','two','b')),max_variants=2)
        self.assertEqual(len(p.plan('foo').variants),2)

    def test_duplicate_rule_id_rejected(self):
        with self.assertRaises(ValueError):
            QueryPlanner((RewriteRule('x','a','b','p'),RewriteRule('x','c','d','p')))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): QueryPlanner().plan('')
        with self.assertRaises(ValueError): QueryPlanner(max_variants=0)
        with self.assertRaises(ValueError): RewriteRule('','','b','c')
        with self.assertRaises(ValueError): QueryPlanner().plan('ok',locale=3)


class VectorSource011Tests(unittest.TestCase):
    def test_query_cosine_order(self):
        r = vector_source().retrieve('how to change a page permanently',permitted_urls={D301,DKO,D302})
        self.assertEqual([x[0] for x in r], [D301,DKO])
        self.assertAlmostEqual(r[0][1],1.0)

    def test_noncanonical_vector_must_be_filtered(self):
        r = vector_source().retrieve('how to change a page permanently',permitted_urls={D302})
        self.assertEqual(r, ())

    def test_no_unknown_query_vector(self):
        self.assertEqual(vector_source().retrieve('not in model',permitted_urls={D301}),())

    def test_reject_zero_vector(self):
        with self.assertRaises(ValueError): InjectedVectorSource({'x':(0,0)}, {'q':(1,2)},model_id='x')

    def test_reject_dim_mismatch(self):
        with self.assertRaises(ValueError): InjectedVectorSource({'x':(1,2)}, {'q':(1,2,3)},model_id='x')

    def test_reject_inf_or_nan(self):
        with self.assertRaises(ValueError): InjectedVectorSource({'x':(math.nan,2)}, {},model_id='x')
        with self.assertRaises(ValueError): InjectedVectorSource({'x':(1,math.inf)}, {},model_id='x')

    def test_reject_empty_model_id(self):
        with self.assertRaises(ValueError): InjectedVectorSource({}, {},model_id='')

    def test_minimum_cosine_filter(self):
        r=vector_source().retrieve('collect medicine for someone else',permitted_urls={DSELF,DOTHER},minimum_cosine=.9)
        self.assertEqual([v[0] for v in r], [DOTHER])

    def test_reject_invalid_similarity(self):
        with self.assertRaises(ValueError): vector_source().retrieve('x',permitted_urls=set(),minimum_cosine=2)


class HybridRetrieval011Tests(unittest.TestCase):
    def setUp(self):
        self.index = CandidateIndex(DOCS)
        self.hybrid = HybridCandidateRetriever(self.index,planner=QueryPlanner(RULES),vector_source=vector_source(),
                document_tags={D301:('permanent','technical'),D302:('temporary','technical'),
                               DOTHER:('for-other',),DSELF:('for-self',)})

    def test_existing_lexical_baseline_unmodified(self):
        before=self.index.search('nginx 301').results
        self.hybrid.search('nginx 301')
        self.assertEqual(self.index.search('nginx 301').results,before)

    def test_rewrite_expands_candidates(self):
        raw=HybridCandidateRetriever(self.index).search('nginx permanent move configuration')
        plus=self.hybrid.search('nginx permanent move configuration')
        self.assertGreaterEqual(plus.total_after_filter,raw.total_after_filter)
        self.assertIn('rewrite',next(x for x in plus.candidates if x.url==D301).matched_sources)

    def test_vector_only_can_retrieve_no_lexical_overlap(self):
        raw=HybridCandidateRetriever(self.index).search('how to change a page permanently')
        hybrid=self.hybrid.search('how to change a page permanently',minimum_cosine=.95)
        self.assertNotIn(D301,{c.url for c in raw.candidates})
        self.assertIn(D301,{c.url for c in hybrid.candidates})
        self.assertEqual(next(c for c in hybrid.candidates if c.url==D301).matched_sources,('injected_vector',))

    def test_vector_source_model_provenance(self):
        r=self.hybrid.search('how to change a page permanently')
        d=next(c for c in r.candidates if c.url==D301)
        self.assertEqual(d.evidence[0].model_id,'hand-authored-fixture-v1')
        self.assertEqual(d.evidence[0].score_space,'cosine [-1, 1]')

    def test_no_duplicate_url_from_three_sources(self):
        vs=InjectedVectorSource({D301:(1,0)}, {'nginx permanent move configuration':(1,0)},model_id='hand-v1')
        r=HybridCandidateRetriever(self.index,planner=QueryPlanner(RULES),vector_source=vs).search('nginx permanent move configuration')
        self.assertEqual([c.url for c in r.candidates].count(D301),1)
        self.assertGreaterEqual(len(next(c for c in r.candidates if c.url==D301).evidence),2)

    def test_protected_identifier_filter(self):
        r=self.hybrid.search('ALPHA-1 login')
        self.assertIn(DA1,{c.url for c in r.candidates})
        self.assertNotIn(DA11,{c.url for c in r.candidates})
        self.assertEqual(next(c.excluded_reason for c in r.excluded if c.url==DA11),'protected_identifier_missing')

    def test_explicit_required_tag_role(self):
        r=self.hybrid.search('prescription pharmacy',required_tags=('for-other',))
        self.assertIn(DOTHER,{c.url for c in r.candidates})
        self.assertIn(DSELF,{c.url for c in r.excluded})

    def test_explicit_forbidden_tag(self):
        r=self.hybrid.search('redirect',forbidden_tags=('temporary',))
        self.assertIn(D302,{c.url for c in r.excluded})

    def test_optional_negation_heuristic(self):
        no_filter=self.hybrid.search('temporary not permanent redirect')
        opt_in=self.hybrid.search('temporary not permanent redirect',block_negated_terms=True)
        self.assertIn(D301,{c.url for c in no_filter.candidates})
        self.assertIn(D301,{c.url for c in opt_in.excluded})
        self.assertIn(D302,{c.url for c in opt_in.candidates})

    def test_language_filter(self):
        r=self.hybrid.search('nginx 301',document_language='ko')
        self.assertEqual([c.url for c in r.candidates],[DKO])

    def test_indonesian_rewrite(self):
        r=self.hybrid.search('cara mengalihkan halaman secara permanen nginx')
        self.assertIn(DID,{c.url for c in r.candidates})
        self.assertIn('rewrite',next(c for c in r.candidates if c.url==DID).matched_sources)

    def test_vietnamese_rewrite(self):
        r=self.hybrid.search('chuyển hướng trang web vĩnh viễn nginx')
        self.assertIn(DVN,{c.url for c in r.candidates})

    def test_korean_mixed_script(self):
        r=self.hybrid.search('nginx 영구 리디렉션')
        self.assertIn(DKO,{c.url for c in r.candidates})
        self.assertIn('hangul',r.plan.scripts)

    def test_results_limited(self):
        r=self.hybrid.search('redirect',top_k=1)
        self.assertEqual(len(r.candidates),1)
        self.assertGreaterEqual(r.total_after_filter,1)

    def test_source_priority_is_not_mixed_score(self):
        r=self.hybrid.search('how to change a page permanently')
        self.assertIn('SOURCE PRIORITY ONLY; no calibrated cross-source ranking',r.diagnostics)
        self.assertTrue(all(e.score_space in ('BM25-like R010 score','cosine [-1, 1]')
                            for c in r.candidates for e in c.evidence))

    def test_vectors_to_absent_docs_ignored(self):
        vs=InjectedVectorSource({'https://other.test/absent':(1,0)}, {'query unknown':(1,0)},model_id='hand')
        h=HybridCandidateRetriever(self.index,vector_source=vs)
        self.assertEqual(h.search('query unknown').total_after_filter,0)

    def test_bad_document_tag_unknown(self):
        with self.assertRaises(ValueError): HybridCandidateRetriever(self.index,document_tags={'bad-url':('foo',)})

    def test_invalid_query_or_limits(self):
        with self.assertRaises(ValueError): self.hybrid.search('')
        with self.assertRaises(ValueError): self.hybrid.search('x',top_k=0)
        with self.assertRaises(ValueError): self.hybrid.search('x',per_source_limit=0)
        with self.assertRaises(ValueError): self.hybrid.search('x',document_language=4)

    def test_recall_uses_explicit_gold_only(self):
        h=HybridCandidateRetriever(self.index,vector_source=vector_source())
        vals=recall_at_k(h,{'how to change a page permanently':{D301},'no judgment':set()},k=10,minimum_cosine=.99)
        self.assertEqual(vals,{'how to change a page permanently':1.0})

    def test_absent_query_vector_does_not_call_remote(self):
        r=self.hybrid.search('xyzzquv flarbz mxxkz')
        self.assertEqual(r.total_before_filter,0)

    def test_no_mutation_of_documents(self):
        a=self.index.documents[D301]
        self.hybrid.search('nginx permanent move configuration')
        self.assertIs(self.index.documents[D301],a)


if __name__ == '__main__':
    unittest.main()
