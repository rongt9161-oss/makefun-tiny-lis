import os,bisect
i=os.getenv('MAKEFUN_INPUT_DIR','/input');f=os.listdir(i)[0]
a=map(int,open(i+'/'+f).read().split())
o=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in range(next(a)):
 t=[]
 for x in[next(a)for _ in range(next(a))]:t[(j:=bisect.bisect_left(t,x)):j+1]=[x]
 print(len(t),file=o)