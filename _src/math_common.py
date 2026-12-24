import sys; sys.path.insert(0, '_src')
from lib import *
R=['i ও ii','i ও iii','ii ও iii','i, ii ও iii']
def L(t,pages,html,terms=None):
  d=lesson(t,html); d['pages']=[f'p{p:03d}' for p in pages]
  if terms: d['terms']='<table class="vocab"><tr><th>বাংলা পরিভাষা</th><th>English</th><th>সহজ অর্থ</th></tr>'+''.join(f'<tr><td>{a}</td><td class="eng">{b}</td><td>{c}</td></tr>' for a,b,c in terms)+'</table>'
  return d
def M(q,o,a,st=None): return {'q':q,'o':o,'a':a,'stem':st}
def MS(q,i1,i2,i3,a,o=R): return {'q':f'{q}<br>i. {i1}<br>ii. {i2}<br>iii. {i3}<br>নিচের কোনটি সঠিক?','o':o,'a':a,'stem':None}
def SA(items): return ''.join(f'<div class="cq"><p><b>{bn(i+1)}.</b> {q}</p><details><summary><b>উত্তর দেখো</b></summary><p>{a}</p></details></div>' for i,(q,a) in enumerate(items))
def CQ(items): return ''.join(f'<div class="cq"><p><b>{bn(i+1)}.</b> {s}</p>'+''.join(f'<p>{k}. {q}</p>' for k,q in zip('কখগঘ',qs))+'<details><summary><b>সমাধান দেখো</b></summary>'+''.join(f'<p><b>({k})</b> {a}</p>' for k,a in zip('কখগঘ',ans))+'</details></div>' for i,(s,qs,ans) in enumerate(items))
def W(n,t,en,Ls,mcq,sa,cq,gq=None,gsa=None,gcq=None):
  qs=[{'id':'mcq','t':'বহুনির্বাচনি (নমুনা প্রশ্ন)','quiz':mcq},{'id':'short','t':'সংক্ষিপ্ত উত্তর প্রশ্ন','html':SA(sa)},{'id':'cq','t':'সৃজনশীল প্রশ্ন','html':CQ(cq)}]
  if gq: qs.append({'id':'mcqb','t':f'বহুনির্বাচনি: বোর্ড ও স্কুলের প্রশ্ন ({bn(len(gq))}টি)','quiz':gq})
  if gsa: qs.append({'id':'shortb','t':'জ্ঞানমূলক ও অনুধাবনমূলক প্রশ্ন','html':SA(gsa)})
  if gcq: qs.append({'id':'cqb','t':f'বিগত বছরের বোর্ডের সৃজনশীল প্রশ্ন ও সমাধান ({bn(len(gcq))}টি)','html':CQ(gcq)})
  write('math',n,t,en,Ls,qs)
