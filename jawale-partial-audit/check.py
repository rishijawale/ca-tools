"""Run with Python 3.10+ against ca-tools at a69e849b189ca7b1b1d25ebf9ed9e2aa7c239810.
Example: python check.py path/to/ca-tools
All calculations are local. No network calls. No third-party modules.
"""
from pathlib import Path
from collections import defaultdict,Counter
import csv,sys,hashlib,re,gzip,itertools
if not __debug__:raise RuntimeError("Run with assertions enabled")
root=Path(sys.argv[1])
folder=Path(__file__).resolve().parent
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(raw):return hashlib.sha256(raw).hexdigest()
def params(r):return tuple(int(r[x]) for x in ['t','v','k','N'])
def uid(r):return params(r)+(r['array_sha256'],r['family_sha256'])
def load(file):return read(root/'table'/file)
rows=load('ca_table.csv')
gone={uid(r) for r in rows if r['tier']=='RETRACTED'}
rows=[r for r in rows if r['tier']=='CITED' or (r['tier']=='VERIFIED' and uid(r) not in gone)]
V={params(r):r for r in rows if r['tier']=='VERIFIED'}
table=defaultdict(list)
for src,rs in [('main',rows),('derived',load('derived.csv')),('frame',load('ca_frame.csv'))]:
 for r in rs:
  if r.get('tier','VERIFIED') not in ('VERIFIED','CITED'):continue
  t,v,k,n=params(r)
  table[t,v].append((n,k,src))
def best(t,v,k):return min(x for x in table[t,v] if x[1]>=k)
files={params(r):r['file'] for r in load('MANIFEST.csv')}
def affine(a,b,d):
 t,v,h,n=a
 path=re.search(r'certificate (table/certificates/[^, ]+)',V[a]['notes']).group(1)
 raw=[r.split() for r in (root/path).read_bytes().splitlines() if r.strip() and not r.startswith(b'#')]
 assert all(len(r)==h and all(v*v<=int(x)<2*v*v for x in r) for r in raw)
 header=f'cphf1 {len(raw)} {h} {v} 3\n'.encode()
 assert sha(header+b''.join(b' '.join(x)+b'\n' for x in raw))==V[a]['family_sha256']
 assert n==v+len(raw)*(v**3-v)
 p=root/'table/arrays'/files[b]
 data=(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes()).replace(b'\r\n',b'\n')
 assert sha(data)==V[b]['array_sha256']
 B=[list(map(int,s.split())) for s in data.splitlines()]
 assert len(B)==b[-1] and all(len(r)==d+1 and min(r)>=0 and max(r)<v for r in B)
 for x,y in itertools.combinations(zip(*B),2):assert len(set(zip(x,y)))==v*v
 # Actual added rows restricted to the original d, one shared column, and the d twins.
 extra=[r+[(x+s)%v for x in r[:d]] for r in B for s in range(1,v)]
 required={(x,y,z) for x in range(v) for y in range(v) if x!=y for z in range(v)}
 for i in range(d):
  for j in range(2*d+1):
   if j not in (i,i+d+1):assert {(r[i],r[i+d+1],r[j]) for r in extra}==required
 return path,files[b]
counts=Counter()
with (folder/'audit.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('v k N h A b B best best_width best_source status family pair'.split())
 for r in read(folder/'scan.csv'):
  v,k,n,h,A,b,B,prior=map(int,r.values())
  d=k-h
  assert 1<=d<=h and b>=d+(d<h) and n==A+(v-1)*B
  old,width,src=best(3,v,k)
  family=pair=''
  if old<=n:state='no_gain'
  else:
   assert best(3,v,h)[0]<=A and best(2,v,b)[0]<=B
   a=(3,v,h,A);p=(2,v,b,B)
   if a in V and p in V:
    if V[a]['family_sha256']:
     family,pair=affine(a,p,d);state='affine_extension'
    else:state='explicit_inputs'
   else:state='bound_only'
  counts[state]+=1
  w.writerow([v,k,n,h,A,b,B,old,width,src,state,family,pair])
print(counts)
