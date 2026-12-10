import os
from bisect import*
f=os.listdir('/input')[0]
s=open('/input/'+f).read().split()
p=1;o=[]
for _ in range(int(s[0])):
 n=int(s[p]);p+=1;a=[]
 for x in map(int,s[p:p+n]):
  j=bisect_left(a,x);a[j:j+1]=[x]
 p+=n;o+=[str(len(a))]
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))
