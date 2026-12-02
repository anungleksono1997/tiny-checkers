import json,os,sys,urllib.request as q
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
V=(0,100,260,100,260)
P=(-2,8,4,8,3,3,3,1,6,12,12,8,15,19,19,13,22,28,28,24,36,40,40,34,53,55,55,55,0,0,0,-2)
K=(-8,0,4,-4,0,8,4,-4,0,8,12,4,8,16,12,4,4,12,16,8,4,12,8,0,-4,4,8,0,-4,4,0,-8)
def S(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
N=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 N.append(tuple((S(r+d,f+e),S(r+2*d,f+2*e))for d,e in((1,-1),(1,1),(-1,-1),(-1,1))))
D={1:(0,1),2:(0,1,2,3),3:(2,3),4:(0,1,2,3)}
def post(p,d):
 r=q.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 return json.load(q.urlopen(r))
def B(t):return [{".":0,"b":1,"B":2,"w":3,"W":4}[c]for c in t.split()[0]]
def J(b,sq,pc,pa,ca,out,sd):
 m=0
 for d in D[pc]:
  mid,land=N[sq][d]
  if mid<0 or land<0 or b[land]:continue
  e=b[mid]
  if not e or(e>=3)==(sd==1):continue
  c=b[mid];b[mid]=0;b[sq]=0;b[land]=pc
  if pc in(1,3)and(land>>2)==(7 if pc==1 else 0):out.append((pa+(land,),ca+(mid,)))
  else:J(b,land,pc,pa+(land,),ca+(mid,),out,sd)
  b[mid]=c;b[sq]=pc;b[land]=0;m=1
 if not m and len(pa)>1:out.append((pa,ca))
def G(b,sd):
 o=(1,2)if sd==0 else(3,4);c=[]
 for sq in range(32):
  if b[sq]in o:J(b,sq,b[sq],(sq,),(),c,sd)
 if c:return c
 m=[]
 for sq in range(32):
  if b[sq]in o:
   for d in D[b[sq]]:
    mid,_=N[sq][d]
    if mid>=0 and not b[mid]:m.append(((sq,mid),()))
 return m
def A(b,mv):
 pa,ca=mv;pc=b[pa[0]];b[pa[0]]=0;t=[]
 for c in ca:t.append((c,b[c]));b[c]=0
 cr=pc in(1,3)and(pa[-1]>>2)==(7 if pc==1 else 0)
 b[pa[-1]]=pc+1 if cr else pc
 return(pc,t,cr,pa)
def Z(b,mv,u):
 pc,t,cr,pa=u;b[pa[-1]]=0;b[pa[0]]=pc
 for c,p in t:b[c]=p
def E(b,sd):
 m=0;p=0;nb=nw=0
 for i,pc in enumerate(b):
  if pc:
   if pc<=2:nb+=1;m+=V[pc];p+=P[i]if pc==1 else K[i]
   else:nw+=1;m-=V[pc];p-=P[31-i]if pc==3 else K[31-i]
 n=nb+nw;s=m+p+m*(24-n)//96
 return s if sd==0 else -s
M=100000
class T:
 def __init__(s,n=18000):
  s.b=n;s.n=0;s.d=0;s.l=None;s.t={};s.k={};s.h={};s.a=0
 def C(s,b,sd,dep,al,be,pl,qu):
  s.n+=1
  if s.l is not None and s.n>=s.l:s.a=1;return 0
  if qu>=40:return 0
  key=(bytes(b),sd,qu);e=s.t.get(key)
  if e and e[0]>=dep:
   v,f=e[1],e[2]
   if f==0 or(f==1 and v>=be)or(f==2 and v<=al):return v
  mv=G(b,sd)
  if not mv:return -M+pl
  cap=bool(mv[0][1])
  if dep<=0 and not cap:return E(b,sd)
  if dep<0:dep=0
  tm=e[3]if e else None
  def o(m):
   if m==tm:return(0,0)
   pa,ca=m
   if ca:
    v=sum(V[b[c]]for c in ca);cr=1 if b[pa[0]]in(1,3)and(pa[-1]>>2)==(7 if b[pa[0]]==1 else 0)else 0
    return(1,-v-cr)
   if b[pa[0]]in(1,3)and(pa[-1]>>2)==(7 if b[pa[0]]==1 else 0):return(2,0)
   if s.k.get((pl,m)):return(3,0)
   return(4,-s.h.get(m,0))
  mv.sort(key=o)
  be2=-M-1;bm=mv[0];a0=al
  for m in mv:
   u=A(b,m);sc=-s.C(b,sd^1,dep-1,-be,-al,pl+1,0 if m[1]else qu+1);Z(b,m,u)
   if s.a:return 0
   if sc>be2:be2=sc;bm=m
   if sc>al:al=sc
   if al>=be:
    if not m[1]:s.k[(pl,m)]=1;s.h[m]=s.h.get(m,0)+dep*dep
    break
  f=0 if be2>a0 and be2<be else(1 if be2>=be else 2)
  s.t[key]=(dep,be2,f,bm)
  return be2
 def R(s,b,sd,qu):
  mv=G(b,sd)
  if not mv:return None
  if len(mv)==1:return mv[0]
  o=list(mv);be=mv[0];d=1;s.n=0;s.d=0
  while 1:
   s.l=None if d==1 else s.b;s.a=0;al=-M-1;sc=[]
   for m in o:
    u=A(b,m);v=-s.C(b,sd^1,d-1,-M-1,-al,1,0 if m[1]else qu+1);Z(b,m,u)
    if s.a:break
    sc.append((v,m))
    if v>al:al=v
   if s.a:break
   sc.sort(key=lambda x:-x[0]);o=[m for _,m in sc];be=o[0];s.d=d
   if sc[0][0]>=M-100:break
   d+=1
   if d>40:break
  return be
t=T()
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=B(g["position"]);sd=0 if g["position"].split()[1]=="b" else 1
  mv=t.R(b,sd,int(g["position"].split()[2]))
  ms="".join(F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)for i in mv[0])
  g=post("/move",{"game":g["game"],"move":ms})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
