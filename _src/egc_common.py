import sys; sys.path.insert(0, '_src')
from lib import *
def L(t,pages,html,terms=None):
  d=lesson(t,html); d['pages']=[f'p{p:03d}' for p in pages]
  if terms: d['terms']='<table class="vocab"><tr><th>Word</th><th>বাংলা অর্থ</th><th>Example / Note</th></tr>'+''.join(f'<tr><td class="eng">{a}</td><td>{b}</td><td class="eng">{c}</td></tr>' for a,b,c in terms)+'</table>'
  return d
def M(q,o,a,st=None): return {'q':q,'o':o,'a':a,'stem':st}
def SA(items): return ''.join(f'<div class="cq"><p><b>{i+1}.</b> {q}</p><details><summary><b>Answer / উত্তর</b></summary><p>{a}</p></details></div>' for i,(q,a) in enumerate(items))
def W(n,t,en,Ls,mcq,sa,gq=None,gsa=None,gx=None):
  qs=[{'id':'mcq','t':'MCQ (Practice)','quiz':mcq},{'id':'short','t':'Textbook Questions & Answers','html':SA(sa)}]
  if gq: qs.append({'id':'mcqb','t':f'MCQ: Board Questions ({len(gq)})','quiz':gq})
  if gsa: qs.append({'id':'shortb','t':'Board: Short Questions','html':SA(gsa)})
  if gx: qs.append({'id':'cqb','t':'Board: Writing & Other Parts','html':gx})
  write('egc',n,t,en,Ls,qs)
