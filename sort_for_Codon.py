# https://github.com/t-oka0428/kyopro/blob/main/sort_for_Codon.py
class K[T, F]:
  obj: T
  cmp: F

  def __init__(self, obj: T, cmp: F):
    self.obj = obj
    self.cmp = cmp

  def __lt__(self, other: K[T, F]) -> bool:
    return self.cmp(self.obj, other.obj) < 0

  def __gt__(self, other: K[T, F]) -> bool:
    return self.cmp(self.obj, other.obj) > 0

  def __eq__(self, other: K[T, F]) -> bool:
    return self.cmp(self.obj, other.obj) == 0

  def __le__(self, other: K[T, F]) -> bool:
    return self.cmp(self.obj, other.obj) <= 0

  def __ge__(self, other: K[T, F]) -> bool:
    return self.cmp(self.obj, other.obj) >= 0

  def __ne__(self, other: K[T, F]) -> bool:
    return self.cmp(self.obj, other.obj) != 0


def f(a, b):
  """
  a < b なら -1
  a = b なら 0
  a > b なら 1
  をreturn
  """
  


#L.sort(key=lambda x: K(x, f))
