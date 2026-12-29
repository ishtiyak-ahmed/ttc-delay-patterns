"""Check preserved image dimensions/hashes; authenticity is owner-confirmed, not inferred."""
import hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def image_dimensions(raw):
 if raw[:8]==b'\x89PNG\r\n\x1a\n':return struct.unpack('>II',raw[16:24])
 if raw[:4]==b'RIFF' and raw[8:12]==b'WEBP':
  kind=raw[12:16]
  if kind==b'VP8X':return (1+int.from_bytes(raw[24:27],'little'),1+int.from_bytes(raw[27:30],'little'))
  if kind==b'VP8 ':return tuple(n&0x3fff for n in struct.unpack('<HH',raw[26:30]))
  if kind==b'VP8L':
   n=int.from_bytes(raw[21:25],'little');return ((n&0x3fff)+1,((n>>14)&0x3fff)+1)
 raise ValueError('Unsupported PNG/WebP image header')
def check(root=ROOT):
 root=Path(root);captures=json.loads((root/'src/data/report-captures.json').read_text());observed=[]
 if [c['id'] for c in captures]!=[1,2,3]:raise ValueError('Expected three ordered report placements')
 for c in captures:
  file=c['file']
  if file is None:
   if c['verified']:raise ValueError('Verified capture has no file')
   continue
  if not c['verified'] or not c['sourceCheckpoint']:raise ValueError('Unapproved capture: require human validation and source checkpoint')
  if not re.fullmatch(r'[a-zA-Z0-9_-]+\.(png|webp)',file):raise ValueError('Capture must be a local image basename')
  raw=(root/'public/report-captures'/file).read_bytes();width,height=image_dimensions(raw)
  if min(width,height)<=0 or (width,height)!=(c['width'],c['height']):raise ValueError('Capture dimensions differ from preserved original')
  if hashlib.sha256(raw).hexdigest()!=c['sha256']:raise ValueError('Capture checksum differs from preserved original')
  if not c['alt'].strip():raise ValueError('Capture needs alt text')
  observed.append(dict(file=file,width=width,height=height,aspect_ratio=width/height))
 return {'placements':3,'verified_captures':sum(bool(c['verified']) for c in captures),'images':observed,'note':'Original aspect ratios are preserved; no forced 16:9 crop/resampling. Authenticity/Windows results are owner-confirmed.'}
if __name__=='__main__':print(json.dumps(check(),indent=2))
