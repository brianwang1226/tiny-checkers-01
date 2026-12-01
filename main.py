import json,os,sys,urllib.request as q
# tiny checkers: CAP 12000 nodes/move, deterministic, stdlib only
X=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("x")
H="abcdefgh";LIM=12000;BIG=10**9;n=[0];C={}
A=[0]*64;K=[0]*64;J=[];T=[]
for s in range(64):
 r,f=s//8,s%8;A[s]=100+6*r+2*(1<f<6)+3*(r<1);K[s]=175+(12-abs(2*f-7)-abs(2*r-7))//2;j=[];t=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;u,v=r+2*a,f+2*b;t.append(x*8+y if 0<=x<8 and 0<=y<8 else -1);j.append((x*8+y,u*8+v)if 0<=u<8 and 0<=v<8 else(-1,-1))
 J.append(j);T.append(t)
I=[(),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def V(p,s):return(A,K)[(p+1)%2][s if p<3 else 63-s]
def R(p,b):
 w=q.Request(X+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(w)as r:return json.load(r)
 except Exception as x:sys.exit(x)
def Y(p):
 b=[0]*64;B=[];W=[]
 for i,c in enumerate(p.split()[0]):
  r,f=i//4,(i%4)*2+(i//4)%2
  if c!='.':
   s=r*8+f;k="bBwW".index(c)+1;b[s]=k;(B if k<3 else W).append(s)
 return b,B,W
def L(p):return"".join(H[s%8]+str(s//8+1)for s in p)
def F(b,s,w,p,h,o):
 k=w<3;f=0
 for d in I[w]:
  m,t=J[s][d]
  if t<0:continue
  v=b[m]
  if v and(v<3)!=k and b[t]==0:
   f=1;g=h+(100 if v in(1,3)else 175);b[m]=0;b[s]=0;b[t]=w
   if(k and t//8==7)or(not k and t//8==0):o.append((p+(t,),g+50))
   else:F(b,t,w,p+(t,),g,o)
   b[t]=0;b[s]=w;b[m]=v
 if not f and len(p)>1:o.append((p,h))
def G(t,s):
 b,B,W=t;C=[];S=[]
 for q in(B if s==0 else W):
  w=b[q];n=len(C);F(b,q,w,(q,),0,C)
  if len(C)>n:continue
  for d in I[w]:
   x=T[q][d]
   if x>=0 and b[x]==0:S.append(((q,x),50 if(w==1 and x//8==7)or(w==3 and x//8==0)else 0))
 return C if C else S
def M(t):
 s=0
 for q in t[1]:s+=V(t[0][q],q)
 for q in t[2]:s-=V(t[0][q],q)
 return s
def O(t,c):
 n=len(t[1])+len(t[2]);return c+c*(12-n)//25 if n<=12 and c else c
def P(t,c,p):
 b,B,W=t;w=b[p[0]];o=w;k=w<3;M=B if k else W;E=W if k else B;d=0;T=[]
 for a,z in zip(p,p[1:]):
  if abs(z-a)>9:
   m=(a+z)//2;v=b[m];T.append((m,v));b[m]=0;E.remove(m);d+=V(v,m) if k else-V(v,m)
 b[p[0]]=0
 if w==1 and p[-1]//8==7:w=2
 elif w==3 and p[-1]//8==0:w=4
 b[p[-1]]=w;M[M.index(p[0])]=p[-1];m=V(w,p[-1])-V(o,p[0]);d+=m if k else-m
 return o,T,d
def U(t,p,w,T,d):
 b,B,W=t;k=w<3;M=B if k else W;E=W if k else B;b[p[-1]]=0;b[p[0]]=w;M[M.index(p[-1])]=p[0]
 for q,v in T:b[q]=v;E.append(q)
def D(m,t):
 m.sort(key=lambda x:(x[0]!=t,-x[1],x[0]));return m
def E(t,c,a,y,s,p):
 n[0]+=1
 if n[0]>LIM:raise Exception
 z=O(t,c)if s==0 else-O(t,c)
 if z>=y:return y
 if z>a:a=z
 m=G(t,s)
 if not m:return-10000-p
 C=[x for x in m if len(x[0])>2 or abs(x[0][1]-x[0][0])>9]
 if not C or p>40:return a
 for q,_ in D(C,None):
  w,T,d=P(t,c,q);v=-E(t,c+d,-y,-a,1-s,p+1);U(t,q,w,T,d)
  if v>=y:return y
  if v>a:a=v
 return a
def Z(t,c,d,a,y,s,p):
 n[0]+=1
 if n[0]>LIM:raise Exception
 if d==0:return E(t,c,a,y,s,0)
 k=(bytes(t[0]),s);e=C.get(k);m=None
 if e and e[0]>=d:
  _,v,f,m=e
  if f==0:return v
  if f==1 and v<=a:return v
  if f==2 and v>=y:return v
 M=G(t,s)
 if not M:return-10000-d
 b=-BIG;B=None;g=a
 for q,_ in D(M,m):
  w,T,x=P(t,c,q);v=-Z(t,c+x,d-1,-y,-g,1-s,p+1);U(t,q,w,T,x)
  if v>b:b=v;B=q
  if v>g:g=v
  if g>=y:break
 if len(C)>300000:C.clear()
 C[k]=(d,b,1 if b<=a else 2 if b>=y else 0,B)
 return b
def B(t,c,s):
 M=G(t,s)
 if len(M)==1:return M[0][0]
 b=M[0][0]
 for d in range(1,41):
  n[0]=0;h=C.get((bytes(t[0]),s),(0,0,0,None))[3]
  try:
   v=-BIG;a=-BIG
   for q,_ in D(M,h):
    x,T,z=P(t,c,q);r=-Z(t,c+z,d-1,-BIG,-a,1-s,1);U(t,q,x,T,z)
    if r>v:v=r;b=q
    if r>a:a=r
  except Exception:break
 return b
if __name__=="__main__":
 while 1:
  u=R("/game",{})
  if u["status"]=="done":break
  while u["status"]=="your_move":
   o=u["position"];h=Y(o);e=0 if o.split()[1]=="b" else 1
   v=L(B(h,M(h),e))
   if v not in u["legal_moves"]:v=u["legal_moves"][0]
   u=R("/move",{"game":u["game"],"move":v})
  print(u['game'],u['outcome'],u['reason'],file=sys.stderr)
 print(u.get('wins'),u.get('draws'),u.get('losses'),file=sys.stderr)
