import unittest
from implementations.fingerprinting_006 import (
    Snapshot, fingerprint, extract_primary, normalized_text, simhash64, hamming64,
    compare, cluster, compare_versions, token_shingles, jaccard_similarity,
)

BASE = ('Search engines analyze primary page content and compare document features '
        'to group similar pages together for efficient indexing and user results '
        'while preserving useful canonical signals for later ranking components.')


def snap(url, text=BASE, *, header='Header', footer='Footer', lang='en', rendered=None, status=200, observed=''):
    html = f'<html><body><header>{header}</header><main>{text}</main><footer>{footer}</footer></body></html>'
    return Snapshot(url, html, rendered_html=rendered, lang=lang, status=status, observed_at=observed)


class Fingerprinting006Tests(unittest.TestCase):
    def test_boilerplate_removed(self):
        a = fingerprint(snap('a', header='Menu first'))
        b = fingerprint(snap('b', header='Menu second', footer='Different footer'))
        self.assertEqual(a.exact_digest, b.exact_digest)
        self.assertEqual(a.text, normalized_text(BASE))

    def test_main_preferred_to_body(self):
        text, method = extract_primary('<html><body>extra intro<main>valuable article</main>extraneous text</body></html>')
        self.assertEqual(text, 'valuable article')
        self.assertEqual(method, 'main_or_article')

    def test_body_fallback(self):
        text, method = extract_primary('<html><body><nav>Exclude</nav><p>Useful paragraph</p></body></html>')
        self.assertEqual(text, 'useful paragraph')
        self.assertEqual(method, 'body_fallback')

    def test_ignored_script_and_style(self):
        text, _ = extract_primary('<html><body><main>Alpha<script>secret text</script><style>hidden</style> Beta</main></body></html>')
        self.assertEqual(text, 'alpha beta')

    def test_unicode_normalization(self):
        self.assertEqual(normalized_text('Ｆｕｌｌｗｉｄｔｈ CAFÉ'), 'fullwidth café')

    def test_hash_deterministic(self):
        self.assertEqual(simhash64(BASE), simhash64(BASE))
        self.assertIsInstance(simhash64(BASE), int)

    def test_empty_not_duplicate(self):
        a = fingerprint(snap('a', ''))
        b = fingerprint(snap('b', ''))
        self.assertIsNone(a.exact_digest)
        self.assertIsNone(compare(a, b))

    def test_exact_primary_content(self):
        a = fingerprint(snap('a'))
        b = fingerprint(snap('b', header='Different navigation'))
        self.assertEqual(compare(a, b).kind, 'exact_primary_content')

    def test_distinct_content_not_match(self):
        a = fingerprint(snap('a'))
        b = fingerprint(snap('b', 'Sunshine rainbows meteorology different subject and content for scientific observation'))
        self.assertIsNone(compare(a, b))

    def test_hamming(self):
        self.assertEqual(hamming64(0b1011, 0b1101), 2)
        self.assertRaises(ValueError, hamming64, -1, 0)

    def test_rendered_html_takes_precedence(self):
        s = snap('a', 'old static content', rendered='<html><body><main>New text from pre rendered output</main></body></html>')
        f = fingerprint(s)
        self.assertEqual(f.text, 'new text from pre rendered output')
        self.assertEqual(f.source, 'rendered_html')

    def test_non200_unavailable(self):
        f = fingerprint(snap('a', status=301))
        self.assertIsNone(f.exact_digest)
        self.assertEqual(f.extraction, 'non_200')

    def test_cross_language_exact_content_match(self):
        self.assertEqual(compare(fingerprint(snap('a', lang='en')),
                                 fingerprint(snap('b', lang='ko'))).kind, 'exact_primary_content')

    def test_cross_language_near_match_gate(self):
        x = BASE + ' extra words'
        a = fingerprint(snap('a', x, lang='en'))
        b = fingerprint(snap('b', BASE, lang='ko'))
        self.assertIsNone(compare(a, b, max_hamming=64, min_jaccard=0))

    def test_near_candidate_with_toy_threshold(self):
        a = fingerprint(snap('a', BASE))
        b = fingerprint(snap('b', BASE + ' extra appendix'))
        m = compare(a, b, max_hamming=64, min_jaccard=0.5)
        self.assertEqual(m.kind, 'near_candidate')
        self.assertGreater(m.jaccard, 0.5)

    def test_complete_link_no_chaining(self):
        # Inject high Hamming tolerance and Jaccard threshold for A~B and B~C but not A~C.
        a = fingerprint(snap('a', 'one two three four five six seven eight nine ten eleven twelve'))
        b = fingerprint(snap('b', 'zero two three four five six seven eight nine ten eleven twelve'))
        c = fingerprint(snap('c', 'zero two three four five six seven eight nine ten eleven fourteen'))
        r = cluster([a,b,c], max_hamming=64, min_jaccard=0.75)
        self.assertEqual(len(r.groups), 2)

    def test_duplicates_and_singletons(self):
        a, b, c = [fingerprint(s) for s in (snap('a'), snap('b'), snap('c', 'different content'))]
        r = cluster([a,b,c])
        self.assertEqual(r.groups, (('a','b'), ('c',)))

    def test_version_unchanged_when_header_changed(self):
        a = fingerprint(snap('same', header='Old', observed='2026-11-01'))
        b = fingerprint(snap('same', header='New', observed='2026-11-02'))
        self.assertEqual(compare_versions(a,b), 'unchanged_primary_content')

    def test_version_changed_when_main_changed(self):
        a = fingerprint(snap('same'))
        b = fingerprint(snap('same', 'Different body'))
        self.assertEqual(compare_versions(a,b), 'changed_primary_content')

    def test_invalid_inputs(self):
        a = fingerprint(snap('a'))
        self.assertRaises(ValueError, compare, a, a, max_hamming=65)
        self.assertRaises(ValueError, cluster, [a, a])
        self.assertRaises(ValueError, compare_versions, a, fingerprint(snap('b')))

    def test_shingles_metrics(self):
        x = token_shingles('a b c d', 3)
        self.assertEqual(len(x), 2)
        self.assertAlmostEqual(jaccard_similarity(x, x), 1)
        self.assertAlmostEqual(jaccard_similarity(frozenset(), x), 0)
        self.assertRaises(ValueError, token_shingles, 'a', 0)


if __name__ == '__main__':
    unittest.main()
