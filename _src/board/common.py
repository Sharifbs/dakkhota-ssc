import sys; sys.path.insert(0,'..')
from c6_common import M, tb
C3=['i ও ii','i ও iii','ii ও iii','i, ii ও iii']
K={'ক':0,'খ':1,'গ':2,'ঘ':3}
def keyed(qs,key):
    ks=key.split()
    assert len(ks)==len(qs),(len(ks),len(qs))
    return [M(q[0],q[1] if q[1]!='C3' else C3,K[k]) for q,k in zip(qs,ks)]
def cqhtml(cqs,sols=None):
    h=''
    for i,(stem,qs) in enumerate(cqs,1):
        h+=f'<div class="box note"><p><b>প্রশ্ন {i}।</b> {stem}</p></div><ol type="ক" style="list-style:none;padding-left:0">'
        for j,(l,q) in enumerate(zip('কখগঘ',qs)):
            a=sols[i-1][j] if sols and i-1<len(sols) else ''
            h+=f'<li style="margin:.5em 0"><b>{l}. {q}</b>'+(f'<details><summary>সমাধান দেখো</summary>{a}</details>' if a else '')+'</li>'
        h+='</ol>'
    return h
