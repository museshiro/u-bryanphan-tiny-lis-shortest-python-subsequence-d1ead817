from bisect import*
import os
i=os.listdir('/input')[0]
d=[*map(int,open('/input/'+i).read().split())]
p=1
o=''
for _ in range(d[0]):
 n=d[p];p+=1;e=[]
 for x in d[p:p+n]:
  j=bisect_left(e,x);e[j:j+1]=[x]
 p+=n;o+=f'{len(e)}\n'
open(f'/output/{i[:-2]}out','w').write(o)
