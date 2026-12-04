# Shared helpers for building data/<book>/chNN.js (source kept in repo so it survives env resets)
import json
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
def bn(x): return str(x).translate(BN)
def tb(h, rows): return '<div class="tw"><table><tr>' + ''.join(f'<th>{c}</th>' for c in h) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'
def ul(xs): return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def ol(xs): return '<ol>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'
def box(kind, title, body): return f'<div class="box {kind}"><div class="bt">{title}</div>{body}</div>'
def lesson(t, html): return {'t': t, 'pages': [], 'terms': '', 'solve': '', 'html': html}
def write(book, num, title, en, lessons, qsets):
    d = {'book': book, 'num': num, 'title': title, 'en': en, 'lessons': lessons, 'qsets': qsets}
    p = f'data/{book}/ch{num:02d}.js'
    open(p, 'w').write('DK.add(' + json.dumps(d, ensure_ascii=False) + ');\n'); print(p, len(lessons), 'lessons')
