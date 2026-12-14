import random, math
HANDLE='@cisosodonto'
def lerp(a,b,t): return a+(b-a)*t
def sm(t): return t*t*(3-2*t)
STN=[(0,96),(160,92),(215,40),(330,36),(520,64),(780,84),(900,66)]
def width(y):
    for (y0,w0),(y1,w1) in zip(STN,STN[1:]):
        if y0<=y<=y1: return lerp(w0,w1,sm((y-y0)/(y1-y0)))
    return STN[-1][1]
def handle_path():
    L=[];R=[]
    ys=[i*10 for i in range(0,91)]
    for y in ys:
        w=width(y)/2; L.append((-w,y)); R.append((w,y))
    pts=L+R[::-1]
    return 'M'+' L'.join('%.1f,%.1f'%p for p in pts)+'Z'
HP=handle_path()
def brush(i,handle,grip=None,bristle='#ff4d8d',tip=None,trans=False,seed=1):
    rnd=random.Random(seed)
    tip=tip or bristle
    ho=.5 if trans else 1
    g=f'''<defs>
<linearGradient id="h{i}" x1="0" x2="1"><stop offset="0" stop-color="{handle[1]}"/><stop offset=".35" stop-color="{handle[0]}"/><stop offset="1" stop-color="{handle[1]}"/></linearGradient>
<linearGradient id="g{i}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{(grip or handle)[0]}"/><stop offset="1" stop-color="{(grip or handle)[1]}"/></linearGradient>
<linearGradient id="b{i}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{tip}"/><stop offset="1" stop-color="{bristle}"/></linearGradient>
<clipPath id="c{i}"><path d="{HP}"/></clipPath></defs>'''
    # handle
    g+=f'<path d="{HP}" fill="url(#h{i})" fill-opacity="{ho}" stroke="{"rgba(255,255,255,.7)" if trans else "rgba(0,0,0,.18)"}" stroke-width="2"/>'
    if grip:
        g+=f'<g clip-path="url(#c{i})"><rect x="-40" y="560" width="80" height="360" fill="url(#g{i})" fill-opacity="{.85 if trans else 1}"/>'
        for k in range(14): g+=f'<rect x="-16" y="{610+k*17}" width="32" height="6" rx="3" fill="rgba(0,0,0,.16)"/>'
        g+='</g>'
    # highlight
    g+=f'<g clip-path="url(#c{i})"><rect x="-{width(600)/2-6}" y="150" width="7" height="720" rx="3.5" fill="rgba(255,255,255,{.5 if not trans else .8})"/>'
    g+=f'<ellipse cx="0" cy="230" rx="3.5" ry="3.5" fill="rgba(0,0,0,.25)"/></g>'
    # bristles
    b=f'<rect x="-44" y="-128" width="88" height="140" rx="16" fill="url(#b{i})" stroke="rgba(0,0,0,.14)" stroke-width="1.5"/>'
    for c in range(15):
        x=-38+c*(76/14)
        b+=f'<rect x="{x-1.4:.1f}" y="{-122+rnd.uniform(0,6):.1f}" width="2.8" height="128" rx="1.4" fill="rgba(0,0,0,.13)"/>'
    for c in range(8):
        x=-35+c*10+rnd.uniform(-2,2)
        b+=f'<rect x="{x:.1f}" y="-126" width="7" height="14" rx="3.5" fill="{tip}" opacity=".9"/>'
    b+='<rect x="-44" y="-128" width="88" height="40" rx="16" fill="rgba(255,255,255,.18)"/>'
    g+=f'<g>{b}</g>'
    return g
BR={
 'oralgos':dict(handle=('#f8a4c8','#e6679c'),bristle='#ff3d86',tip='#ff9cc2'),
 'dental':dict(handle=('#e8eef2','#9fb0ba'),grip=('#ff5fa0','#e0377d'),bristle='#ff4d8d',tip='#ffc1d8',trans=True),
 'gum':dict(handle=('#ffb7d1','#e98aae'),grip=('#ffb0cc','#ea84ab'),bristle='#ffffff',tip='#ffd6e4',trans=True),
 'edel':dict(handle=('#6fe0d6','#2aa79f'),bristle='#f4f7f7',tip='#ffffff'),
 'oralb':dict(handle=('#3a3f4a','#14161b'),bristle='#2c3c5c',tip='#ffffff'),
 'power':dict(handle=('#6a5de0','#3a2fa8'),bristle='#b3a2f0',tip='#d9cffa'),
 'yellow':dict(handle=('#ffe08a','#f0b93a'),bristle='#2f8fe8',tip='#7fc4ff'),
 'gray':dict(handle=('#b9bec6','#7b828d'),bristle='#ff7fae',tip='#ffd0e2'),
 'green':dict(handle=('#9be56a','#58b72e'),bristle='#ffcfa0',tip='#fff0dc'),
 'blue':dict(handle=('#8fb3ee','#4f79c4'),bristle='#ffd2a8',tip='#fff1e0'),
 'lilac':dict(handle=('#7fe0e0','#2aa9ab'),bristle='#b48cf2',tip='#e0cdfb'),
}
_n=[0]
def B(key,x,y,rot,s,shadow=True):
    _n[0]+=1;i=_n[0]
    inner=brush(i,seed=i,**BR[key])
    sh=f'<g filter="url(#blur)" opacity=".38" transform="translate(26,34)">{brush(i+500,seed=i,**{**BR[key],"handle":("#000","#000"),"grip":None,"bristle":"#000","tip":"#000","trans":False})}</g>' if shadow else ''
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{sh}{inner}</g>'

SL=[ # num,title lines,blocks,nota,key,pos
 ('1','ORAL GOS<br>4000 CERDAS',['MELHOR<br>CUSTO<br>BENEFÍCIO','SAI EM MÉDIA<br>R$ 4,00 CADA<br>(TEM KIT COM 6)','CERDAS MUITO<br>MACIAS COM AS<br>PONTAS AFILADAS','10/10'],'oralgos'),
 ('2','DENTALCLEAN<br>FINE TIP MACIA',['OUTRA<br>ÓTIMA<br>OPÇÃO','FÁCIL DE ACHAR<br>E VEM EM DUPLA','CERDAS ULTRA<br>MACIAS COM AS<br>PONTAS AFILADAS','10/10'],'dental'),
 ('3','GUM SENSITIVE<br>CLEAN TEC',['ÓTIMO<br>CUSTO<br>BENEFÍCIO','CERDAS ULTRA<br>MACIAS COM AS<br>PONTAS AFILADAS','TÃO MACIA QUE<br>NEM DÁ PARA<br>SENTIR HAHA','10/10'],'gum'),
 ('4','EDEL WHITE<br>FLOWER <span class="acc">BRUSH</span>',['UM LUXO<br>DE ESCOVA','UM POUCO<br>MAIS CARA','CERDAS ULTRA<br>MACIAS COM AS<br>PONTAS AFILADAS','ERGONÔMICA E FLEXÍVEL','9.5/10'],'edel'),
 ('5','ORAL-B<br>ICONIC',['BOM<br>CUSTO<br>BENEFÍCIO','FÁCIL DE ACHAR<br>NAS FARMÁCIAS','CERDAS MACIAS<br>COM AS PONTAS<br>AFILADAS','9.5/10'],'oralb'),
 ('6','POWERDENT<br>PRO SENSITIVE',['VERSÃO<br>PARECIDA E<br>MAIS EM<br>CONTA QUE<br>A CURAPROX','CERDAS MACIAS<br>MAS AS PONTAS<br>RETAS (NÃO SOU<br>TÃO FÃ)','7/10'],'power'),
]
def bg(variant,idx):
    r=random.Random(idx*7+3)
    circ=''
    for _ in range(9):
        x=r.randint(380,1150);y=r.randint(120,1000);rad=r.randint(70,190)
        c=r.choice(['#ffc27a','#ff5a12','#ffd89a','#c93e00'])
        circ+=f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" opacity="{r.uniform(.18,.4):.2f}"/>'
    return f'''<svg class="bg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>
<linearGradient id="bgg{idx}" x1=".9" y1="0" x2=".1" y2="1"><stop offset="0" stop-color="#ff9a3c"/><stop offset=".55" stop-color="#ff7316"/><stop offset="1" stop-color="#d94a05"/></linearGradient>
<filter id="bgb{idx}"><feGaussianBlur stdDeviation="38"/></filter></defs>
<rect width="1080" height="1350" fill="url(#bgg{idx})"/><g filter="url(#bgb{idx})">{circ}</g>
<rect width="1080" height="1350" fill="url(#vg)"/></svg>'''
def head(): return f'<div class="hd l">INDICAÇÕES</div><div class="hd r">HEALTHCARE</div><div class="ft">{HANDLE}</div>'
slides=[]
# cover
keys=['oralgos','dental','gum','oralb','edel','power']
bs=''
for k,key in enumerate(keys):
    bs+=B(key,960-(k%2)*30,700+k*92,90-3,.74)
cover=f'''<section class="s" id="s1">{bg(0,0)}{head()}
<div class="ctitle"><div class="l1">meu <span class="rk">ranking</span></div><div class="l2">de escovas de dentes</div><div class="l3">(atualmente)</div></div>
<img class="pb" src="img/capa.png" style="left:150px;top:565px;width:760px;filter:drop-shadow(0 28px 34px rgba(90,25,0,.45))"></section>'''
slides.append(cover)
PH={
 'oralgos':'<img class="pb" src="img/b1.png" style="left:{}px;top:{}px;width:226px;transform:rotate(-30deg) scale(1.0)">'.format(650-113,560),
 'dental':'<img class="pb" src="img/b2.png" style="left:{}px;top:{}px;width:227px;transform:rotate(-30deg) scale(1.0)">'.format(650-113,560),
 'gum':'<img class="pb" src="img/b3.png" style="left:{}px;top:{}px;width:197px;transform:rotate(-30deg) scale(1.12)">'.format(650-98,560),
 'edel':'<img class="pb" src="img/b4.png" style="left:470px;top:585px;width:887px;transform:scale(.98);transform-origin:0 0">',
 'oralb':'<img class="pb" src="img/b5.png" style="left:{}px;top:{}px;width:246px;transform:rotate(-30deg) scale(.95)">'.format(650-123,560),
 'power':'<img class="pb" src="img/b6.png" style="left:470px;top:600px;width:891px;transform:scale(.98);transform-origin:0 0">',
}
pos={'oralgos':(610,520,32),'dental':(600,540,32),'gum':(610,520,32),'edel':(600,540,30),'oralb':(620,520,32),'power':(640,500,32)}
for n,(num,title,blocks,key) in enumerate(SL,start=1):
    x,y,rot=pos[key]
    br=B(key,x+420,y-10,-rot-180+180-0,0.0001) if False else ''
    # brush: head at top-left, handle toward bottom-right  => rotate negative? head up, handle down; rotate -32 means head tilts left
    bl=''.join(f'<p>{b}</p>' for b in blocks)
    slides.append(f'''<section class="s" id="s{n+1}">{bg(1,n)}{head()}
<div class="num">{num}.</div><div class="tt">{title}</div><div class="tx">{bl}</div>
{PH[key]}</section>''')
# CTA
fl=''
cfg=[('gray',-70,0),('green',-62,0),('blue',-52,0),('yellow',-44,0),('lilac',-36,0),('oralgos',-28,0)]
keys=['oralgos','yellow','lilac','blue','gray','green']
for k,key in enumerate(keys):
    fl+=B(key,330+k*170-150,1520-k*135-60,-62,.9) if False else B(key,640+k*140-760+420,1110+k*108-420,-118+ -0,.0001) if False else ''
for k,key in enumerate(keys):
    fl+=B(key,700+k*92-200,860+k*110,-122,.88)
cta=f'''<section class="s" id="s8">{bg(2,8)}{head()}
<img class="ph" src="img/cta.jpg">
<div class="cta"><div class="c1"><span class="q">“</span>COMENTA<span class="q">”</span></div><div class="c2">escova</div><div class="c3">E RECEBA OS LINKS</div></div></section>'''
slides.append(cta)
css='''
*{margin:0;padding:0;box-sizing:border-box}body{background:#222;width:1080px}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Jost',sans-serif;color:#fff;margin-bottom:20px}
.pb{position:absolute;transform-origin:50% 0;filter:drop-shadow(0 30px 34px rgba(90,25,0,.5));z-index:3}
.ph{position:absolute;left:0;bottom:0;width:1080px;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 38%);mask-image:linear-gradient(to bottom,transparent 0,#000 38%);z-index:1}
.bg,.art{position:absolute;left:0;top:0}
.s::after{content:"";position:absolute;inset:0;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .5 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>");opacity:.28;mix-blend-mode:overlay;pointer-events:none}
.hd{position:absolute;top:166px;font:600 17px 'Poppins',sans-serif;letter-spacing:.14em;z-index:5}
.hd.l{left:184px}.hd.r{right:182px}
.ft{position:absolute;bottom:92px;left:0;right:0;text-align:center;font:600 18px 'Poppins',sans-serif;letter-spacing:.14em;z-index:5}
.num{position:absolute;left:112px;top:262px;font:400 190px/1 'Kaushan Script',cursive;color:#fff1d8;z-index:4;text-shadow:0 4px 18px rgba(120,40,0,.25)}
.tt{position:absolute;left:372px;top:296px;font:700 74px/1.05 'Poppins',sans-serif;letter-spacing:-.01em;z-index:4;text-shadow:0 4px 20px rgba(120,40,0,.25)}
.acc{color:#fff1d8}
.tx{position:absolute;left:131px;top:560px;z-index:4;font:300 42px/1.18 'Jost',sans-serif;width:480px}
.tx p{margin-bottom:46px}
.ctitle{position:absolute;left:0;right:0;top:268px;text-align:center;z-index:4}
.l1{font:400 96px/1 'Playfair Display',serif;letter-spacing:-.02em}
.rk{font:400 112px 'Kaushan Script',cursive;color:#fff1d8}
.l2{font:400 96px/1.05 'Playfair Display',serif;letter-spacing:-.03em;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:10px}
.l3{font:400 50px 'Kaushan Script',cursive;color:#fff1d8;margin-top:22px}
.cta{position:absolute;left:0;right:0;top:268px;text-align:center;z-index:4;color:#fff1d8}
.c1{font:700 96px/1 'Poppins',sans-serif}.q{font:400 100px 'Kaushan Script',cursive;vertical-align:top;margin:0 10px}
.c2{font:400 120px/1 'Kaushan Script',cursive;margin-top:-6px}
.c3{font:700 90px/1.05 'Poppins',sans-serif;margin-top:6px}
'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400&family=Poppins:wght@600;700&family=Kaushan+Script&family=Playfair+Display:wght@400&display=swap" rel="stylesheet"><style>{css}</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs><filter id="blur"><feGaussianBlur stdDeviation="14"/></filter><radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3a1000" stop-opacity=".35"/></radialGradient></defs></svg>
{''.join(slides)}</body></html>'''
open('ranking.html','w').write(html)
