from glob import*
from bisect import*
p=glob('/input/*')[0]
d=map(int,open(p).read().split())
o=''
for _ in[0]*next(d):
 a=[]
 for x in[next(d)for _ in[0]*next(d)]:
  j=bisect_left(a,x);a[j:j+1]=[x]
 o+='%d\n'%len(a)
open('/output/'+p[7:-3]+'.out','w').write(o)
