"""
PyPy
"""
e = 1 % mod
merge = lambda a, b: (a * b) % mod
put_vertex = lambda agg, v: agg
put_edge = lambda val, u, v: (val + 1) % mod #vからuへ 

dp = rerootingDP(G,e,merge,put_vertex,put_edge,root=0)

"""
Codon
"""
e = 1 % mod
merge = lambda a, b: (a*b) % mod
put_vertex = lambda agg, v: agg
put_edge = lambda val, u, v: (val+1) % mod  # vからuへ

dp = rerootingDP(G, e, merge, put_vertex, put_edge)

"""
Gは隣接リスト
mergeされた情報を頂点に載せたり辺に伸ばしたりする。辺に伸ばすときはvからuの方向
"""
