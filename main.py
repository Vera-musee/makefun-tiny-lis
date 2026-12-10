import os
from bisect import*
f=os.listdir('/input')[0]
s=list(map(int,open('/input/'+f).read().split()))
p=1;o=''
for _ in[0]*s[0]:
 n=s[p];p+=1;a=[]
 for x in s[p:p+n]:
  j=bisect_left(a,x);a[j:j+1]=x,
 p+=n;o+=str(len(a))+'\n'
open('/output/'+f[:-3]+'.out','w').write(o)
