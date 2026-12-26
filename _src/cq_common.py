from c6_common import *
def CQ(n,stem,board,qa):
    h=f'<div class="box note"><p><b>প্রশ্ন {n}।</b> {stem} <i>[{board}]</i></p></div><ol type="ক" style="list-style:none;padding-left:0">'
    for lab,(q,a) in zip('কখগঘ',qa):
        h+=f'<li style="margin:.5em 0"><b>{lab}. {q}</b><br>{a}</li>'
    return h+'</ol>'
def CQL(t,items): return {'t':t,'pages':[],'terms':[],'solve':'','html':''.join(items)}
