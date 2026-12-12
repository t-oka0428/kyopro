# https://github.com/t-oka0428/kyopro/blob/main/cmb.py

mod = #
cmb_max = #
cmb_E = [1,1]
cmb_inv = [0,1]
cmb_RE = [1,1]
for i in range(2,cmb_max+1):
  cmb_E.append(cmb_E[-1]*i%mod)
  cmb_inv.append((-(mod//i)*cmb_inv[mod%i])%mod)
  cmb_RE.append(cmb_RE[-1]*cmb_inv[-1]%mod)
def cmb(n,r):
  return cmb_E[n]*cmb_RE[r]*cmb_RE[n-r]%mod
