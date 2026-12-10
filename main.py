from bisect import*
from glob import*
f=glob('/input/*.in')[0]
a=map(int,open(f).read().split())
o=[]
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  x=next(a);j=bisect_left(d,x);d[j:j+1]=x,
 o+=[str(len(d))]
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(o))
