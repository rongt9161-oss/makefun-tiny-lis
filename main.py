import bisect,os;i=os.environ.get('MAKEFUN_INPUT_DIR','/input');f,=os.listdir(i);a=map(int,open(i+'/'+f).read().split());e=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for i in range(next(a)):
 n=[]
 for i in[next(a)for i in range(next(a))]:o=bisect.bisect_left(n,i);n[o:o+1]=[i]
 print(len(n),file=e)