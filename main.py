import json,os,sys,urllib.request as q
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("x")
F="abcdefgh";CAP=12000;INF=10**9;N=[0];TT={}
PM=[0]*64;PK=[0]*64;JT=[];ST=[]
for s in range(64):
 r,f=s//8,s%8;PM[s]=100+6*r+2*(1<f<6)+3*(r==0);PK[s]=175+(12-abs(2*f-7)-abs(2*r-7))//2;j=[];t=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;t.append(x*8+y if 0<=x<8 and 0<=y<8 else -1);X,Y=r+2*a,f+2*b;j.append((x*8+y,X*8+Y)if 0<=X<8 and 0<=Y<8 else(-1,-1))
 JT.append(j);ST.append(t)
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
def vl(p,s):return(PM,PK)[(p+1)%2][s if p<3 else 63-s]
def post(p,b):
 w=q.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(w)as r:return json.load(r)
 except Exception as x:sys.exit(x)
def parse(p):
 b=[0]*64;B=[];W=[]
 for i,c in enumerate(p.split()[0]):
  r=i//4;f=(i%4)*2+r%2
  if c!='.':
   s=r*8+f;k="bBwW".index(c)+1;b[s]=k;(B if k<3 else W).append(s)
 return b,B,W
def move_str(p):return"".join(F[s%8]+str(s//8+1)for s in p)
def J(b,s,w,p,h,o):
 k=w<3;f=0
 for d in D[w]:
  m,t=JT[s][d]
  if t<0:continue
  v=b[m]
  if v and(v<3)!=k and b[t]==0:
   f=1;g=h+(100 if v in(1,3)else 175);b[m]=0;b[s]=0;b[t]=w
   if(k and t//8==7)or(not k and t//8==0):o.append((p+(t,),g+50))
   else:J(b,t,w,p+(t,),g,o)
   b[t]=0;b[s]=w;b[m]=v
 if not f and len(p)>1:o.append((p,h))
def gen(t,s):
 b,B,W=t;C=[];S=[]
 for q in(B if s==0 else W):
  w=b[q];n=len(C);J(b,q,w,(q,),0,C)
  if len(C)>n:continue
  for d in D[w]:
   x=ST[q][d]
   if x>=0 and b[x]==0:S.append(((q,x),50 if(w==1 and x//8==7)or(w==3 and x//8==0)else 0))
 return C if C else S
def score_of(t):
 s=0
 for q in t[1]:s+=vl(t[0][q],q)
 for q in t[2]:s-=vl(t[0][q],q)
 return s
def ev(t,c):
 n=len(t[1])+len(t[2]);return c+c*(12-n)//25 if n<=12 and c else c
def apply_move(t,c,p):
 b,B,W=t;w=b[p[0]];o=w;k=w<3;M=B if k else W;E=W if k else B;d=0;T=[]
 for a,z in zip(p,p[1:]):
  if abs(z-a)>9:
   m=(a+z)//2;v=b[m];T.append((m,v));b[m]=0;E.remove(m);d+=vl(v,m) if k else-vl(v,m)
 b[p[0]]=0
 if w==1 and p[-1]//8==7:w=2
 elif w==3 and p[-1]//8==0:w=4
 b[p[-1]]=w;M[M.index(p[0])]=p[-1];m=vl(w,p[-1])-vl(o,p[0]);d+=m if k else-m
 return o,T,d
def undo_move(t,p,w,T,d):
 b,B,W=t;k=w<3;M=B if k else W;E=W if k else B;b[p[-1]]=0;b[p[0]]=w;M[M.index(p[-1])]=p[0]
 for q,v in T:b[q]=v;E.append(q)
def O(m,t):
 m.sort(key=lambda x:(x[0]!=t,-x[1],x[0]));return m
def Q(t,c,a,y,s,p):
 N[0]+=1
 if N[0]>CAP:raise Exception
 z=ev(t,c)if s==0 else-ev(t,c)
 if z>=y:return y
 if z>a:a=z
 m=gen(t,s)
 if not m:return-10000-p
 C=[x for x in m if len(x[0])>2 or abs(x[0][1]-x[0][0])>9]
 if not C or p>40:return a
 for q,_ in O(C,None):
  w,T,d=apply_move(t,c,q);v=-Q(t,c+d,-y,-a,1-s,p+1);undo_move(t,q,w,T,d)
  if v>=y:return y
  if v>a:a=v
 return a
def S(t,c,d,a,y,s,p):
 N[0]+=1
 if N[0]>CAP:raise Exception
 if d==0:return Q(t,c,a,y,s,0)
 k=(bytes(t[0]),s);e=TT.get(k);m=None
 if e and e[0]>=d:
  _,v,f,m=e
  if f==0:return v
  if f==1 and v<=a:return v
  if f==2 and v>=y:return v
 M=gen(t,s)
 if not M:return-10000-d
 b=-INF;B=None;g=a
 for q,_ in O(M,m):
  w,T,x=apply_move(t,c,q);v=-S(t,c+x,d-1,-y,-g,1-s,p+1);undo_move(t,q,w,T,x)
  if v>b:b=v;B=q
  if v>g:g=v
  if g>=y:break
 if len(TT)>300000:TT.clear()
 TT[k]=(d,b,1 if b<=a else 2 if b>=y else 0,B)
 return b
def choose(t,c,s):
 M=gen(t,s)
 if len(M)==1:return M[0][0]
 b=M[0][0]
 for d in range(1,41):
  N[0]=0;w=TT.get((bytes(t[0]),s),(0,0,0,None))[3]
  try:
   v=-INF;a=-INF
   for q,_ in O(M,w):
    x,T,z=apply_move(t,c,q);r=-S(t,c+z,d-1,-INF,-a,1-s,1);undo_move(t,q,x,T,z)
    if r>v:v=r;b=q
    if r>a:a=r
  except Exception:break
 return b
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   P=g["position"];t=parse(P);s=0 if P.split()[1]=="b" else 1
   m=move_str(choose(t,score_of(t),s))
   if m not in g["legal_moves"]:m=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":m})
  print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
 print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
