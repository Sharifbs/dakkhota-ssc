import sys; sys.path.insert(0,'_src')
from lib import *
R=['i ও ii','i ও iii','ii ও iii','i, ii ও iii']
def M(q,o,a): return {'q':q,'o':o,'a':a,'stem':None}
def MS(q,i1,i2,i3,a): return {'q':f'{q}<br>i. {i1}<br>ii. {i2}<br>iii. {i3}<br>নিচের কোনটি সঠিক?','o':R,'a':a,'stem':None}
def SA(items): return ''.join(f'<div class="cq"><p><b>{bn(i+1)}.</b> {q}</p><details><summary><b>উত্তর দেখো</b></summary><p>{a}</p></details></div>' for i,(q,a) in enumerate(items))
def VT(terms,eng=False):
  if not terms: return ''
  h=('Word','Meaning (বাংলা)','') if eng else ('শব্দ','English','অর্থ')
  return '<table class="vocab"><tr><th>'+h[0]+'</th><th>'+h[1]+'</th>'+('<th>'+h[2]+'</th>' if h[2] else '')+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in t)+'</tr>' for t in terms)+'</table>'
def C(book,n,t,en,a,b,html,terms,mcq,sa,lt='মূল আলোচনা',eng=False,top=False):
  pages=[f'p{p+5:03d}' for p in range(a,b+1)]
  L=[{'t':lt,'pages':pages,'terms':VT(terms,eng),'solve':'','html':html}]
  if top: L[0]['top']=True
  q=[{'id':'mcq','t':'বহুনির্বাচনি প্রশ্ন' if not eng else 'MCQ Practice','quiz':mcq},{'id':'short','t':'সংক্ষিপ্ত প্রশ্নোত্তর' if not eng else 'Short Questions','html':SA(sa)}]
  write(book,n,t,en,L,q)
