import sys; sys.path.insert(0,'..')
from c6_common import M, tb
C3=['i ও ii','i ও iii','ii ও iii','i, ii ও iii']
K={'ক':0,'খ':1,'গ':2,'ঘ':3}
def keyed(qs,key):
    ks=key.split()
    assert len(ks)==len(qs),(len(ks),len(qs))
    return [M(q[0],q[1] if q[1]!='C3' else C3,K[k]) for q,k in zip(qs,ks)]
def cqhtml(cqs):
    h=''
    for i,(stem,qs) in enumerate(cqs,1):
        h+=f'<div class="box note"><p><b>{i}।</b> {stem}</p><p>'+'<br>'.join(f'{l}. {q}' for l,q in zip('কখগঘ',qs))+'</p></div>'
    return h
