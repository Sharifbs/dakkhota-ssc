import sys,glob,importlib
sys.path.insert(0,'_src/board');sys.path.insert(0,'_src')
from c6_common import *
from common import cqhtml
BN=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')
def bn(x): return str(x).translate(BN)
files=sorted(glob.glob('_src/board/b[0-9][0-9].py'))
mods=[importlib.import_module(f.split('/')[-1][:-3]) for f in files]
def _sol(m):
    try: return importlib.import_module('s'+m.__name__[1:]).S
    except ModuleNotFoundError: return None
def L_(t,html): return {'t':t,'pages':[],'terms':[],'solve':'','html':html}
intro='<p>এই অধ্যায়ে ২০২১, ২০২২, ২০২৩, ২০২৫ ও ২০২৬ সালের বিভিন্ন বোর্ডের <b>সব বহুনির্বাচনি প্রশ্ন (উত্তরসহ)</b> এবং <b>সব সৃজনশীল প্রশ্ন</b> দেওয়া আছে।</p>'+ul([
 'প্রতিটি বোর্ডের বহুনির্বাচনি প্রশ্ন নিচে আলাদা কুইজ হিসেবে আছে; উত্তর বাছাই করলেই সঠিক উত্তর দেখাবে।',
 'যেসব প্রশ্নে মুদ্রিত উত্তরমালায় ভুল ছিল বা কোনো অপশন সঠিক ছিল না, সেগুলো হিসাব করে সংশোধন করা হয়েছে।',
 'সৃজনশীল প্রশ্ন সমাধানের জন্য সংশ্লিষ্ট অধ্যায়ের সূত্র ও “বোর্ড সৃজনশীল প্রশ্ন ও সমাধান” অংশ দেখো; প্রায় একই ধরনের প্রশ্নের সম্পূর্ণ সমাধান সেখানে আছে।',
 'প্রশ্নের ধরন: অর্থায়নের ধারণা ও নীতি (অধ্যায় ১), আর্থিক বাজার (২), অর্থের সময়মূল্য (৩), বন্ড ও শেয়ার মূল্যায়ন (৬–৭), মূলধন বাজেটিং (৮), ঝুঁকি ও CAPM (৯)।'])
L=[L_('বোর্ড প্রশ্ন অনুশীলন: কীভাবে করবে',intro)]
for m in mods:
    L.append(L_(m.NAME+' — সৃজনশীল প্রশ্ন'+(' ও সমাধান' if _sol(m) else ''),f'<p>যেকোনো সাতটি প্রশ্নের উত্তর দিতে হবে (২০২২ সালে চারটি)। প্রতিটি প্রশ্নে ক-১, খ-২, গ-৩, ঘ-৪ নম্বর।</p>'+cqhtml(m.CQ,_sol(m))))
# interest factor tables computed
def f4(x): return bn(f'{x:.4f}')
rates=[1,2,3,4,5,6,7,8,9,10,11,12,14,15,16]
ns=list(range(1,13))
def table(fn,title):
    rows=[[bn(n)]+[f4(fn(r/100,n)) for r in rates] for n in ns]
    return f'<h3>{title}</h3>'+tb(['n']+[bn(r)+'%' for r in rates],rows)
T=('<p>নিচের সারণিগুলো সূত্র থেকে হিসাব করে তৈরি; পরীক্ষায় দেওয়া সারণির সাথে মিলিয়ে নিতে পারো (দশমিকের পর ৪ ঘর)।</p>'
 +table(lambda i,n:(1+i)**n,'১. এককালীন টাকার ভবিষ্যৎ মূল্য ঘটক FVIF = (1+i)ⁿ')
 +table(lambda i,n:(1+i)**-n,'২. এককালীন টাকার বর্তমান মূল্য ঘটক PVIF = 1/(1+i)ⁿ')
 +table(lambda i,n:((1+i)**n-1)/i,'৩. সাধারণ বার্ষিক বৃত্তির ভবিষ্যৎ মূল্য ঘটক FVIFA = [(1+i)ⁿ−1]/i')
 +table(lambda i,n:(1-(1+i)**-n)/i,'৪. সাধারণ বার্ষিক বৃত্তির বর্তমান মূল্য ঘটক PVIFA = [1−(1+i)⁻ⁿ]/i'))
L.append(L_('সুদ ঘটক সারণি (FVIF, PVIF, FVIFA, PVIFA)',T))
q=[{'id':f'b{k:02d}','t':m.NAME+' — বহুনির্বাচনি','quiz':m.MCQ} for k,m in enumerate(mods,1)]
q[0]['id']='mcq'
write('hfb1',10,'সকল বোর্ড পরীক্ষার প্রশ্ন ও উত্তর','All Board Questions',L,q)
