from bisect import*
import os
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
n=os.listdir(I)[0]
a=[*map(int,open(I+'/'+n).read().split())]
i=1;o=''
while i<len(a):
 d=[]
 for x in a[i+1:i+1+a[i]]:d[(j:=bisect_left(d,x)):j+1]=x,
 i+=1+a[i];o+=f'{len(d)}\n'
open(O+'/%sout'%n[:-2],'w').write(o)
