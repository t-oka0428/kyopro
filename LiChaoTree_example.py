#xsはqueryで与えられる座標のリスト(先読みが必要)
lct = LiChaoTree(xs,INF = 2**63-1) #PyPy
lct = LiChaoTree(xs,INF = 2**62-1) #Codon
#傾きa,切片bの直線を追加 O(logN)
lct.add_line((a,b))  
#傾きa,切片b,[l,r)の線分を追加 O((logN)^2)
lct.add_segment((a,b),(l,r))
#座標xでの最小値を求める。その座標に直線や線分がなければNoneを返す O(logN)
ans = lct.query(x)
