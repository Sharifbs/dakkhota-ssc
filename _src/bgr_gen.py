from bgr_common import *
S=[1,3,5,9,12,15,18,23,26,29,32,37,41,44,46,48,51,53,55,57,59,62,64,66,68,70,72,74,76,79,83,86,88,90,95,98,101,103,106,109,114,118,121,126,133,142,152,170,174,211]
def pg(n): return list(range(S[n-1]+5,S[n]+5))
def C(n,t,en,html,terms,mcq,sa,ex=None):
  Ls=[L(t,pg(n),html,terms)]
  if ex: Ls.append(L('অনুশীলনী ও অতিরিক্ত উদাহরণ',pg(n)[-2:],ex))
  W(n,t,en,Ls,mcq,sa,[])
