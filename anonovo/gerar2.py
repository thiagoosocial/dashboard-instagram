import random, math
r=random.Random(7)
def burst(cx,cy,R,n,col,w=5):
    s=''
    for i in range(n):
        a=2*math.pi*i/n+r.uniform(-.05,.05); r0=R*.28; r1=R*r.uniform(.75,1.0)
        s+=f'<line x1="{cx+r0*math.cos(a):.0f}" y1="{cy+r0*math.sin(a):.0f}" x2="{cx+r1*math.cos(a):.0f}" y2="{cy+r1*math.sin(a):.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
        d=R*r.uniform(1.0,1.12)
        s+=f'<circle cx="{cx+d*math.cos(a):.0f}" cy="{cy+d*math.sin(a):.0f}" r="{r.uniform(3,7):.1f}" fill="{col}"/>'
    return s
def star(x,y,s,col='#fff3d6'):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0,-30 C3,-8 8,-3 30,0 C8,3 3,8 0,30 C-3,8 -8,3 -30,0 C-8,-3 -3,-8 0,-30Z" fill="{col}"/>'
fx=burst(170,300,160,22,'#ffd36b')+burst(920,300,120,18,'#ffb27a',4)+burst(960,520,110,16,'#ffd36b',4)+burst(110,640,100,14,'#ffb27a',4)
conf=''.join(f'<rect x="{r.randint(20,1050)}" y="{r.randint(20,1330)}" width="{r.randint(8,18)}" height="{r.randint(5,9)}" rx="2" fill="{r.choice(["#ffd36b","#fff3d6","#ffb27a","#ff5a12"])}" opacity="{r.uniform(.5,.95):.2f}" transform="rotate({r.randint(0,180)} {r.randint(20,1050)} {r.randint(20,1330)})"/>' for _ in range(70))
sp=star(520,150,1.1)+star(80,430,.7)+star(1000,760,.9)+star(150,1010,.8)+star(940,1060,.6)+star(300,820,.5)
tooth='''<g transform="translate(540,930) scale(1.25)"><path d="M-70,-70 C-70,-100 -20,-104 0,-80 C20,-104 70,-100 70,-70 C76,-10 52,20 48,80 C45,125 28,130 22,92 C16,50 -16,50 -22,92 C-28,130 -45,125 -48,80 C-52,20 -76,-10 -70,-70Z" fill="url(#tg)" stroke="#fff" stroke-width="3"/><path d="M-50,-72 C-50,-88 -26,-92 -14,-80" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".9"/></g>'''
svg=f'''<svg class="art" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>
<radialGradient id="bg" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#ff9a3c"/><stop offset=".45" stop-color="#e8590c"/><stop offset="1" stop-color="#5a1c03"/></radialGradient>
<radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient>
<linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#ffe4bd"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="18"/></filter><filter id="sh"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#3a1000" flood-opacity=".5"/></filter></defs>
<rect width="1080" height="1350" fill="url(#bg)"/>
<circle cx="540" cy="560" r="480" fill="url(#gl)"/>
<g opacity=".9">{fx}</g>{conf}{sp}
</svg>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,900&family=Poppins:ital,wght@0,300;0,700;1,300;1,700&display=swap" rel="stylesheet"><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Poppins',sans-serif;color:#fff}}
.art{{position:absolute;left:0;top:0}}
.hl{{position:absolute;top:96px;left:100px;font:700 italic 19px 'Poppins';letter-spacing:.04em}}
.hr{{position:absolute;top:96px;right:100px;font:300 italic 19px 'Poppins';letter-spacing:.06em;opacity:.9}}.hr b{{font-weight:700}}
.tx{{position:absolute;left:0;right:0;text-align:center;text-shadow:0 8px 26px rgba(80,20,0,.4)}}
.a{{top:330px;font:700 84px/1 'Poppins';letter-spacing:-.03em}}
.b{{text-shadow:none;top:408px;font:900 italic 200px/1 'Playfair Display';letter-spacing:-.045em;background:linear-gradient(180deg,#ffffff,#ffe9c4);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 12px 18px rgba(80,20,0,.45))}}
.c{{top:668px;font:300 italic 62px/1 'Poppins';letter-spacing:-.02em}}
.d{{text-shadow:none;top:716px;font:900 italic 215px/1 'Playfair Display';letter-spacing:-.045em;background:linear-gradient(180deg,#ffffff,#ffe9c4);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 12px 18px rgba(80,20,0,.45))}}
.e{{text-shadow:none;top:960px;font:900 italic 132px/1 'Playfair Display';letter-spacing:-.04em;background:linear-gradient(180deg,#ffffff,#ffe9c4);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 10px 16px rgba(80,20,0,.45))}}
.msg{{position:absolute;left:0;right:0;top:1086px;text-align:center;font:600 40px/1.25 'Poppins';letter-spacing:-.01em;text-shadow:0 4px 14px rgba(80,20,0,.35)}}
.pill{{position:absolute;left:50%;top:1090px;transform:translateX(-50%);padding:24px 58px;border-radius:60px;background:linear-gradient(90deg,#c2410c,#ff9a3c);font:700 34px 'Poppins';letter-spacing:.01em;box-shadow:0 14px 30px rgba(70,15,0,.4);white-space:nowrap}}
.ft{{position:absolute;bottom:44px;left:0;right:0;text-align:center;font:600 26px 'Poppins'}}
.sm{{display:block;margin:0 auto 10px;width:100px;height:16px}}
</style></head><body>{svg}
<div class="hl">@CISOSODONTO</div><div class="hr">ODONTOLOGIA<b>&amp;</b>SAÚDE</div>
<div class="tx a">Feliz</div><div class="tx b">Ano Novo!</div>
<div class="tx c">que 2027 seja cheio de</div><div class="tx d">sorrisos</div>
<div class="tx e">e coisas boas!</div>
<div class="ft"><svg class="sm" viewBox="0 0 100 16"><path d="M4,6 C30,16 70,16 96,2 C70,10 30,10 4,6Z" fill="#fff"/></svg>@cisosodonto</div></body></html>'''
open('anonovo2.html','w').write(html)
