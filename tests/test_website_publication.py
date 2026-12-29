"""Publication data/source/status protection; browser checks are a separate stage."""
import importlib.util,json,re,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,relative):
 spec=importlib.util.spec_from_file_location(name,ROOT/relative);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

class PublicationTests(unittest.TestCase):
 def test_eight_main_and_technical_sections_and_report_order(self):
  article=(ROOT/'website/content/ttc-publication.md').read_text();notes=(ROOT/'website/content/technical-notes.md').read_text()
  self.assertEqual(re.findall(r'^## (.+)$',article,re.M),['Project Overview','What the Data Revealed','From Source Data to Analysis','Data Quality & Enrichment','Modeling TTC Delay Records','Analytical Methodology','The Power BI Report','Evidence & Reproducibility'])
  self.assertEqual(len(re.findall(r'^## ',notes,re.M)),8)
  self.assertEqual(re.findall(r'\[\[figure:(capture\d)\]\]',article),['capture1','capture2','capture3'])
  for statement in ['user-confirmed Windows results','770 candidate records','387 occurrences beyond','January 23, 2026','No broad operational families are inferred']:
   self.assertIn(statement,article)
 def test_opening_reuses_first_capture_once_before_overview(self):
  article=(ROOT/'website/content/ttc-publication.md').read_text();opening,body=article.split('## Project Overview',1)
  self.assertIn('7.13%',opening);self.assertIn('40.28%',opening);self.assertIn('[[figure:capture1]]',opening);self.assertIn('](#report)',opening)
  self.assertNotIn('[[figure:capture1]]',body);self.assertIn('](#report-page-1)',body)
  app=(ROOT/'website/src/App.tsx').read_text();self.assertLess(app.index('className="opening-report"'),app.index('<article>'))
 def test_all_publication_figures_are_deterministic_and_current(self):
  m=module('publication_figures','website/tools/generate_publication_assets.py');first,data=m.build();second,again=m.build()
  self.assertEqual((first,data),(second,again));self.assertEqual(len(first),7)
  for n,body in first.items():
   self.assertEqual((ROOT/'website/public/figures'/n).read_text(),body)
   self.assertNotRegex(body,r'<script|<foreignObject|\bonload=')
  self.assertEqual(data,json.loads((ROOT/'website/src/data/publication-evidence.json').read_text()))
  self.assertEqual(data['quality']['duplicate_candidate_records'],770)
 def test_exact_local_report_snapshot_counts_and_relationship_topology(self):
  r=json.loads((ROOT/'website/src/data/report-build.json').read_text());self.assertEqual(r['checks'],dict(tests=112,schemas=83,bindings=114));self.assertEqual(r['columns'],89);self.assertEqual(r['measures'],54)
  self.assertEqual(len(r['tables']),10);self.assertEqual(len(r['relationships']),13)
  self.assertEqual(sum(x['dimension']=='DimMode' for x in r['relationships']),5)
  self.assertEqual(sum(x['dimension']=='DimMonth' for x in r['relationships']),5)
  self.assertTrue(all(x['cross_filter']=='oneDirection' for x in r['relationships']))
  self.assertIn('Windows-validated',r['publication_state'])
 def test_current_capture_contract_is_verified_and_rejects_unapproved_input(self):
  m=module('captures','website/tools/check_report_captures.py');self.assertEqual(m.check()['verified_captures'],3)
  with tempfile.TemporaryDirectory() as folder:
   p=Path(folder);(p/'src/data').mkdir(parents=True);base=json.loads((ROOT/'website/src/data/report-captures.json').read_text());base[0]['file']='../private.png';base[0]['verified']=True;base[0]['sourceCheckpoint']='test'
   (p/'src/data/report-captures.json').write_text(json.dumps(base))
   with self.assertRaisesRegex(ValueError,'local image basename'):m.check(p)
 def test_scope_and_zero_claims_match_approved_evidence(self):
  e=json.loads((ROOT/'website/src/data/evidence.json').read_text());sub=next(m for m in e['modes'] if m['source_mode']=='subway')
  self.assertEqual((sub['zero_minute_incidents'],sub['recorded_incidents']),(29669,45475))
  shares=[100*r['subway']['zero_minute_incidents']/r['subway']['recorded_incidents'] for r in e['monthly']]
  self.assertEqual((round(min(shares),2),round(max(shares),2)),(59.67,72.75))
  self.assertEqual(e['enrichment']['after_records']-e['enrichment']['before_records'],31411)
 def test_live_site_source_assets_have_no_personal_paths_or_fake_embed(self):
  paths=list((ROOT/'website/src').rglob('*.tsx'))+list((ROOT/'website/src/data').glob('*.json'))+list((ROOT/'website/content').glob('*publication.md'))+[ROOT/'website/content/technical-notes.md']
  for p in paths:self.assertNotRegex(p.read_text(),r'/Users/|C:\\Users\\|app\.powerbi\.com|BEGIN .*PRIVATE KEY')
