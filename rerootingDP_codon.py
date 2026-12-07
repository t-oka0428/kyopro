#https://github.com/t-oka0428/kyopro/blob/main/rerootingDP_codon.py

from collections import deque
from typing import Callable

def rerootingDP(
    G: list[list[int]],
    e: int,
    merge: Callable[[int, int], int],
    put_vertex: Callable[[int, int], int],
    put_edge: Callable[[int, int, int], int],
    root: int = 0,
) -> list[int]:
  N: int = len(G)
  G0: list[list[int]] = [[] for _ in range(N)]
  L: list[bool] = [False for _ in range(N)]
  parent: list[int] = [-1 for _ in range(N)]
  P: list[int] = []
  q: deque[int] = deque([root])
  L[root] = True
  while q:
    n: int = q.popleft()
    P.append(n)
    for i in G[n]:
      if not L[i]:
        L[i] = True
        q.append(i)
        parent[i] = n
        G0[n].append(i)

  sub_agg: list[int] = [e for _ in range(N)]
  to_p: list[int] = [e for _ in range(N)]
  for p in reversed(P):
    acc: int = e
    for c in G0[p]:
      acc = merge(acc, to_p[c])
    sub_agg[p] = acc
    u: int = parent[p]
    if u != -1:
      to_p[p] = put_edge(put_vertex(acc, p), u, p)

  SL: list[list[int]] = [[e for _ in range(len(G0[i]) + 1)] for i in range(N)]
  SR: list[list[int]] = [[e for _ in range(len(G0[i]) + 1)] for i in range(N)]
  for i in range(N):
    g: int = len(G0[i])
    for j in range(1, g + 1):
      c: int = G0[i][j - 1]
      SL[i][j] = merge(SL[i][j - 1], to_p[c])
    for j in range(g - 1, -1, -1):
      c: int = G0[i][j]
      SR[i][j] = merge(SR[i][j + 1], to_p[c])

  dp_u: list[int] = [e for _ in range(N)]
  dp: list[int] = [e for _ in range(N)]
  for p in P:
    dp[p] = put_vertex(merge(sub_agg[p], dp_u[p]), p)
    g: int = len(G0[p])
    for i in range(g):
      c: int = G0[p][i]
      acc: int = merge(merge(SL[p][i], SR[p][i + 1]), dp_u[p])
      dp_u[c] = put_edge(put_vertex(acc, p), c, p)

  return dp
