"""Compare the green follow-up with the finance, pre-freeze, or freeze release."""
from pathlib import Path
import json, csv, sys, hashlib
from zipfile import ZipFile
root=Path(__file__).resolve().parents[1]
def data(name):return json.loads((root/'data'/name).read_text(encoding='utf8'))
def rows(name):
 with (root/name).open(encoding='utf-8-sig') as f:return list(csv.reader(f))
notes=data('notes.json')
qs=data('bank.json')['Q']
historical={r[0] for r in rows('remaining.csv')[1:]}
new_notes={'1405-158','1405-162'}

freeze=set("1395-162 1398-163 1398-172 1400-161 1398-208 1399-207 1399-210 1399-216 1403-207 1396-208 1398-216 1401-219 1403-199 1403-196 1403-210 1404-209 1405-196 1400-247 1395-244 1398-237 1403-231 1403-232 1403-239 1404-231 1404-239 1395-114 1403-98 1395-100 1396-101 1398-106 1400-105 1401-102 1403-86 1403-99 1404-95 1404-104 1405-103 1405-105 1396-52 1397-57 1399-54 1405-57 1403-58 1404-57 1405-59 1404-51 1404-52 1404-53 1404-59 1403-54 1403-57 1398-72 1398-81 1398-83 1401-84 1403-65 1404-77 1395-84 1395-86 1396-69 1396-70 1397-81 1398-69 1398-86 1398-87 1398-93 1399-69 1400-69 1400-83 1401-73 1402-81 1403-67 1405-63 1405-82 1397-31 1397-45 1404-26 1396-38 1396-43 1398-34 1398-42 1399-36 1402-26 1403-40 1404-31 1396-27 1398-28".split())
solutions=freeze|set("1399-173 1403-240 1404-236 1395-96 1400-114 1405-70 1395-72 1397-71 1398-79 1405-66 1401-79 1403-80 1403-81 1398-32 1404-33 1404-36 1398-1 1403-25".split())
assert len(historical)==27 and len(freeze)==87 and len(solutions)==105
assert len(notes)==116 and set(notes)==historical|new_notes|freeze
assert all(isinstance(v,str) and v.strip() for v in notes.values())
assert len(qs)==len({q['id'] for q in qs})==1720 and set(notes)<={q['id'] for q in qs}
def digest(d):
 return hashlib.sha256(json.dumps(d,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
assert digest(notes)=='d071205b078058f97e415e5ea0e2ca1c7dc4a3d939c05e0b7ecc877c38b0741a'
assert digest({q['id']:q['solution'] for q in qs})=='537be2ee69fd0e63ba6ff7f0f25648586f674f928ce8c73321820c9ff021585f'
assert hashlib.sha256(''.join(f"{q['id']}={q['keyOption']}\n" for q in qs).encode()).hexdigest()==(root/'data/key.sha256').read_text().strip()=='ebdc9812ec804bb6d3fca3154811c137c6eef60d061f1bc1d23648351481ab92'

assert all('کلید مشکوک' in notes[k] for k in new_notes)
assert '۳۶٪' in notes['1405-158'] and '۴۱٫۴٪' in notes['1405-158']
assert 'ln(7500/10000)' in notes['1405-162']
assert '−0.288' in next(q for q in qs if q['id']=='1405-162')['solution']
assert len(rows('key-pending.csv'))==1
header,*annual=rows('key-summary.csv')
assert len(header)==len(set(header))==10
assert all(len(row)==len(header) for row in annual)
assert next(r for r in annual if r[0]=='1400')[header.index('کد دفترچه')]=='716C'
assert all(q['keyCode']=='C' for q in qs if q['y']==1400)
print('PASS unique key-summary columns, 716C, 0 pending keys, 27 historical notes match remaining.csv plus two flagged returns and 87 freeze alerts (116 total)')
if len(sys.argv)>1:
 with ZipFile(sys.argv[1]) as z:
  assert z.testzip() is None
  prefix,=[f[:-len('data/bank.json')] for f in z.namelist() if f.endswith('/data/bank.json')]
  base=json.loads(z.read(prefix+'data/bank.json'))['Q']
  old=json.loads(z.read(prefix+'data/notes.json'))
  assert digest(old)=={27: 'b3602dc742a430bff18002f4d488636c1f8c2fc2283411249947d79fc8156481', 29: '8a599444090149d97cae68d90464d61bdb4c2252d4ecdcac87157bf09ab5835d', 116: '1873bea8b1c853541da822ed10185d2612858a3b6e0c91bf363e5824f18c3616'}[len(old)]
  expected_notes={27:historical,29:historical|new_notes,116:set(notes)}
  assert set(old)==expected_notes[len(old)]
  assert {k for k in old if old[k]!=notes[k]}==({'1399-216'} if len(old)==116 else {'1405-66','1405-70'})
  for f in ('key.sha256','options.sha256','lessons.json'):
   assert z.read(prefix+'data/'+f)==(root/'data'/f).read_bytes()
  changed=[];codes=[]
  assert len(base)==len(qs)==1720
  for a,b in zip(base,qs):
   for k in a.keys()|b.keys():
    if a[k]==b[k]:continue
    if k=='solution':changed.append(a['id'])
    elif k=='keyCode' and b['y']==1400 and a[k] is None and b[k]=='C':codes.append(b['id'])
    else:raise AssertionError((a['id'],k))
  round_one=prefix+'figures/finance-0.webp' in z.namelist()
  expected={27:solutions|{'1405-162','1404-151'},29:solutions|{'1404-151'},116:{'1399-216','1404-151'}}[len(old)]
  if len(old)==27 and not round_one:
   expected=expected|{'1403-16','1403-39','1398-15'}
   assert len(codes)==160
  else:assert not codes
  assert len(changed)==len(expected) and set(changed)==expected
  assert set(changed)&notes.keys()==expected&notes.keys()
  print('PASS approved solution IDs:',len(changed),'baseline notes:',len(old))
  excluded={f'pages/{i}.jpg' for i in [14010,14011,14020,14021]}
  pages={f[len(prefix):] for f in z.namelist() if f.startswith(prefix+'pages/') and not f.endswith('/')}
  assert not excluded.intersection(q['keyFile'] for q in qs)
  if round_one:assert not pages&excluded
  assert pages-excluded=={p.relative_to(root).as_posix() for p in (root/'pages').iterdir()}
  for name in pages-excluded:assert z.read(prefix+name)==(root/name).read_bytes()
  print('PASS previous release SHA256',hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
  print('PASS 1720/1720 ID, number, booklet, crop and option identical. Expected changes only. All referenced page files byte-identical.')

