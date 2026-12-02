# tiny-checkers-01: 4KB checkers engine (WCDF: men capture forward only).
# Negamax + alpha-beta + transposition table + capture quiescence,
# sized by a fixed node budget (LIM) - never by a clock, so replays match.
import os,json
from urllib.request import urlopen,Request
DR=(1,1),(-1,1),(1,-1),(-1,-1)
def sq(i):return chr(97+i%8)+str(i//8+1)
def jmp(b,i,p,s,path,out):
 f,r=i%8,i//8;done=1
 for df,dr in DR:
  if abs(p)==1 and dr!=s:continue
  mf,mr,lf,lr=f+df,r+dr,f+2*df,r+2*dr
  if 0<=lf<8 and 0<=lr<8:
   m=b[mr*8+mf]
   if m and m*s<0 and not b[lr*8+lf]:
    done=0;nb=b[:];nb[i]=0;nb[mr*8+mf]=0
    if abs(p)==1 and lr==(7 if s>0 else 0):
     nb[lr*8+lf]=2*p;out.append((nb,path+(lr*8+lf,)))
    else:
     nb[lr*8+lf]=p;jmp(nb,lr*8+lf,p,s,path+(lr*8+lf,),out)
 if done and len(path)>1:out.append((b,path))
def gen(b,s):
 C=[];Q=[]
 for i,p in enumerate(b):
  if not p or p*s<1:continue
  jmp(b,i,p,s,(i,),C)
  f,r=i%8,i//8
  for df,dr in DR:
   if abs(p)==1 and dr!=s:continue
   nf,nr=f+df,r+dr
   if 0<=nf<8 and 0<=nr<8 and not b[nr*8+nf]:
    nb=b[:];nb[i]=0;nb[nr*8+nf]=2*p if abs(p)==1 and nr==(7 if s>0 else 0) else p
    Q.append((nb,(i,nr*8+nf)))
 if C:C.sort(key=lambda m:-len(m[1]));return C,1
 Q.sort(key=lambda m:-len(m[1]));return Q,0
def ev(b):
 t=0
 for i,p in enumerate(b):
  if not p:continue
  r=i//8;f=i%8
  if abs(p)==2:v=190
  else:
   a=r if p>0 else 7-r;v=100+1*a+(28 if a==0 else 0)
  if 2<=f<=5 and 2<=r<=5:v+=9
  t+=v if p>0 else -v
 return t
N=[0];LIM=11000;TT={};HIST={}
class TO(Exception):pass
def qs(b,s,a,be,ply):
 M,cap=gen(b,s)
 if not M:return -99999+ply
 if not cap:return s*ev(b)
 v=-10**9
 for nb,_ in M:
  v=max(v,-qs(nb,-s,-be,-a,ply+1));a=max(a,v)
  if a>=be:break
 return v
def neg(b,s,d,a,be,ply):
 N[0]+=1
 if N[0]>LIM:raise TO
 if d<=0:return qs(b,s,a,be,ply)
 M,cap=gen(b,s)
 if not M:return -99999+ply
 k=(bytes([x+2 for x in b]),s);e=TT.get(k);bm=None;a0,be0=a,be
 if e and e[0]>=d:
  _,val,fl,bm=e
  if fl==0:return val
  if fl==1:a=max(a,val)
  else:be=min(be,val)
  if a>=be:return val
 if bm is not None:M.sort(key=lambda m:0 if m[1]==bm else 1)
 elif not cap:M.sort(key=lambda m:-HIST.get((m[1][0],m[1][-1]),0))
 v=-10**9;best=None
 for nb,path in M:
  sc=-neg(nb,-s,d-1,-be,-a,ply+1)
  if sc>v:v,best=sc,path
  a=max(a,v)
  if a>=be:
   if not cap:HIST[(path[0],path[-1])]=HIST.get((path[0],path[-1]),0)+d*d
   break
 if len(TT)>40000:TT.clear()
 TT[k]=(d,v,2 if v<=a0 else(1 if v>=be0 else 0),best)
 return v
def choose(b,s):
 M,_=gen(b,s)
 if len(M)<=1:return M[0][1]
 best=M[0][1];N[0]=0;d=1
 try:
  while d<40:
   v=-10**9;cur=best;scored=[]
   for nb,path in M:
    sc=-neg(nb,-s,d-1,-10**9,10**9,1)
    scored.append((sc,path))
    if sc>v:v,cur=sc,path
   best=cur
   rk={p:x for x,p in scored};M.sort(key=lambda m:-rk.get(m[1],-10**9))
   d+=1
 except TO:pass
 return best
def post(p,d):
 q=Request(E+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.loads(urlopen(q).read())
def parse(t):
 f=t.split();b=[0]*64
 for i,c in enumerate(f[0]):
  if c!='.':
   r=i//4;b[r*8+(i%4)*2+r%2]={'b':1,'B':2,'w':-1,'W':-2}[c]
 return b,1 if f[1]=='b' else -1
E=os.environ['MAKEFUN_ENV_URL']
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b,s=parse(g['position']);mv=''.join(map(sq,choose(b,s)))
  if mv not in g['legal_moves']:mv=max(g['legal_moves'],key=len)
  g=post('/move',{'game':g['game'],'move':mv})
