# https://github.com/t-oka0428/kyopro/blob/main/LiChaoTree.py

from bisect import bisect_left

class LiChaoTree:
  def __init__(self,xs,INF = 2**63-1):
    self.inf = INF
    xs = sorted(set(xs))
    self.xs = xs
    ls = len(xs)
    n = 1
    while n < ls:
      n <<= 1
    self.n = n
    self.xs += [xs[-1] if xs else 0]*(n-ls)
    self.tree = [(0,self.inf) for _ in range(2*n)]
    
  def f(self,line,x):
    a,b = line
    return a*x+b
    
  def _add_line_node(self,line,k,seg):
    f = self.f
    a,b = line
    l,r = seg
    xs = self.xs
    tree = self.tree
    newline = (a,b)
    while True:
      m = (l+r)>>1
      xl,xm,xr = xs[l],xs[m],xs[r-1]
      oldline = tree[k]
      if f(newline,xm) < f(oldline,xm):
        newline,oldline = oldline,newline
        tree[k] = oldline
      if r-l == 1:
        break
      if f(newline,xl) < f(oldline,xl):
        r = m
        k <<= 1
      elif f(newline,xr) < f(oldline,xr):
        l = m
        k <<= 1
        k += 1
      else:
        break
  
  def add_line(self,line):
    self._add_line_node(line,1,(0,self.n))
  
  def add_segment(self,line,segv):
    _add_line_node = self._add_line_node
    L,R = segv
    n = self.n
    xs = self.xs
    l = bisect_left(xs,L)
    r = bisect_left(xs,R)
    seg = (l,r)
    kl,kr = l+n,r+n
    length = 1
    while kl < kr:
      if kl&1:
        _add_line_node(line,kl,(l,l+length))
        kl += 1
        l += length
      if kr&1:
        kr -= 1
        r -= length
        _add_line_node(line,kr,(r,r+length))
      kl >>= 1
      kr >>= 1
      length <<= 1

  
  def query(self,x):
    f = self.f
    k = bisect_left(self.xs,x) + self.n
    tree = self.tree
    ans = self.inf
    while k > 0:
      line = tree[k]
      ans = min(ans,f(line,x))
      k >>= 1
    if ans == self.inf: 
      return None
    return ans 
