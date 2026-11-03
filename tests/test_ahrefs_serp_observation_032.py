import csv
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parents[1] / 'implementations'))
from ahrefs_serp_observation_032 import summarize_file, read_rows

FIELDS=['Keyword','URL','Country','Last Update','Position','Type','Title']
class SerpAudit(unittest.TestCase):
    def setUp(self):
        self.d=tempfile.TemporaryDirectory()
        self.path=Path(self.d.name)/'google_kr_1win_serp-overview_2026-11-03_11-00-00.csv'
    def tearDown(self):self.d.cleanup()
    def write(self,rows,encoding='utf-16'):
        import io
        output=io.StringIO(newline='')
        writer=csv.DictWriter(output,fieldnames=FIELDS,delimiter='\t')
        writer.writeheader();writer.writerows(rows)
        self.path.write_text(output.getvalue(),encoding=encoding)
    def row(self,pos=1,url='https://alpha.example/path',kind='Organic',geo='kr'):
        return dict(zip(FIELDS,['1win',url,geo,'2026-10-28 10:00:00',str(pos),kind,'A title, with comma']))
    def test_utf16_and_quotes(self):
        self.write([self.row()]);x=summarize_file(self.path)
        self.assertEqual((x['organic_rows'],x['geo']), (1,'KR'))
    def test_utf8_fallback(self):
        self.write([self.row()],encoding='utf-8-sig');self.assertEqual(len(read_rows(self.path)),1)
    def test_feature_at_rank_2(self):
        self.write([self.row(),self.row(2,url='',kind='People also ask'),self.row(3,url='https://beta.example')]);x=summarize_file(self.path)
        self.assertEqual((x['organic_rows'],x['nonorganic_rows'],x['organic_rows_position_le_10']), (2,1,2))
        self.assertEqual(x['organic_positions'],[1,3])
    def test_duplicate_host_not_domain(self):
        self.write([self.row(url='https://www.alpha.example/a'),self.row(2,'https://alpha.example/b')]);
        self.assertEqual(summarize_file(self.path)['duplicate_exact_host_multiplicities'],[2])
    def test_no_raw_url_or_title_emitted(self):
        self.write([self.row()]);x=str(summarize_file(self.path));self.assertNotIn('alpha.example',x);self.assertNotIn('A title',x)
    def test_mismatched_country_rejected(self):
        self.write([self.row(geo='id')]);self.assertRaises(ValueError,summarize_file,self.path)
    def test_mixed_timestamps_rejected(self):
        r=self.row(2);r['Last Update']='2026-10-29 00:00:00';self.write([self.row(),r]);self.assertRaises(ValueError,summarize_file,self.path)
    def test_rank_zero_rejected(self):
        self.write([self.row(pos=0)]);self.assertRaises(ValueError,summarize_file,self.path)
    def test_missing_device_abstention(self):
        self.write([self.row()]);x=summarize_file(self.path)
        self.assertTrue(x['missing_device_context']);self.assertEqual(x['hidden_stage'],'unknown');self.assertFalse(x['causal_claim'])
    def test_export_date_not_measurement_date(self):
        self.write([self.row()]);x=summarize_file(self.path)
        self.assertEqual(x['lag_export_calendar_days'],6)

if __name__=='__main__':unittest.main()
