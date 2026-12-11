import os,sys
from bisect import*
try:f='/input/'+os.listdir('/input')[0];a=open(f).read().split();w='/output/'+f[7:-3]+'.out'
except:a=sys.stdin.read().split();w=0
m=map(int,a);o=[]
for _ in[0]*next(m):
 d=[]
 for _ in[0]*next(m):
  k=bisect_left(d,x:=next(m));d[k:k+1]=x,
 o.append(len(d))
s='\n'.join(map(str,o))
open(w,'w').write(s)if w else print(s)
