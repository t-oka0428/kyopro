#https://github.com/t-oka0428/kyopro/blob/main/rerootingDP.py

import collections

def rerootingDP(G,e,merge,put_vertex,put_edge,root = 0):
  N = len(G)
  G0 = [[] for _ in range(N)]
  L = [False for _ in range(N)]
  parent = [-1 for _ in range(N)]
  P = []
  q = collections.deque([root])
  L[root] = True
  while q:
    n = q.popleft()
    P.append(n)
    for i in G[n]:
      if not L[i]:
        L[i] = True
        q.append(i)
        parent[i] = n
        G0[n].append(i)
        
  sub_agg = [e for _ in range(N)]      
  to_p = [e for _ in range(N)]      
  for p in reversed(P):
    acc = e
    for c in G0[p]:
      acc = merge(acc,to_p[c])
    sub_agg[p] = acc
    u = parent[p]
    if u != -1:
      to_p[p] = put_edge(put_vertex(acc,p),u,p)
  
  SL = [[e for _ in range(len(G0[i])+1)] for i in range(N)]
  SR = [[e for _ in range(len(G0[i])+1)] for i in range(N)]
  for i in range(N):
    g = len(G0[i])
    for j in range(1,g+1):
      c = G0[i][j-1]
      SL[i][j] = merge(SL[i][j-1],to_p[c])
    for j in range(g-1,-1,-1):
      c = G0[i][j]
      SR[i][j] = merge(SR[i][j+1],to_p[c])
      
  dp_u = [e for _ in range(N)]
  dp = [e for _ in range(N)]
  for p in P:
    dp[p] = put_vertex(merge(sub_agg[p],dp_u[p]),p)
    g = len(G0[p])
    for i in range(g):
      c = G0[p][i]
      acc = merge(merge(SL[p][i],SR[p][i+1]),dp_u[p])
      dp_u[c] = put_edge(put_vertex(acc,p),c,p)
  
  return dp    
    
