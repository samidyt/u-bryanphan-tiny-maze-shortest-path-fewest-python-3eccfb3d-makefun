import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n,=os.listdir(I)
t=open(I+'/'+n).read().split()
t.pop(0);o=''
while t:
 r=int(t.pop(0));w=int(t.pop(0))+2
 s='#'*w+''.join('#'+t.pop(0)+'#'for _ in range(r))+'#'*w
 a,b=map(s.find,'SE');f=v={a};d=0
 while f and b not in f:
  f={y for x in f for y in(x-1,x+1,x-w,x+w)if s[y]>'#'and y not in v};v|=f;d+=1
 o+=str(d if b in f else -1)+'\n'
open(O+'/'+n,'w').write(o)