from glob import*
f=glob('/input/*')[0];a=open(f).read().split()[::-1];n=a.pop;o=''
for _ in[0]*int(n()):
 r,c=int(n()),int(n());p='#'*-~c;g=p+'#'.join(n()for _ in[0]*r)+p;i=g.index;v=s={i('S')};e=i('E');d=0
 while s and e not in s:d+=1;s={x+d for x in s for d in(-1,1,~c,-~c)if g[x+d]!='#'}-v;v|=s
 o+=f'{d*(e in s)or-1}\n'
open('/output/'+f[7:-3]+'.out','w').write(o)
