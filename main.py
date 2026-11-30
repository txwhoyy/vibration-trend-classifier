import os,json,math
from statistics import median as md
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
def solve(t,v):
 A=[(x,math.log(y)) for x,y in zip(t,v) if y>.1];m=len(A)
 if m<15 or A[-1][0]-A[0][0]<14:return 'insufficient_data',None
 B=[]
 for i in range(0,m,5):
  w=A[i:i+5];B.append((w[0][0],md([y for _,y in w])))
 for j in range(1,len(B)-1):
  a,b,c=B[j-1][1],B[j][1],B[j+1][1]
  if b<min(a,c)-.8 or b>max(a,c)+.8:B[j]=(B[j][0],(a+c)/2)
 n=len(B);b0=md([b[1] for b in B[:max(3,n//4)]])
 p=[0]
 for b in B:p.append(p[-1]+b[1])
 best=(0,0)
 for s in range(1,n):
  a=5*s;z=m-a
  if a<6 or z<7 or A[a-1][0]-A[0][0]<10 or A[-1][0]-A[a][0]<14:continue
  d=(p[n]-p[s])/(n-s)-p[s]/s
  if d>best[0]:best=(d,s)
 d,s=best
 pk=max(min(B[j][1],B[j+1][1]) for j in range(n-1)) if n>1 else B[0][1]
 if d<.14 and pk-b0<.3:
  for k in (5,4,3,2):
   u=A[m-k:]
   if md([y for _,y in u])>b0+.2 and u[-1][1]>b0+.14 and A[-1][0]-(A[m-k-1][0]+u[0][0])/2<7:return 'insufficient_data',None
  for s in range(1,n):
   a=5*s;z=m-a
   if a<6 or z<6 or A[a-1][0]-A[0][0]<10 or A[-1][0]-A[a][0]<7:continue
   if (p[n]-p[s])/(n-s)-p[s]/s>.2:return 'insufficient_data',None
  return 'no_change',None
 o=(A[5*s-1][0]+A[5*s][0])/2
 q=A[5*s:];e=md([y for _,y in q[:max(1,len(q)//3)]]);l=md([y for _,y in q[-max(1,len(q)//3):]])
 pk=max(b[1] for b in B[s:])
 if pk-b0>.25 and l-b0<.6*(pk-b0):return 'spike_recovery',round(o,4)
 if l-e>.35:
  for j in range(n):
   if B[j][1]>b0+.25 and (j+1>=n or B[j+1][1]>b0+.2):
    i=5*j;o=(A[i-1][0]+A[i][0])/2 if i else A[0][0];break
  return 'sustained_rise',round(o,4)
 return 'step_stable',round(o,4)
for f in sorted(os.listdir(I)):
 if f.endswith('.in'):
  k=json.load(open(os.path.join(I,f)));a,b=solve(k['timestamps'],k['values'])
  open(os.path.join(O,f[:-3]+'.out'),'w').write(json.dumps({'label':a,'onset_time':b})+'\n')
