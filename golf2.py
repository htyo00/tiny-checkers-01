# tiny-checkers engine — readable source (golfed); main.py is kit-compressed from this file.
import json,os,sys,urllib.request as u,urllib.error as X
R=[s>>2 for s in range(32)]
F=[(s&3)*2+(s>>2&1) for s in range(32)]
D=[1,1,-1,-1]
E=[-1,1,-1,1]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
M=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d in range(4):
  r,f=R[s]+D[d],F[s]+E[d]
  if 0<=r<8 and 0<=f<8:S[s][d]=r*4+(f>>1)
  r,f=r+D[d],f+E[d]
  if 0<=r<8 and 0<=f<8:J[s][d]=r*4+(f>>1);M[s][d]=S[s][d]
C=[0xF0000000,15]
A=[0,0,2,4,7,11,16,0]
P=[0]*32
Q=[0]*32
for s in range(32):
 r,f=R[s],F[s]
 m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6)else(4 if f==4 else 0)
 P[s]=m
 Q[s]=3*(min(f,7-f)+min(r,7-r))-6
KV=130
VB=[100+P[s] for s in range(32)]
VC=[KV+Q[s] for s in range(32)]
VD=[100+P[31-s] for s in range(32)]
VE=[KV+Q[31-s] for s in range(32)]
z=0x9E3779B97F4A7C15
def r_():
 global z
 z=(z*0x5851F42D4C957F2D+0x14057B7EF767814F)&0xFFFFFFFFFFFFFFFF
 z^=z>>29
 z=(z*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z^=z>>32
 return z
Z=[[r_() for _ in range(32)] for _ in range(4)]
Y=r_()
U=[r_() for _ in range(41)]
V=[r_() for _ in range(129)]
N=0
T={}
L=[[0,0] for _ in range(128)]
H=[0]*2048
BUD=8000
def bits(n):
 while n:
  b=n&-n
  yield b.bit_length()-1
  n^=b
def gen(B,W,K,side):
 us=B if side==0 else W
 th=W if side==0 else B
 oc=B|W
 mv=[]
 cp=[]
 def add(m,t):
  for i in range(len(mv)-1,-1,-1):
   if(mv[i]&31)!=(m&31):break
   if mv[i]==m and cp[i]==t:return
  mv.append(m);cp.append(t)
 def jumps(sq,kg,fi,la,oc,th,tk,st):
  any=False
  for d in range(fi,la+1):
   land=J[sq][d]
   if land<0 or(oc>>land)&1:continue
   mid=M[sq][d]
   if not(th>>mid)&1:continue
   any=True
   t=tk|(1<<mid)
   if not kg and(C[side]>>land)&1:add(st|(land<<5)|1024,t)
   else:jumps(land,kg,fi,la,oc&~(1<<mid),th&~(1<<mid),t,st)
  if not any and tk:add(st|(sq<<5),tk)
 u=us
 while u:
  b=u&-u
  sq=b.bit_length()-1
  u^=b
  kg=(K>>sq)&1
  f=0 if kg else(0 if side==0 else 2)
  l=3 if kg else(1 if side==0 else 3)
  jumps(sq,kg,f,l,oc&~(1<<sq),th,0,sq)
 if mv:return mv,cp
 u=us
 while u:
  b=u&-u
  sq=b.bit_length()-1
  u^=b
  kg=(K>>sq)&1
  f=0 if kg else(0 if side==0 else 2)
  l=3 if kg else(1 if side==0 else 3)
  for d in range(f,l+1):
   to=S[sq][d]
   if to>=0 and not(oc>>to)&1:
    mv.append(sq|(to<<5)|(1024 if(not kg and(C[side]>>to)&1)else 0));cp.append(0)
 return mv,cp
def scan(B,W,K,side):
 us=B if side==0 else W
 th=W if side==0 else B
 oc=B|W
 mv=False
 u=us
 while u:
  b=u&-u
  sq=b.bit_length()-1
  u^=b
  kg=(K>>sq)&1
  f=0 if kg else(0 if side==0 else 2)
  l=3 if kg else(1 if side==0 else 3)
  for d in range(f,l+1):
   land=J[sq][d]
   if land>=0 and not(oc>>land)&1:
    if(th>>M[sq][d])&1:return True,True
   to=S[sq][d]
   if to>=0 and not(oc>>to)&1:mv=True
 return False,mv
def parts(B,W,K):
 s=a=0
 for sq in bits(B):
  if(K>>sq)&1:s+=VC[sq];a+=KV
  else:s+=VB[sq];a+=100
 for sq in bits(W):
  if(K>>sq)&1:s-=VE[sq];a-=KV
  else:s-=VD[sq];a-=100
 return s,a,(B|W).bit_count()
def delta(B,W,K,side,m,c):
 fr=m&31
 to=(m>>5)&31
 wk=(K>>fr)&1
 nk=wk or((m>>10)&1)
 if side==0:
  ds=(VC[to] if nk else VB[to])-(VC[fr] if wk else VB[fr])
  dm=(KV if nk else 100)-(KV if wk else 100)
 else:
  ds=(VE[fr] if wk else VD[fr])-(VE[to] if nk else VD[to])
  dm=(KV if wk else 100)-(KV if nk else 100)
 dp=0
 cc=c
 while cc:
  b=cc&-cc
  sq=b.bit_length()-1
  cc^=b
  dp-=1
  if side==0:
   ds+=VE[sq] if(K>>sq)&1 else VD[sq]
   dm+=KV if(K>>sq)&1 else 100
  else:
   ds-=VC[sq] if(K>>sq)&1 else VB[sq]
   dm-=KV if(K>>sq)&1 else 100
 return ds,dm,dp
def mk(B,W,K,side,m,c):
 fr=m&31
 to=(m>>5)&31
 cr=(m>>10)&1
 us=B if side==0 else W
 th=W if side==0 else B
 nu=us^(1<<fr)|(1<<to)
 nt=th&~c
 nk=K&~c
 if(K>>fr)&1:nk^=(1<<fr)|(1<<to)
 elif cr:nk|=1<<to
 return(nu,nt,nk)if side==0 else(nt,nu,nk)
def ch(h,B,W,K,side,m,c,qu,gp):
 fr=m&31
 to=(m>>5)&31
 wk=(K>>fr)&1
 nh=h^Y^Z[side*2+wk][fr]
 cc=c
 while cc:
  b=cc&-cc
  sq=b.bit_length()-1
  nh^=Z[(1-side)*2+((K>>sq)&1)][sq]
  cc^=b
 nh^=Z[side*2+(wk or((m>>10)&1))][to]
 nq=0 if c else qu+1
 nh^=U[qu]^U[nq]
 lf=400-gp
 if lf<=128:nh^=V[lf]
 if lf-1<=128:nh^=V[lf-1]
 return nh
def sr(B,W,K,side,dep,al,be,pl,qu,gp,h,S,A,PC):
 global N
 N+=1
 if N>=BUD:return 0
 if qu>=40:return 0
 if gp>=400:return 0
 if dep<=0:
  cap,mov=scan(B,W,K,side)
  if not cap:
   if not mov:return-100000+pl
   s=S+A*(24-PC)//96
   return s if side==0 else-s
 mv,cp=gen(B,W,K,side)
 if not mv:return-100000+pl
 if pl>=128:
  s=S+A*(24-PC)//96
  return s if side==0 else-s
 ent=T.get(h)
 tm,tc=-1,0
 if ent is not None:
  d0,s0,fl,m0,c0=ent
  if d0>=dep:
   s=s0-pl if s0>100000-128 else(s0+pl if s0<-100000+128 else s0)
   if fl==1 or(fl==2 and s>=be)or(fl==3 and s<=al):return s
  tm,tc=m0,c0
 sc=[]
 k0,k1=L[pl]
 for i,m in enumerate(mv):
  c=cp[i]
  if m==tm and c==tc:s=1<<30
  elif c:
   v=0
   cc=c
   while cc:
    b=cc&-cc
    sq=b.bit_length()-1
    v+=KV if(K>>sq)&1 else 100
    cc^=b
   s=(1<<29)+v*2+(1 if(m>>10)&1 else 0)
  elif(m>>10)&1:s=1<<28
  elif m==k0:s=(1<<27)+1
  elif m==k1:s=1<<27
  else:s=H[side*1024+(m&1023)]
  sc.append((-s,i))
 sc.sort()
 a0=al
 best=-100001
 bm,bc=mv[sc[0][1]],cp[sc[0][1]]
 for pos,(_,i) in enumerate(sc):
  m,c=mv[i],cp[i]
  nB,nW,nK=mk(B,W,K,side,m,c)
  nh=ch(h,B,W,K,side,m,c,qu,gp)
  ds,dm,dp=delta(B,W,K,side,m,c)
  nq=0 if c else qu+1
  if dep>=3 and pos>=3 and not c and not((m>>10)&1):
   v=-sr(nB,nW,nK,side^1,dep-2,-be,-al,pl+1,nq,gp+1,nh,S+ds,A+dm,PC+dp)
   if N>=BUD:return 0
   if v>al:
    v=-sr(nB,nW,nK,side^1,dep-1,-be,-al,pl+1,nq,gp+1,nh,S+ds,A+dm,PC+dp)
  else:
   v=-sr(nB,nW,nK,side^1,dep-1,-be,-al,pl+1,nq,gp+1,nh,S+ds,A+dm,PC+dp)
  if N>=BUD:return 0
  if v>best:best,bm,bc=v,m,c
  if v>al:al=v
  if al>=be:
   if not c and not((m>>10)&1):
    if L[pl][0]!=m:L[pl][1]=L[pl][0];L[pl][0]=m
    H[side*1024+(m&1023)]+=dep*dep+1
   break
 fl=3 if best<=a0 else(2 if best>=be else 1)
 s=best+pl if best>100000-128 else(best-pl if best<-100000+128 else best)
 T[h]=(dep,s,fl,bm,bc)
 return best
def zh(B,W,K,side,qu,gp):
 h=0
 for sq in bits(B):h^=Z[0 if not(K>>sq)&1 else 1][sq]
 for sq in bits(W):h^=Z[2 if not(K>>sq)&1 else 3][sq]
 if side:h^=Y
 h^=U[qu]
 lf=400-gp
 if lf<=128:h^=V[lf]
 return h
def best(B,W,K,side,qu,gp):
 global N
 N=0
 mv,cp=gen(B,W,K,side)
 if len(mv)==1:return mv[0],cp[0]
 h=zh(B,W,K,side,qu,gp)
 S,A,PC=parts(B,W,K)
 od=list(range(len(mv)))
 bm,bc,bs=mv[0],cp[0],0
 for d in range(1,13):
  al=-100001
  sd=[]
  for i in od:
   m,c=mv[i],cp[i]
   nB,nW,nK=mk(B,W,K,side,m,c)
   nh=ch(h,B,W,K,side,m,c,qu,gp)
   ds,dm,dp=delta(B,W,K,side,m,c)
   v=-sr(nB,nW,nK,side^1,d-1,-100001,-al,1,0 if c else qu+1,gp+1,nh,S+ds,A+dm,PC+dp)
   if N>=BUD:break
   sd.append((v,i))
   if v>al:al=v
  if N>=BUD or not sd:break
  sd.sort(reverse=True)
  od=[i for _,i in sd]
  bm,bc,bs=mv[od[0]],cp[od[0]],sd[0][0]
  if bs>=100000-128:break
 return bm,bc
def parse(t):
 s,sd,q=t.split()
 B=W=K=0
 for i,ch in enumerate(s):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if sd=='b' else 1,int(q)
def capof(p):
 sq=[p[i:i+2]for i in range(0,len(p),2)]
 c=0
 for a,b in zip(sq,sq[1:]):
  if abs(int(b[1])-int(a[1]))==2:
   f=(ord(a[0])+ord(b[0]))//2
   r=(int(a[1])+int(b[1]))//2
   fi=f-97
   c|=1<<((r-1)*4+(fi>>1))
 return c
def sqix(n):
 fi=ord(n[0])-97
 r=int(n[1])-1
 return r*4+(fi>>1)
U_=os.environ.get('MAKEFUN_ENV_URL')or sys.exit('MAKEFUN_ENV_URL is not set')
def post(p,bo):
 q=u.Request(U_+p,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except X.HTTPError as e:sys.exit(f'{p}: HTTP {e.code} {e.read().decode(errors="replace")}')
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  B,W,K,side,qu=parse(g['position'])
  m,c=best(B,W,K,side,qu,g['plies'])
  fr,to=m&31,(m>>5)&31
  ch_=None
  for lm in g['legal_moves']:
   sq=[lm[i:i+2]for i in range(0,len(lm),2)]
   if sqix(sq[0])==fr and sqix(sq[-1])==to and capof(lm)==c:ch_=lm;break
  if ch_ is None:sys.exit(f"no legal move matches {m} caps={c:x}")
  g=post('/move',{'game':g['game'],'move':ch_})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
