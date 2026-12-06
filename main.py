import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
N=[-1]*128;J=[-1]*128
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for d,(a,c) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r2=r+a;f2=f+c
  if 0<=r2<8 and 0<=f2<8 and (r2+f2)%2==0:
   j=r2*4+(f2-r2%2)//2;N[i*4+d]=j
   r3=r+2*a;f3=f+2*c
   if 0<=r3<8 and 0<=f3<8 and (r3+f3)%2==0:J[i*4+d]=r3*4+(f3-r3%2)//2
def jp(b,i,p,pa,ca,ou):
 y=0
 for d in range(4) if abs(p)==2 else range(2) if p>0 else range(2,4):
  l=J[i*4+d]
  if l<0 or b[l]:continue
  m=N[i*4+d];q=b[m]
  if q==0 or q*p>0:continue
  y=1;b[m]=0;pa.append(l);ca.append(m)
  if abs(p)==1 and (l>27 if p>0 else l<4):ou.append((tuple(pa),tuple(ca),1))
  else:jp(b,l,p,pa,ca,ou)
  ca.pop();pa.pop();b[m]=q
 if not y and ca:ou.append((tuple(pa),tuple(ca),0))
def gn(b,s):
 cp=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  b[i]=0;jp(b,i,p,[i],[],cp);b[i]=p
 if cp:return cp
 ou=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  for d in range(4) if abs(p)==2 else range(2) if p>0 else range(2,4):
   t=N[i*4+d]
   if t>=0 and not b[t]:ou.append(((i,t),(),1 if abs(p)==1 and (t>27 if p>0 else t<4) else 0))
 return ou
def ap(b,m):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for q in m[1]:c[q]=0
 c[m[0][-1]]=(2 if p>0 else -2) if m[2] else p
 return c
def ev(b,s):
 m=0;t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;k=abs(p)==2;v=135 if k else 100
   if p>0:m+=v;t+=PK[i] if k else PM[i]
   else:m-=v;t-=PK[31-i] if k else PM[31-i]
 q=m+t+m*(24-n)//96
 return q if s>0 else -q
PM=[0]*32;PK=[0]*32;A=(0,0,2,4,7,11,16,0)
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;v=A[r]
 if 1<r<6 and 1<f<6:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 PM[i]=v;PK[i]=3*(min(f,7-f)+min(r,7-r))-6
T={};NN=[0];CAP=[6000];RD=[0]
class X(Exception):pass
def qs(b,s,a,be):
 NN[0]+=1
 if NN[0]>CAP[0]:raise X
 v=ev(b,s)
 if v>=be:return v
 if v>a:a=v
 ms=gn(b,s)
 if not ms:return -10000
 if not ms[0][1]:return v
 for m in ms:
  v=-qs(ap(b,m),-s,-be,-a)
  if v>=be:return v
  if v>a:a=v
 return a
def sr(b,s,d,a,be,nc):
 NN[0]+=1
 if NN[0]>CAP[0]:raise X
 if nc>=40:return 0
 if d<=0:return qs(b,s,a,be)
 k=(tuple(b),s,nc);e=T.get(k);a0=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gn(b,s)
 if not ms:return -10000+RD[0]-d
 bm=e[3] if e else 0
 if bm:
  try:ms.remove(bm);ms.insert(0,bm)
  except ValueError:pass
 else:ms.sort(key=lambda m:(-len(m[1]),-m[2]))
 bs=-10**9
 for m in ms:
  v=-sr(ap(b,m),-s,d-1,-be,-a,0 if m[1] else nc+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:break
 T[k]=(d,bs,1 if bs>=be else 2 if bs<=a0 else 0,bm)
 if len(T)>400000:T.clear()
 return bs
def nm(m):
 return "".join(chr(97+(i%4)*2+(i//4)%2)+str(i//4+1) for i in m[0])
def ch(ps,lg,pl,cl=360000):
 f=ps.split();b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in f[0]];s=1 if f[1]=="b" else -1
 if len(lg)<2:return lg[0]
 CAP[0]=60000-(pl>=120)*40000
 if cl<120000:CAP[0]=20000
 if cl<40000:CAP[0]=10000
 ms=gn(b,s)
 ms.sort(key=lambda m:(-len(m[1]),-m[2]))
 bm=ms[0];nc=int(f[2])
 for D in range(2,11,2):
  NN[0]=0;RD[0]=D
  try:
   a=-10**9;cm=bm
   for m in ms:
    v=-sr(ap(b,m),-s,D-1,-10**9,10**9,0 if m[1] else nc+1)
    if v>a:a=v;cm=m
   bm=cm;ms.remove(bm);ms.insert(0,bm)
  except X:break
 return nm(bm)
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"],g["plies"],g.get("clock_left_ms",360000))})
  print("game",g["game"],g["outcome"],"by",g["reason"],file=sys.stderr)
 print("done:",g.get("wins"),"won,",g.get("draws"),"drawn,",g.get("losses"),"lost",file=sys.stderr)
