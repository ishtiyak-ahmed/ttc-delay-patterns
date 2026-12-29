"""Deterministic read-only projections/figures from the frozen reporting bundle."""
import argparse,hashlib,html,json,math,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from scripts.export_website_evidence import serialized_evidence
OUT=ROOT/'website/public/figures';BLUE='#245E9E';NAVY='#282C34';MUTED='#526174';LINE='#DCE2E8';SOFT='#F4F5F7'
def esc(x):return html.escape(str(x))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
class Figure:
 def __init__(self,w,h,title):self.w=w;self.h=h;self.b=[f'<title>{esc(title)}</title>'];self.rect(0,0,w,h,'#FFFFFF')
 def text(self,x,y,t,size=16,c=NAVY,bold=False,anchor='start'):
  self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{650 if bold else 400}" text-anchor="{anchor}">{esc(t)}</text>')
 def rect(self,x,y,w,h,fill=SOFT,stroke='none',r=0):self.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>')
 def line(self,x,y,xx,yy,c=LINE,sw=1):self.b.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="{c}" stroke-width="{sw}"/>')
 def path(self,d,c=MUTED,sw=1.2):self.b.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"/>')
 def arrow(self,x,y,xx,yy):
  self.line(x,y,xx,yy,MUTED,1.5);a=math.atan2(yy-y,xx-x);pts=[(xx,yy),(xx-8*math.cos(a-.45),yy-8*math.sin(a-.45)),(xx-8*math.cos(a+.45),yy-8*math.sin(a+.45))];self.b.append('<polygon points="'+' '.join(f'{u},{v}' for u,v in pts)+f'" fill="{MUTED}"/>')
 def box(self,x,y,w,h,title,sub=''):
  self.rect(x,y,w,h,SOFT,LINE,3);self.text(x+14,y+27,title,17,bold=True)
  if sub:self.text(x+14,y+51,sub,14,MUTED)
 def svg(self):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" style="font-family:Source Sans 3,Segoe UI,Arial,sans-serif">'+''.join(self.b)+'</svg>\n'
def build():
 evidence=json.loads((ROOT/'website/src/data/evidence.json').read_text());assert (ROOT/'website/src/data/evidence.json').read_bytes()==serialized_evidence()
 bundle=ROOT/'results/power_bi';manifest=json.loads((bundle/'manifest.json').read_text())
 for n,h in manifest['export_sha256'].items():assert digest(bundle/n)==h
 d=json.loads((bundle/'results.json').read_text());report=json.loads((ROOT/'website/src/data/report-build.json').read_text());modes={r['source_mode']:r for r in evidence['modes']};bus=modes['bus'];sub=modes['subway'];N=bus['recorded_incidents'];M=bus['recorded_delay_minutes'];codes={r['code_key']:r for r in d['dim_code']};lines={r['line_key']:r for r in d['dim_line']}
 code_month=[]
 for month in sorted({r['month_start'] for r in d['fact_month'] if r['source_mode']=='bus'}):
  rows=[r for r in d['fact_code'] if r['source_mode']=='bus' and r['month_start']==month and codes[r['code_key']]['category_eligible']==1]
  out={'month_start':month}
  for code in ['MFDV','EFO']:
   row=next(r for r in rows if codes[r['code_key']]['raw_code']==code)
   out[code]={k:row[k] for k in ['recorded_incidents','recorded_delay_minutes']}
   out[code]['count_rank']=1+sum(r['recorded_incidents']>row['recorded_incidents'] for r in rows)
   out[code]['minute_rank']=1+sum(r['recorded_delay_minutes']>row['recorded_delay_minutes'] for r in rows)
  code_month.append(out)
 assert sum(r['MFDV']['minute_rank']==1 for r in code_month)==20
 assert sum(r['MFDV']['count_rank']==1 for r in code_month)==2
 assert [r['EFO']['count_rank'] for r in code_month[-5:]]==[5,6,6,9,5]
 quality={k:sum(r[k] for r in d['fact_month']) for k in ['weekday_conflicts','duplicate_candidate_records','missing_line_incidents','missing_code_incidents']}
 assert list(quality.values())==[655,770,1777,1]
 support={}
 for mode,label in [('bus','52 LAWRENCE WEST'),('streetcar','504 KING')]:
  monthly=[]
  for month in sorted({r['month_start'] for r in d['fact_line'] if r['source_mode']==mode}):
   rows=[r for r in d['fact_line'] if r['source_mode']==mode and r['month_start']==month and lines[r['line_key']]['category_eligible']==1]
   row=next(r for r in rows if lines[r['line_key']]['raw_line']==label);monthly.append({'count_rank':1+sum(r['recorded_incidents']>row['recorded_incidents'] for r in rows),'minute_rank':1+sum(r['recorded_delay_minutes']>row['recorded_delay_minutes'] for r in rows)})
  support[label]={'count_months_led':sum(r['count_rank']==1 for r in monthly),'minute_months_led':sum(r['minute_rank']==1 for r in monthly),'minute_rank_min':min(r['minute_rank'] for r in monthly),'minute_rank_max':max(r['minute_rank'] for r in monthly)}
 assert (support['52 LAWRENCE WEST']['count_months_led'],support['52 LAWRENCE WEST']['minute_months_led'],support['52 LAWRENCE WEST']['minute_rank_max'])==(6,2,16)
 assert (support['504 KING']['count_months_led'],support['504 KING']['minute_months_led'])==(9,11)
 lrt={}
 for label in ['EC','FW']:
  rows=[r for r in d['fact_line'] if r['source_mode']=='lrt' and lines[r['line_key']]['raw_line']==label]
  lrt[label]={period:{k:sum(r[k] for r in rows if period=='full' or r['month_start']>='2026-02-01') for k in ['recorded_incidents','recorded_delay_minutes']} for period in ['full','shared']}
 assert lrt['FW']['shared']=={'recorded_incidents':1072,'recorded_delay_minutes':10869}
 assets={}
 # Architecture: explicit enrichment and independent website branches.
 f=Figure(1080,650,'Actual source-to-report workflow and validation boundaries')
 f.text(24,30,'LOCAL BATCH WORKFLOW · FIXED SOURCE SELECTION',15,bold=True)
 steps=[('Official Toronto Open Data','Four mode-specific CSV resources'),('Raw snapshots + provenance','Original bytes · resource/content identity'),('Lossless SQLite staging','Snapshot + CSV record ordinal · source TEXT'),('Validated curated records','Explicit selected snapshots · flags/eligibility'),('SQL analytical aggregates','Independent grains · reconciled counts/minutes')]
 for i,(title,subt) in enumerate(steps):
  y=55+i*94;f.box(24,y,535,74,title,subt)
  if i<4:f.arrow(291,y+74,291,y+94)
 f.box(626,55,430,95,'Pinned official code dictionaries','Mode/raw-code matching; reviewed recovery')
 f.text(640,128,'Immutable references · unresolved descriptions retained',13,MUTED)
 f.box(626,190,430,95,'Approved reporting bundle','Ten CSVs + manifest + typed audit')
 f.arrow(559,468,602,468);f.path('M602 468 L602 238 L626 238');f.arrow(841,150,841,190)
 f.box(626,330,430,90,'Power BI model + native report','Windows refresh / runtime acceptance boundary')
 f.arrow(841,285,841,330)
 f.box(626,470,430,100,'Read-only website evidence adapter','Deterministic projection → static React/Vite build')
 f.path('M1056 238 L1070 238 L1070 520 L1056 520');f.arrow(1057,520,1048,520)
 f.text(24,575,'Validation boundaries',16,bold=True);f.text(24,601,'Hash checks → transactional reconciliation → typed eligibility → compatible sums → export checksums',15,MUTED)
 f.text(24,628,'No scheduled ingestion service. The website does not execute Python, SQLite or Power BI at serving time.',14,MUTED)
 assets['pipeline.svg']=f.svg()
 # Bus concentration, common zero-based 50% scale.
 f=Figure(1000,390,'Bus incident share versus recorded-minute share for two overlapping populations')
 f.text(20,28,'Bus · fixed full period · January 2025–August 2026',16,bold=True)
 for title,val in [('MFDV diversion-coded',next(r for r in evidence['bus']['codes'] if r['raw_code']=='MFDV')),('Records exceeding 60 minutes',evidence['bus']['long'])]:
  i=0 if title.startswith('MFDV') else 1;y=105+i*120;f.text(20,y-25,title,18,bold=True)
  for j,(field,den,color,label) in enumerate([('recorded_incidents',N,BLUE,'Record share'),('recorded_delay_minutes',M,'#C8102E','Minute share')]):
   v=val[field]/den;yy=y+j*34;f.text(20,yy+15,label,15,MUTED);f.rect(220,yy,680*v/.5,21,color);f.text(230+680*v/.5,yy+16,f'{100*v:.2f}%',16,color,True)
 for n in [0,.1,.2,.3,.4,.5]:
  x=220+680*n/.5;f.line(x,68,x,302,LINE);f.text(x,330,f'{n:.0%}',14,MUTED,anchor='middle')
 f.text(20,369,'Overlapping populations: do not add their totals. Minutes are recorded source values, not passenger impact.',15,MUTED)
 assets['concentration.svg']=f.svg()
 # Subway composition plus exact monthly points, zero-based share scale.
 f=Figure(1000,440,'Subway zero-minute composition and monthly persistence')
 share=sub['zero_minute_incidents']/sub['recorded_incidents'];f.text(20,30,f"{sub['zero_minute_incidents']:,} / {sub['recorded_incidents']:,} records = {share:.2%} zero minutes",20,bold=True)
 f.rect(20,54,960,36,LINE);f.rect(20,54,960*share,36,BLUE);f.text(20,116,'Zero-minute records',15,BLUE);f.text(980,116,f"{sub['recorded_incidents']-sub['zero_minute_incidents']:,} positive-minute records",15,MUTED,anchor='end')
 for v in [0,.5,1]:
  y=364-v*204;f.line(70,y,970,y);f.text(58,y+5,f'{v:.0%}',14,MUTED,anchor='end')
 points=[]
 for i,r in enumerate(evidence['monthly']):
  x=70+i/19*900;y=364-204*r['subway']['zero_minute_incidents']/r['subway']['recorded_incidents'];points.append((x,y))
  if i in [0,4,8,12,16,19]:f.text(x,390,r['month_start'][:7],13,MUTED,anchor='middle')
 f.path('M'+' L'.join(f'{x:.3f} {y:.3f}' for x,y in points),BLUE,2.5);f.text(20,425,'All twenty monthly shares use actual records. Zero is neither missing data nor proof of no passenger impact.',15,MUTED)
 assets['subway.svg']=f.svg()
 # Month-leadership comparison, exact categorical cells, no interpolated numbers.
 f=Figure(1080,380,'Monthly persistence depends on the measure: Bus MFDV and Subway line leadership')
 f.text(20,30,'MONTHLY LEADERSHIP · SAME MODE / SAME MONTH',15,bold=True)
 rows=[('Bus · MFDV minute rank',[r['MFDV']['minute_rank']==1 for r in code_month]),('Bus · MFDV count rank',[r['MFDV']['count_rank']==1 for r in code_month]),('Subway · count leader',[r['count_leaders'][0] for r in evidence['monthly']]),('Subway · minute leader',[r['minute_leaders'][0] for r in evidence['monthly']])]
 for j,(label,vals) in enumerate(rows):
  y=75+j*62;f.text(20,y+24,label,16,bold=True)
  for i,v in enumerate(vals):
   x=290+i*37;txt=('1' if v else '—') if isinstance(v,bool) else v;fill=BLUE if v is True or v=='YU' else NAVY if v=='BD' else SOFT
   f.rect(x,y,32,38,fill,LINE,2);f.text(x+16,y+25,txt,13,'#FFFFFF' if fill in [BLUE,NAVY] else MUTED,True,'middle')
 for i in [0,4,8,12,16,19]:f.text(306+i*37,341,evidence['monthly'][i]['month_start'][:7],12,MUTED,anchor='middle')
 f.text(20,372,'1 = rank-one month; — = not rank one. YU / BD are unchanged raw line labels. No causal inference.',14,MUTED)
 assets['persistence.svg']=f.svg()
 # Before/after enrichment, common all-record denominator.
 f=Figure(1000,290,'Incident-weighted accepted-description coverage before and after reviewed recovery')
 e=evidence['enrichment'];total=evidence['totals']['recorded_incidents'];f.text(20,30,'Same 176,004-record population · incident-weighted coverage',18,bold=True)
 for i,(label,n) in enumerate([('Before reviewed recovery',e['before_records']),('After reviewed recovery',e['after_records'])]):
  y=72+i*80;f.text(20,y+18,label,16);f.rect(260,y,600,26,SOFT);f.rect(260,y,600*n/total,26,BLUE);f.text(875,y+20,f'{n/total:.2%}',18,BLUE,True);f.text(260,y+49,f'{n:,} records with accepted descriptions',14,MUTED)
 f.text(20,256,'+31,411 records covered · 56 reviewed mode/code recoveries · 342 / 479 entries accepted',16,bold=True)
 f.text(20,282,'Code-entry coverage and incident-weighted coverage have different denominators.',14,MUTED)
 assets['enrichment.svg']=f.svg()
 # Alternative grains, not model relationships.
 f=Figure(1080,350,'Four analytical facts are alternative partitions of the same source population')
 f.box(278,20,525,75,'One explicitly selected source population','176,004 recorded incident records')
 names=[('FactMonth','mode × month'),('FactCode','mode × month × code_key'),('FactLine','mode × month × line_key'),('FactDuration','mode × month × band × MFDV flag')]
 for i,(n,label) in enumerate(names):
  x=20+i*265;f.arrow(540,95,x+122,165);f.box(x,165,245,90,n);f.text(x+12,224,label,12,MUTED)
 f.text(20,300,'Reconcile each fact independently. Never add the four totals together.',19,bold=True)
 f.text(20,331,'Separate code and line margins cannot reconstruct a joint code×line distribution.',16,MUTED)
 assets['grains.svg']=f.svg()
 # Exact implemented relationship graph; every one of 13 edges represented.
 f=Figure(1120,650,'Implemented Power BI relationship contract: ten tables and thirteen single-direction paths')
 positions={'DimMode':(95,35,390,85),'DimMonth':(635,35,390,85)}
 targets=['FactMonth','FactCode','FactLine','FactDuration','ReportingGaps']
 for i,n in enumerate(targets):positions[n]=(20+i*220,270,200,90)
 for n,x in [('DimCode',240),('DimLine',460),('DimDurationBand',680)]:positions[n]=(x,470,200,95)
 for r in report['relationships']:
  x,y,w,h=positions[r['dimension']];a,b,ww,hh=positions[r['fact']]
  if r['dimension'] in ['DimMode','DimMonth']:f.path(f'M{x+w/2} {y+h} C{x+w/2} 190 {a+ww/2} 190 {a+ww/2} {b}',MUTED,1.1);f.arrow(a+ww/2,b-10,a+ww/2,b)
  else:f.arrow(x+w/2,y,a+ww/2,b+hh)
 for n,(x,y,w,h) in positions.items():
  f.box(x,y,w,h,n)
  desc={'DimMode':'source_mode','DimMonth':'month_start','DimCode':'code_key','DimLine':'line_key','DimDurationBand':'duration_band','ReportingGaps':'mode / calendar_date'}.get(n,'alternative aggregate')
  f.text(x+14,y+57,desc,14,MUTED)
 f.text(20,608,'10 shared paths (Mode + Month → five targets) + 3 category-specific paths = 13 relationships',17,bold=True)
 f.text(20,637,'All active; dimension 1 → many, single direction. No fact-to-fact or Mode-to-Code/Line dimension joins.',15,MUTED)
 assets['semantic.svg']=f.svg()
 supplemental={'source_bundle_manifest_sha256':digest(bundle/'manifest.json'),'projection_version':'publication-v1','quality':quality,'monthly_codes':code_month,'supporting_line_checks':support,'lrt_comparison':lrt,'figure_sha256':{n:hashlib.sha256(s.encode()).hexdigest() for n,s in assets.items()},'source_documents':{n:digest(ROOT/n) for n in ['reports/temporal_persistence_evidence.md','reports/core_analytical_findings.md','docs/cleaning_validation_rules.md','reports/code_description_encoding_recovery.md']}}
 return assets,supplemental
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args();assets,data=build();outputs={OUT/n:s.encode() for n,s in assets.items()};outputs[ROOT/'website/src/data/publication-evidence.json']=(json.dumps(data,indent=2,ensure_ascii=False)+'\n').encode()
 for path,body in outputs.items():
  if args.check:
   if not path.is_file() or path.read_bytes()!=body:raise SystemExit('Stale derived publication artifact: '+path.name)
  else:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(body)
 print('Publication figures/evidence verified' if args.check else 'Publication figures/evidence generated; frozen inputs unchanged')
