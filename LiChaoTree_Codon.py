# https://github.com/t-oka0428/kyopro/blob/main/LiChaoTree_Codon.py

from bisect import bisect_left
from typing import Optional, Tuple, List

class LiChaoTree:
  inf: int
  xs: List[int]
  n: int
  tree: List[Tuple[int, int]]

  def __init__(self, xs: List[int], INF: int = (1 << 62) - 1):
    self.inf = INF
    xs = sorted(list(set(xs)))
    self.xs = xs
    ls = len(xs)
    n = 1
    while n < ls:
      n <<= 1
    self.n = n
    self.xs += [xs[-1] if xs else 0] * (n - ls)
    self.tree = [(0, self.inf) for _ in range(2 * n)]
    
  def f(self, line: Tuple[int, int], x: int) -> int:
    a, b = line
    return a * x + b
    
  def _add_line_node(self, line: Tuple[int, int], k: int, seg: Tuple[int, int]):
    a, b = line
    l, r = seg
    xs = self.xs
    tree = self.tree
    newline = (a, b)
    while True:
      m = (l + r) >> 1
      xl, xm, xr = xs[l], xs[m], xs[r - 1]
      oldline = tree[k]
      if self.f(newline, xm) < self.f(oldline, xm):
        newline, oldline = oldline, newline
        tree[k] = oldline
      if r - l == 1:
        break
      if self.f(newline, xl) < self.f(oldline, xl):
        r = m
        k <<= 1
      elif self.f(newline, xr) < self.f(oldline, xr):
        l = m
        k <<= 1
        k += 1
      else:
        break
  
  def add_line(self, line: Tuple[int, int]):
    self._add_line_node(line, 1, (0, self.n))
  
  def add_segment(self, line: Tuple[int, int], segv: Tuple[int, int]):
    L, R = segv
    n = self.n
    xs = self.xs
    l = bisect_left(xs, L)
    r = bisect_left(xs, R)
    kl, kr = l + n, r + n
    length = 1
    while kl < kr:
      if kl & 1:
        self._add_line_node(line, kl, (l, l + length))
        kl += 1
        l += length
      if kr & 1:
        kr -= 1
        r -= length
        self._add_line_node(line, kr, (r, r + length))
      kl >>= 1
      kr >>= 1
      length <<= 1

  def query(self, x: int) -> Optional[int]:
    k = bisect_left(self.xs, x) + self.n
    tree = self.tree
    ans = self.inf
    while k > 0:
      line = tree[k]
      ans = min(ans, self.f(line, x))
      k >>= 1
    if ans == self.inf: 
      return None
    return ans 
