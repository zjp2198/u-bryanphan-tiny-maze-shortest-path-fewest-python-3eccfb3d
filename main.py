import os
l=*open(f:='/input/'+os.listdir('/input')[0]),0
i=1;a=[]
while l[i]:
 r,c=map(int,l[i].split());i+=1;g='#'*(w:=c+1)+''.join(l[i:i+r])+'#'*w;i+=r;s,e=map(g.index,'SE');v=q={s};d=0
 while q and e not in q:q={x+t for x in q for t in(1,-1,w,-w)if g[x+t]>'#'}-v;v|=q;d+=1
 a+=str(d*(e in q)or-1),
open('/output/'+f[7:-2]+'out','w').write('\n'.join(a))