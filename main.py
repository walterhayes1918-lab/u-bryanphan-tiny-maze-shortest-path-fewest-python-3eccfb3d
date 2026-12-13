import os,sys
def f(s):
 a=s.split();i=1;o=[]
 for _ in range(int(a[0])):
  r,c=int(a[i]),int(a[i+1]);i+=2;g='#'.join(a[i:i+r]);i+=r;w=c+1
  q=[g.find('S')];d={q[0]:0}
  for x in q:
   for y in (x-w,x+w,x-1,x+1):
    if 0<=y<len(g) and g[y]!='#' and y not in d:d[y]=d[x]+1;q.append(y)
  o.append(str(d.get(g.find('E'),-1)))
 return '\n'.join(o)
if os.path.isdir('/input'):
 for n in os.listdir('/input'):open('/output/'+n[:-2]+'out','w').write(f(open('/input/'+n).read())+'\n')
else:print(f(sys.stdin.read()))
