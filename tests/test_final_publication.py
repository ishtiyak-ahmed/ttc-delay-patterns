"""Final supplied-source/capture preservation and truthful runtime evidence."""
import hashlib,importlib.util,json,shutil,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def tool(name,path):
 spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
class FinalPublicationTests(unittest.TestCase):
 def test_actual_windows_source_and_three_enabled_bookmarks(self):
  m=tool('final_source','scripts/verify_final_power_bi.py');r=m.verify()
  self.assertEqual((r['bookmarks'],r['enabled_reset_actions'],r['measures'],r['relationships']),(3,3,54,13));self.assertFalse(r['local_dax_or_m_executed'])
 def test_source_tampering_is_rejected(self):
  m=tool('final_source_tamper','scripts/verify_final_power_bi.py')
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);shutil.copytree(ROOT/'power_bi/final_project',root/'power_bi/final_project');shutil.copy2(ROOT/'power_bi/measures.dax',root/'power_bi/measures.dax')
   p=root/'power_bi/final_project/project/TTC_Delay_Patterns.Report/definition/bookmarks/bookmarks.json';p.write_bytes(p.read_bytes()+b' ')
   with self.assertRaisesRegex(ValueError,'files differ'):m.verify(root)
 def test_original_webp_dimensions_and_bytes_are_pinned(self):
  m=tool('final_captures','website/tools/check_report_captures.py');r=m.check();self.assertEqual(r['verified_captures'],3)
  self.assertEqual([(c['width'],c['height']) for c in r['images']],[(2048,1170),(2048,1169),(2048,1169)])
  captures=json.loads((ROOT/'website/src/data/report-captures.json').read_text())
  self.assertEqual([c['sha256'] for c in captures],['99495bdf5486abc6cf8eda80748e5169c821a56f88ecdc1a10029d907e371001','7dd50b9d19360631f054c0547f2c34100c3014308925a430a0602e26afef7604','5cedc38553cfe9205fce0b6c785abdb01945328b730c08e16e764e5709df36c2'])
 def test_capture_tampering_is_rejected(self):
  m=tool('tamper_captures','website/tools/check_report_captures.py')
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);(root/'src/data').mkdir(parents=True);shutil.copy2(ROOT/'website/src/data/report-captures.json',root/'src/data/report-captures.json');shutil.copytree(ROOT/'website/public/report-captures',root/'public/report-captures');p=root/'public/report-captures/01-frequency-duration.webp';p.write_bytes(p.read_bytes()+b'X')
   with self.assertRaisesRegex(ValueError,'checksum'):m.check(root)
 def test_windows_confirmation_is_distinct_from_local_execution(self):
  r=json.loads((ROOT/'power_bi/final_project/validation/windows_confirmation.json').read_text());self.assertIn('User-confirmed',r['evidence_type']);self.assertEqual((r['expected_query_rows_matched'],r['acceptance_checks_passed'],r['measures_evaluated_without_errors'],r['original_validation_queries_passed']),(128,66,54,4));self.assertTrue(r['actual_final_source_received']);self.assertEqual(r['desktop_version'],'not supplied')
  schema=json.loads((ROOT/'power_bi/final_project/validation/schema_coverage.json').read_text());self.assertEqual(schema['unavailable_exact_schema_documents'],74);self.assertEqual(len(schema['schema_differences']),3)
 def test_flagship_finding_is_in_overview_and_evidence_unchanged(self):
  text=(ROOT/'website/content/ttc-publication.md').read_text().split('## What the Data Revealed')[0];self.assertIn('7.13%',text);self.assertIn('40.28%',text)
  e=json.loads((ROOT/'website/src/data/evidence.json').read_text());self.assertEqual((e['totals']['recorded_incidents'],e['totals']['recorded_delay_minutes'],e['totals']['zero_minute_incidents']),(176004,2740515,49830))
