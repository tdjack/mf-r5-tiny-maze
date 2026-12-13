# BFS on a wall-padded flat grid: padding removes all edge checks.
import glob
p=glob.glob('/input/*.in')[0]
t=iter(open(p).read().split())
out=''
for _ in range(int(next(t))):
 r,c=int(next(t)),int(next(t));w=c+2
 g='#'*w+''.join('#'+next(t)+'#' for _ in range(r))+'#'*w
 d={g.index('S'):0};q=list(d)
 for i in q:
  for j in(i-1,i+1,i-w,i+w):
   if g[j]!='#'and j not in d:d[j]=d[i]+1;q.append(j)
 out+=str(d.get(g.index('E'),-1))+'\n'
open('/output/'+p.split('/')[-1][:-3]+'.out','w').write(out)
