# checkers
import os,json as j,urllib.request as u
NB=int(os.getenv("NODE_BUDGET",8e3))
A=[0,0,2,4,7,11,16,0]
S=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);s=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  n=r+a;m=f+b;s.append(n*4+(m-(n&1))//2 if 0<=n<8 and 0<=m<8 else -1)
 S.append(s)
J=[[S[S[q][d]][d] if S[q][d]>=0 else-1 for d in range(4)]for q in range(32)]
TT={};KL=[[0]*2 for _ in range(65)];H=[[[0]*32 for _ in range(32)]for _ in range(2)]
N=0;PL=0
class X(Exception):pass
def dr(sd,kg):return range(4) if kg else(0,1) if sd<1 else(2,3)
def gen(B,W,K,sd):
 me=(B,W)[sd];op=(W,B)[sd];oc=B|W;out=[]
 def dfs(c,st,cap,oc2,kg,pa):
  fd=0
  for d in dr(sd,kg):
   m=S[c][d];l=J[c][d]
   if m>=0 and l>=0 and(op>>m)&1 and not(cap>>m)&1 and not(oc2>>l)&1:
    fd=1;nc=cap|1<<m
    if not kg and(l>27 if sd<1 else l<4):out.append((st,l,nc,pa+(l,)))
    else:dfs(l,st,nc,oc2&~(1<<m),kg,pa+(l,))
  if not fd and cap:out.append((st,c,cap,pa))
 for q in range(32):
  if me>>q&1:dfs(q,q,0,oc&~(1<<q),(K>>q)&1,(q,))
 if out:return out
 for q in range(32):
  if me>>q&1:
   for d in dr(sd,(K>>q)&1):
    t=S[q][d]
    if t>=0 and not(oc>>t)&1:out.append((q,t,0,(q,t)))
 return out
def ev(B,W,K,sd):
 s=0;m=0;n=0
 for q in range(32):
  b=B>>q&1;w=W>>q&1
  if b|w:
   n+=1;r=q>>2;f=(q&3)*2+(r&1);k=K>>q&1;z=1 if b else-1;g=f if b else 7-f
   if k:v=144+3*(min(f,7-f)+min(r,7-r))
   else:
    v=100+A[(7-r,r)[b]]
    if 2<=r<=5 and 2<=f<=5:v+=3
    if f==0 or f==7:v-=1
    if r==7-7*b:
     if g in(2,6):v+=8
     elif g==4:v+=4
   s+=z*v;m+=z*(150 if k else 100)
 u=s+m*(24-n)//96
 return u if sd==0 else-u
def ap(B,W,K,sd,f,t,c):
 if sd<1:B=B^1<<f|1<<t;W&=~c
 else:W=W^1<<f|1<<t;B&=~c
 k=K>>f&1 or(t>27 if sd<1 else t<4)
 K=K&~c&~(1<<f)
 if k:K|=1<<t
 return B,W,K
def ok(mv,tm,sd,pl,K):
 f,t,c,_=mv;v=0
 if mv==tm:v+=1000000
 if c:v+=100*c.bit_count()+50*(K&c).bit_count()
 if not(K>>f&1)and(t>27 if sd<1 else t<4):v+=500
 if mv==KL[pl][0]:v+=1000
 elif mv==KL[pl][1]:v+=900
 return v+H[sd][f][t]
def nm(B,W,K,sd,q,d,a,b,pl):
 global N
 N+=1
 if N>NB:raise X
 if q>39 or PL+pl>399:return 0
 y=(B,W,K,sd,q,PL+pl if PL+pl>359 else 0)
 e=TT.get(y)
 if e and e[0]>=d:
  s=e[1]+pl*((e[1]<-90000)-(e[1]>90000))
  if e[2]==0 or(e[2]==1 and s>=b)or(e[2]==2 and s<=a):return s
 if d<1:return qs(B,W,K,sd,q,pl,a,b)
 ms=gen(B,W,K,sd)
 if not ms:return-100000+pl
 tm=e[3] if e else 0
 ms.sort(key=lambda mv:-ok(mv,tm,sd,pl,K))
 bs=-1e9;bm=ms[0];ao=a
 for mv in ms:
  f,t,c,_=mv;B2,W2,K2=ap(B,W,K,sd,f,t,c)
  s=-nm(B2,W2,K2,1-sd,0 if c else q+1,d-1,-b,-a,pl+1)
  if s>bs:bs=s;bm=mv
  if s>a:a=s
  if a>=b:
   if not c:KL[pl][1]=KL[pl][0];KL[pl][0]=mv;H[sd][f][t]+=d*d
   break
 TT[y]=(d,bs+pl*((bs>90000)-(bs<-90000)),2 if bs<=ao else 1 if bs>=b else 0,bm)
 return bs
def qs(B,W,K,sd,q,pl,a,b):
 global N
 N+=1
 if N>NB:raise X
 if q>39 or PL+pl>399:return 0
 ms=gen(B,W,K,sd)
 if not ms:return-100000+pl
 st=ev(B,W,K,sd)
 if not ms[0][2]:return st
 if st>=b:return st
 if st>a:a=st
 for mv in ms:
  f,t,c,_=mv;B2,W2,K2=ap(B,W,K,sd,f,t,c)
  s=-qs(B2,W2,K2,1-sd,0,pl+1,-b,-a)
  if s>=b:return s
  if s>a:a=s
 return a
def bm(B,W,K,sd,q):
 global N
 ms=gen(B,W,K,sd)
 if len(ms)==1:return ms[0]
 best=ms[0]
 for d in range(1,65):
  try:
   N=0
   a=-1e9;b=1e9;bs=-1e9;bb=best
   for mv in ms:
    f,t,c,_=mv;B2,W2,K2=ap(B,W,K,sd,f,t,c)
    s=-nm(B2,W2,K2,1-sd,0 if c else q+1,d-1,-b,-a,1)
    if s>bs:bs=s;bb=mv
    if s>a:a=s
   best=bb;ms.remove(bb);ms.insert(0,bb)
  except X:break
 return best
U=os.getenv("MAKEFUN_ENV_URL","")
def go(g):
 global PL
 p=g["position"].split();s=p[0];sd=p[1]!="b";q=int(p[2]);PL=g.get("plies",0)
 B=W=K=0
 for i,v in enumerate(s):
  if v!=".":
   if v in"bB":B|=1<<i
   else:W|=1<<i
   if v.isupper():K|=1<<i
 f,t,c,pa=bm(B,W,K,sd,q)
 return"".join(chr(97+(x&3)*2+(x>>2&1))+str(x//4+1)for x in pa)
def post(p,d):
 r=u.Request(U+p,data=j.dumps(d).encode(),headers={"Content-Type":"application/json"})
 return j.load(u.urlopen(r))
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":g=post("/move",{"game":g["game"],"move":go(g)})
