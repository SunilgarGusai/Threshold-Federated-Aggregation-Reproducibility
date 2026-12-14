from pathlib import Path
from fractions import Fraction as F
from itertools import product
import numpy as np,json
from scipy.optimize import linprog
r=Path(__file__).resolve().parent;D=json.loads((r/"data/plan_catalogue.json").read_text());R=json.loads((r/"data/constraint_parameters.json").read_text());P=D["plans"];n=10;m=len(P)
tri=[(i,j) for i in range(n) for j in range(i,n)]
for e in P:
 for a in e["laws"]:
  for k in ("p","mu","C"):a[k]=list(map(F,a[k]))
  a["rel"]=F(a["rel"])
floor=F(R["floor"]);rho=F(R["release_floor"]);bc=F(R["biascap"])
def psd(A):
 A=[list(row) for row in A];n=len(A)
 for k in range(n):
  p=A[k][k]
  if p<0:return False
  if not p:
   if any(A[i][k] for i in range(k+1,n)):return False
   continue
  for i in range(k+1,n):
   for j in range(i,n):
    A[j][i]=A[i][j]=A[i][j]-A[i][k]*A[j][k]/p
 return True
def mat(c):
 A=[[F(0)]*n for _ in range(n)]
 for x,(i,j) in zip(c,tri):A[i][j]=A[j][i]=x
 return A
def mix(w,s,k,i=None):
 return sum(x*(P[u]["laws"][s][k] if i is None else P[u]["laws"][s][k][i]) for u,x in enumerate(w) if x)
def check(w):
 assert sum(w)==1 and min(w)>=0
 for s in range(4):assert mix(w,s,"rel")>=rho and min(mix(w,s,"p",i) for i in range(n))>=floor and sum(abs(mix(w,s,"mu",i)-F(1,n)) for i in range(n))<=bc
def cert(w):
 check(w);rows=[]
 for s in range(4):
  Q=mat([mix(w,s,"C",i) for i in range(len(tri))]);a=np.array(Q,float);G=np.array([(1,)+g for g in product((-1,1),repeat=n-1)])
  g=list(map(int,G[np.argmax(np.einsum("bi,ij,bj->b",G,a,G))]))
  y=[g[i]*sum(Q[i][j]*g[j] for j in range(n)) for i in range(n)]
  M=[[int(i==j)*y[i]-Q[i][j] for j in range(n)] for i in range(n)]
  exact=psd(M);shift=F(0)
  if not exact:
   hi=F(1);lo=F(0)
   for _ in range(36):
    mid=(hi+lo)/2
    if psd([[M[i][j]+int(i==j)*mid for j in range(n)] for i in range(n)]):hi=mid
    else:lo=mid
   shift=hi
  assert psd([[M[i][j]+int(i==j)*shift for j in range(n)] for i in range(n)])
  # diagonal nonnegative since Q PSD
  assert min(y)+shift>=0
  upper=sum(y)+n*shift;entry=sum(abs(Q[i][j]) for i in range(n) for j in range(n));upper=min(upper,entry)
  rows.append(dict(s=s,sign=g,diag=[str(x+shift) for x in y],shift=str(shift),scalar_witness=str(sum(y)),upper=str(upper),entry_upper=str(entry),unshifted_psd=exact))
 return rows,max(F(a["upper"]) for a in rows)
old=json.loads((r/"data/scalar_reference.json").read_text());lower=F(old["lower"]);weights={a:F(b) for a,b in old["support"]}
W=[[F(int(e["name"]=="proxy_mse")) for e in P],[weights.get(e["name"],F(0)) for e in P]]
out=[]
for w in W:
 rows,U=cert(w);assert U>=lower
 out.append(dict(support=[(P[i]["name"],str(x)) for i,x in enumerate(w) if x],upper=str(U),lower=str(lower),gap=float(U-lower),upper_float=float(U),scenarios=rows))
 print("PSD",[(a["s"],a["unshifted_psd"],float(F(a["upper"]))) for a in rows],"gap",float(U-lower),flush=True)
(r/"data/diagonal_certificates.json").write_text(json.dumps(out,indent=2))
