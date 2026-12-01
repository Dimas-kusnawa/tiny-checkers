import json,os,urllib.request as u
F="abcdefgh"
def post(p,b):
 with u.urlopen(os.environ["MAKEFUN_ENV_URL"]+p,json.dumps(b).encode())as s:return json.load(s)
R=[s>>2 for s in range(32)]
C=[(s&3)*2+(s>>2&1)for s in range(32)]
N=[F[C[s]]+str(R[s]+1)for s in range(32)]
S=[-1]*128
for s in range(32):
 for d in range(4):
  r=R[s]+(1,1,-1,-1)[d];f=C[s]+(-1,1,-1,1)[d]
  if 0<=r<8 and 0<=f<8:S[s*4+d]=r*4+(f>>1)
J=[S[S[i]*4+i%4]if S[i]>=0 else-1 for i in range(128)]
A=(0,0,2,4,7,11,16,0)
MP=tuple(A[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(r==0)*((f in(2,6))*8+(f==4)*4)for r,f in zip(R,C))
KP=tuple(3*(min(f,7-f)+min(r,7-r))-6 for r,f in zip(R,C))
MW=tuple(MP[31-s]for s in range(32))
def parse(t):
 p=t.split();B=W=K=0
 for i,c in enumerate(p[0]):
  if c in"bB":B|=1<<i
  elif c in"wW":W|=1<<i
  if c in"BW":K|=1<<i
 return B,W,K,p[1]=="w",int(p[2])
def dr(k,sd):return(0,1,2,3)if k else(0,1)if not sd else(2,3)
def ls(m):return(m&-m).bit_length()-1
def cr(sd,l):return sd==0 and l>=28 or sd and l<4
def jumps(sq,k,oc,th,tk,pa,ou,sd):
 a=0
 for d in dr(k,sd):
  l=J[sq*4+d]
  if l<0 or(oc>>l)&1:continue
  m=S[sq*4+d]
  if not(th>>m)&1:continue
  a=1;n=tk|1<<m;np=pa+(l,)
  if not k and cr(sd,l):ou.append((np,n,1))
  else:jumps(l,k,oc&~(1<<m),th&~(1<<m),n,np,ou,sd)
 if not a and tk:ou.append((pa,tk,0))
def gen(B,W,K,sd):
 us=(B,W)[sd];th=(W,B)[sd];oc=B|W;ou=[]
 m=us
 while m:
  s=ls(m);m&=m-1
  jumps(s,(K>>s)&1,oc&~(1<<s),th,0,(s,),ou,sd)
 if ou:return ou
 m=us
 while m:
  s=ls(m);m&=m-1
  k=(K>>s)&1
  for d in dr(k,sd):
   t=S[s*4+d]
   if t>=0 and not(oc>>t)&1:ou.append(((s,t),0,1 if not k and cr(sd,t)else 0))
 return ou
ND=8000
KV=175
MATE=100000
EV=0x0F0F0F0F;OD=~EV&0xFFFFFFFF;LT=0x01010101;RT=LT<<7
def stp(m,up,oc):
 return(((m<<4)|((m&OD&~RT)<<5)|((m&EV&~LT)<<3))&0xFFFFFFFF if up else((m>>4)|((m&OD&~RT)>>3)|((m&EV&~LT)>>5)))&~oc
def ev(B,W,K,sd):
 mat=0;pos=0;cnt=0
 for m,tt,sg in((B,MP,1),(W,MW,-1)):
  while m:
   s=ls(m);m&=m-1;cnt+=1
   if(K>>s)&1:mat+=sg*KV;pos+=sg*KP[s]*2
   else:mat+=sg*100;pos+=sg*tt[s]
 s=mat+pos+mat*(24-cnt)//96
 oc=B|W
 s+=2*(stp(B&~K,1,oc).bit_count()+(stp(B&K,1,oc)|stp(B&K,0,oc)).bit_count()-stp(W&~K,0,oc).bit_count()-(stp(W&K,1,oc)|stp(W&K,0,oc)).bit_count())
 return s if sd==0 else -s
def mk(st,m):
 B,W,K,sd,q=st;p,c,cr=m;f=p[0];t=p[-1]
 if sd==0:B^=(1<<f)|(1<<t);W&=~c
 else:W^=(1<<f)|(1<<t);B&=~c
 K&=~c
 if(K>>f)&1:K^=(1<<f)|(1<<t)
 elif cr:K|=1<<t
 return B,W,K,sd^1,0 if c else q+1
TT={};KL={};HI={}
class Ab(Exception):pass
def sr(st,d,a,b,pl,gp):
 sr.n+=1
 if sr.n>ND:raise Ab
 B,W,K,sd,q=st
 if q>=40:return 0
 mv=gen(B,W,K,sd)
 if not mv:return -MATE+pl
 if gp+pl>=400:return 0
 if d<=0 and not mv[0][1]:return ev(B,W,K,sd)
 key=(B,W,K,sd,q,gp+pl)
 e=TT.get(key);tm=None
 if e:
  sc,dp,fl,tm=e
  if dp>=d and(fl==1 or fl==2 and sc>=b or fl==3 and sc<=a):return sc
 kl=KL.get(pl);ol=[]
 for i,m in enumerate(mv):
  p,c,cr=m;f=p[0];t=p[-1]
  s=600 if m==tm else 500+c.bit_count()*4+(c&K).bit_count()+(1 if cr else 0)if c else 400 if cr else 301 if m==kl else min(HI.get((sd,f,t),0),299)
  ol.append((-s,i,m))
 ol.sort()
 best=-10**5;bmv=ol[0][2];a0=a
 for _,_,m in ol:
  sc=-sr(mk(st,m),d-1,-b,-a,pl+1,gp)
  if sc>best:best=sc;bmv=m
  if sc>a:a=sc
  if a>=b:
   if not m[1] and not m[2]:
    KL[pl]=m;hk=(sd,m[0][0],m[0][-1]);HI[hk]=HI.get(hk,0)+d*d+1
   break
 TT[key]=(best,d,3 if best<=a0 else 2 if best>=b else 1,bmv)
 return best
def tx(p):return "".join(N[s]for s in p)
def choose(pos,gp,legal):
 st=parse(pos);mv=gen(*st[:4])
 if len(mv)==1:return tx(mv[0][0])
 sr.n=0;TT.clear();KL.clear();HI.clear()
 order=list(mv);bmv=mv[0]
 for d in range(1,65):
  al=-10**5;sc=[]
  try:
   for m in order:
    sc.append((-sr(mk(st,m),d-1,-10**5,-al,1,gp),m));al=max(al,sc[-1][0])
  except Ab:break
  sc.sort(key=lambda x:-x[0]);order=[m for _,m in sc];bmv=order[0]
  if sc[0][0]>=99872:break
 return tx(bmv[0])if tx(bmv[0])in legal else legal[0]
while 1:
 g=post("/game",{})
 if g["status"][0]=="d":break
 while g["status"][0]=="y":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["plies"],g["legal_moves"])})
