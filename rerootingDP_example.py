"""
PyPy
"""
e = 1 % mod
merge = lambda a, b: (a * b) % mod 
put_vertex = lambda agg, v: agg #頂点vに載せる
put_edge = lambda val, u, v: (val + 1) % mod #vからuへの辺に載せる

dp = rerootingDP(G,e,merge,put_vertex,put_edge,root=0)

"""
Codon
"""
e = 1 % mod
merge = lambda a, b: (a*b) % mod
put_vertex = lambda agg, v: agg
put_edge = lambda val, u, v: (val+1) % mod 

dp = rerootingDP(G, e, merge, put_vertex, put_edge)

"""
例はEDPC_Vのもの
Gは隣接リスト
Codonのeの型はなんでもいい
mergeされた情報を頂点に載せたり辺に伸ばしたりする。辺に伸ばすときはvからuの方向

必要に応じてreturn文を書き換えることで他の配列も取得できる
to_p[u]...uから上の辺に載っている値
sub_agg[u]...uの子のto_pを集約したもの
dp_u[u]...uの親からuへの辺に載っている値
(上記3つとも頂点ではなく辺に載る値)
G0...根付き木の隣接リスト
parent[u]...根付き木におけるuの親
dp[u]...uに載っている値
"""
