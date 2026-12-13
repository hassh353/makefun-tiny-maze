import os,glob
for f in glob.glob('/input/*.in'):
 t=open(f).read().split();i=1;o=[]
 for _ in range(int(t[0])):
  R,C=int(t[i]),int(t[i+1]);W=C+2
  g='#'*W+''.join('#'+r+'#'for r in t[i+2:i+2+R])+'#'*W;i+=R+2
  s=g.index('S');d={s:0};q=[s]
  for x in q:
   for a in x+1,x-1,x+W,x-W:
    if g[a]!='#'and a not in d:d[a]=d[x]+1;q+=a,
  o+=[str(d.get(g.index('E'),-1))]
 os.makedirs('/output',exist_ok=1)
 open('/output/'+os.path.basename(f)[:-3]+'.out','w').write('\n'.join(o))
