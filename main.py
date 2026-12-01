import os,json
from urllib.request import urlopen
E=0xF0F0F0F;O=0xF0F0F0F0;R=0x80808080;L=0x1010101;M=0xFFFFFFFF
PB=0xF0000000;PW=15;C=0x66000;K=0x666F600;V=(0,2,4,7,10,14,20,0)
NAMES=['%s%d'%(chr(97+(2*k if r%2==0 else 2*k+1)),r+1)for r in range(8)for k in range(4)]
S=((4,5,R),(3,4,L),(4,3,R),(5,4,L));I=(3,2,1,0);F=1000000;BUDGET=20000;TT={};NODES=[0]
class Abort(Exception):pass
def H(b,d):
 e,o,m=S[d]
 return((b&E&~m)<<e|(b&O&~m)<<o)&M if d<2 else(b&E&~m)>>e|(b&O&~m)>>o
def parse(p):
 b=[0,0,0,0]
 for i,c in enumerate(p[:32]):
  if c!='.':b['bBwW'.index(c)]|=1<<i
 return tuple(b),0 if p[33]=='b' else 1
def _J(b,s,f,t,o,k):
 a,c,d,e=b
 if s:
  if k:e=e&~f|t
  else:d=d&~f|t
  a&=~o;c&=~o
 else:
  if k:c=c&~f|t
  else:a=a&~f|t
  d&=~o;e&=~o
 return a,c,d,e
def _U(b,s,q,p,c,o):
 a,d,e,f=b
 k=(d if s==0 else f)&q
 z=(e|f) if s==0 else(a|d)
 w=a|d|e|f
 n=0
 for g in((0,1,2,3)if k else((0,1)if s==0 else(2,3))):
  v=H(q,g)&z
  if v:
   t=H(v,g)&~w
   if t:
    n=1;j=t.bit_length()-1
    if(bool((t&PB)if s==0 else(t&PW))and not k):o.append((p+(j,),c|v,1))
    else:_U(_J(b,s,q,t,v,k),s,t,p+(j,),c|v,o)
 if not n and c:o.append((p,c,0))
def gen_caps(b,s):
 a,c,d,e=b;m=a|c if s==0 else d|e;o=[];p=m
 while p:
  q=p&-p;p^=q;_U(b,s,q,(q.bit_length()-1,),0,o)
 return o
def gen_quiet(b,s):
 a,c,d,e=b;m,n=(a,c)if s==0 else(d,e);w=a|c|d|e;o=[];z=(0,1)if s==0 else(2,3)
 for g in z:
  y=H(m,g)&~w
  while y:
   t=y&-y;y^=t;j=t.bit_length()-1;o.append(((H(t,I[g]).bit_length()-1,j),0,bool((t&PB)if s==0 else(t&PW))))
 for g in range(4):
  y=H(n,g)&~w
  while y:
   t=y&-y;y^=t;j=t.bit_length()-1;o.append(((H(t,I[g]).bit_length()-1,j),0,0))
 return o
def apply_move(b,s,v):
 p,x,r=v;a,b,c,d=b;f=1<<p[0];t=1<<p[-1]
 if s:
  k=bool(d&f);c&=~f;d&=~f
  if r or k:d|=t
  else:c|=t
  a&=~x;b&=~x
 else:
  k=bool(b&f);a&=~f;b&=~f
  if r or k:b|=t
  else:a|=t
  c&=~x;d&=~x
 return a,b,c,d
def ev(b):
 a,c,d,e=b;s=(a.bit_count()-d.bit_count())*100+(c.bit_count()-e.bit_count())*175
 for r in range(8):
  m=15<<(4*r);s+=(a&m).bit_count()*V[r]-(d&m).bit_count()*V[7-r]
 s+=(((a|c)&C).bit_count()-((d|e)&C).bit_count())*4+(a&15).bit_count()*2-(d&0xF0000000).bit_count()*2+((c&K).bit_count()-(e&K).bit_count())*5
 return s
def ab(b,s,d,a,e,p):
 NODES[0]+=1
 if NODES[0]>BUDGET:raise Abort
 k=(b,s);y=TT.get(k);t=None
 if y:
  if y[0]>=d:
   v,g,t=y[1],y[2],y[3]
   if g==0:return v
   if g==1 and v>a:a=v
   elif g==2 and v<e:e=v
   if a>=e:return v
  else:t=y[3]
 z=gen_caps(b,s)
 if z:m=z
 else:
  m=gen_quiet(b,s)
  if not m:return-100000+p
  if d<=0:
   v=ev(b);return v if s==0 else-v
 q=[]
 for v in m:
  h,x,r=v
  if v==t:u=1000000
  elif x:u=x.bit_count()*100+(x&(b[3]if s==0 else b[1])).bit_count()*30+len(h)*10
  else:
   r0=h[0]>>2;r1=h[-1]>>2;u=(500 if r else 0)+(V[r1]-V[r0] if s==0 else V[7-r1]-V[7-r0])
  q.append((-u,v))
 q.sort(key=lambda t:t[0]);o=a;f=-F;w=None
 for _,v in q:
  u=-ab(apply_move(b,s,v),1-s,d-1 if d>0 else 0,-e,-a,p+1)
  if u>f:f=u;w=v
  if u>a:a=u
  if a>=e:break
 if len(TT)>300000:TT.clear()
 TT[k]=(d,f,2 if f<=o else 1 if f>=e else 0,w)
 return f
def choose(b,s,l):
 z=gen_caps(b,s);m=z if z else gen_quiet(b,s)
 if not m:return None
 if len(m)==1:return''.join(NAMES[x] for x in m[0][0])
 f=None;g=-F
 for v in m:
  u=ev(apply_move(b,s,v))
  if s:u=-u
  if u>g:g=u;f=v
 NODES[0]=0
 try:
  for d in range(2,13):
   ab(b,s,d,-F,F,0);y=TT.get((b,s))
   if y and y[3] is not None:f=y[3]
 except Abort:pass
 r=''.join(NAMES[x] for x in f[0])
 return l[0] if l and r not in l else r
def post(p,d):return json.loads(urlopen(U+p,data=json.dumps(d).encode()).read())
U=os.environ['MAKEFUN_ENV_URL']
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  b,s=parse(g['position']);v=choose(b,s,g.get('legal_moves')or[])
  if v is None:post('/resign',{'game':g['game']});break
  try:g=post('/move',{'game':g['game'],'move':v})
  except Exception:
   l=g.get('legal_moves')or[]
   if l:g=post('/move',{'game':g['game'],'move':l[0]})
   else:break
