"""Read-only verification of the actual portable Windows return; no M/DAX runtime."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def verify(root=ROOT):
 root=Path(root);base=root/'power_bi/final_project';project=base/'project';proof=json.loads((base/'source_provenance.json').read_text());expected=proof['portable_member_sha256']
 actual={p.relative_to(project).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in project.rglob('*') if p.is_file()}
 if actual!=expected:raise ValueError('Final Windows project files differ from reviewed portable source')
 if hashlib.sha256((root/'power_bi/measures.dax').read_bytes()).hexdigest()!=proof['canonical_measure_definitions_sha256']:raise ValueError('Canonical measure text differs from Windows-verified definitions')
 if proof['edited_members']!=['TTC_Delay_Patterns.SemanticModel/definition/expressions.tmdl']:raise ValueError('Unapproved source edit')
 for name,h in actual.items():
  if '.pbi' in Path(name).parts or name.endswith(('.abf','.platform')):raise ValueError('Machine-local file in public source')
  if name not in proof['edited_members'] and h!=proof['original_member_sha256'][name]:raise ValueError('Original report/model bytes changed')
  p=project/name
  if p.suffix.lower() in ['.json','.pbip','.pbir','.pbism','.tmdl','.dax']:
   text=p.read_text(encoding='utf-8-sig')
   if re.search(r'(?<![A-Za-z])[A-Za-z]:[\\/]|/Users/|/private/tmp/|-----BEGIN .*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20,}',text):raise ValueError('Private path/credential pattern in final source')
 report=project/'TTC_Delay_Patterns.Report';bookmarks={json.loads(p.read_text())['name']:json.loads(p.read_text()) for p in (report/'definition/bookmarks').glob('*.bookmark.json')}
 if len(bookmarks)!=3:raise ValueError('Expected three Windows-captured bookmarks')
 index=json.loads((report/'definition/bookmarks/bookmarks.json').read_text());indexed={item['name'] for item in index['items']}
 if indexed!=set(bookmarks):raise ValueError('Bookmark index differs')
 actions=[]
 for p in (report/'definition/pages').rglob('visual.json'):
  d=json.loads(p.read_text())
  for entry in d.get('visual',{}).get('visualContainerObjects',{}).get('visualLink',[]):
   v=entry['properties']
   if v.get('type',{}).get('expr',{}).get('Literal',{}).get('Value')=="'Bookmark'":
    if v['show']['expr']['Literal']['Value']!='true':raise ValueError('Reset action disabled')
    key=v['bookmark']['expr']['Literal']['Value'].strip("'")
    if key not in bookmarks:raise ValueError('Reset action has no saved bookmark')
    actions.append((p.parts[-4],key))
 if len(actions)!=3 or len({p for p,k in actions})!=3 or len({k for p,k in actions})!=3:raise ValueError('Expected one distinct Reset bookmark action per page')
 metadata=json.loads((base/'validation/model_portable.json').read_text())
 if (metadata['tables'],metadata['columns'],metadata['measures'],metadata['relationships'],metadata['compatibilityLevel'])!=(10,89,54,13,1606):raise ValueError('Unexpected final metadata inventory')
 if not all(metadata[k] for k in ['originalDaxExpressionsIdentical','originalMExpressionsIdentical','activeSingleDirectionOneToMany','roundtripMetadataIdentical']):raise ValueError('Official metadata comparison failed')
 confirmation=json.loads((base/'validation/windows_confirmation.json').read_text())
 return dict(status='PASS_STATIC_SOURCE_CHECKS',files=len(actual),bookmarks=3,enabled_reset_actions=3,tables=10,columns=89,measures=54,relationships=13,compatibility_level=1606,source_archive_sha256=proof['source_archive_sha256'],runtime_evidence=confirmation['evidence_type'],local_dax_or_m_executed=False)
if __name__=='__main__':print(json.dumps(verify(),indent=2))
