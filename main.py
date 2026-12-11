import os
from bisect import*
f='/input/'+os.listdir('/input')[0];a=open(f).read().split();w='/output/'+f[7:-3]+'.out'
a=map(int,a);o=[]
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  k=bisect_left(d,x:=next(a));d[k:k+1]=x,
 o+=[len(d)]
open(w,'w').write('\n'.join(map(str,o)))
