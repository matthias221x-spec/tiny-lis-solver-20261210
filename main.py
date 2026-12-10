import os,bisect
g=os.getenv
p=g('MAKEFUN_INPUT_DIR','/input')
q=g('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(p)[0]
a=map(int,open(p+'/'+i).read().split())
o=''
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  x=next(a);j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 o+=f'{len(d)}\n'
open(q+'/'+i[:-3]+'.out','w').write(o)
