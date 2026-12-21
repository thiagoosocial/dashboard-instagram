TOOTH="M50,40 C50,15 90,10 100,28 C110,10 150,15 150,40 C155,90 135,110 132,160 C130,200 118,210 112,190 C106,160 94,160 88,190 C82,210 70,200 68,160 C65,110 45,90 50,40Z"
def wrap(inner,bg1,bg2):
    return f'''<svg viewBox="0 0 440 270" width="440" height="270"><defs>
<linearGradient id="bg{bg1[1:]}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>
<linearGradient id="th" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#f1e3d3"/></linearGradient>
<linearGradient id="thy" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#fff6dc"/><stop offset="1" stop-color="#e8cd98"/></linearGradient>
<filter id="sh"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#5a1c00" flood-opacity=".3"/></filter></defs>
<rect width="440" height="270" fill="url(#bg{bg1[1:]})"/>{inner}</svg>'''
def tooth(x,y,s=1,rot=0,fill='url(#th)'):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" filter="url(#sh)"><path d="{TOOTH}" fill="{fill}" stroke="#d9c3a8" stroke-width="2"/><path d="M62,38 C62,24 80,20 88,30" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/></g>'
# 1 carie
carie=wrap(tooth(110,10,1.05,0,'url(#thy)')+
 '<g transform="translate(110,10) scale(1.05)"><path d="M92,34 C80,40 78,60 90,66 C100,72 118,66 116,50 C114,38 104,30 92,34Z" fill="#4a2a14"/><path d="M96,44 C90,50 92,58 100,58 C108,58 110,50 104,45Z" fill="#1d0e05"/><circle cx="70" cy="72" r="6" fill="#7a4a22" opacity=".85"/><circle cx="128" cy="86" r="5" fill="#8a5a2c" opacity=".8"/><circle cx="108" cy="92" r="4" fill="#9a6a38" opacity=".7"/></g>'
 +'<g fill="#fff" opacity=".9"><circle cx="355" cy="70" r="10"/><circle cx="378" cy="100" r="6"/><circle cx="335" cy="108" r="5"/></g>','#ffd9b0','#ff9d4d')
def T(cx,cy,s,r=0,fill='url(#th)'):
    return f'<g transform="translate({cx},{cy}) rotate({r}) scale({s}) translate(-100,-110)" filter="url(#sh)"><path d="{TOOTH}" fill="{fill}" stroke="#d9c3a8" stroke-width="2"/><path d="M62,38 C62,24 80,20 88,30" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"/></g>'
gengiv=wrap(T(220,100,1.0)+
 '<path d="M30,172 C60,150 80,170 110,160 C140,150 160,172 190,160 C220,148 240,172 270,160 C300,150 330,172 360,160 C385,152 400,160 420,164 L420,270 L30,270Z" fill="#d8264a"/><path d="M30,172 C60,150 80,170 110,160 C140,150 160,172 190,160 C220,148 240,172 270,160 C300,150 330,172 360,160 C385,152 400,160 420,164" fill="none" stroke="#ff7a96" stroke-width="9" stroke-linecap="round"/>'
 +'<g fill="#b5122f"><path d="M100,200 q-10,18 0,26 q10,-8 0,-26z"/><path d="M330,205 q-9,16 0,22 q9,-6 0,-22z"/></g>','#ffe0c4','#ff8a3d')
perio=wrap('<path d="M0,215 C90,200 150,225 220,212 C290,200 350,222 440,206 L440,270 L0,270Z" fill="#efe1cf"/>'
 +T(220,118,1.0,0)+
 '<path d="M0,176 C60,160 100,182 150,172 L150,215 C90,224 40,214 0,222Z" fill="#d8264a"/><path d="M290,172 C340,182 390,160 440,176 L440,222 C400,214 350,224 290,215Z" fill="#d8264a"/>'
 +'<circle cx="332" cy="190" r="9" fill="#f4c542"/><circle cx="358" cy="204" r="6" fill="#f4c542" opacity=".85"/><circle cx="105" cy="196" r="7" fill="#f4c542" opacity=".85"/>','#ffd5a8','#ff7f2a')
brux=wrap(T(220,60,.62,180)+T(220,186,.62,0)
 +'<rect x="160" y="119" width="120" height="10" rx="5" fill="#f0c98a" opacity=".9"/>'
 +'<path d="M222,100 l-5,18 l8,10" fill="none" stroke="#a37a4a" stroke-width="3" stroke-linecap="round"/>'
 +'<g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"><path d="M300,100 l22,-16 l-6,22 l24,-14"/><path d="M110,150 l-22,16 l6,-22 l-24,14"/></g>','#ffe3c6','#ff9340')
cards=[('Cárie','Perda de esmalte causada por bactérias e açúcar, podendo atingir o nervo.',carie),
 ('Gengivite','Inflamação da gengiva por placa acumulada. Sangra ao escovar, mas é reversível.',gengiv),
 ('Periodontite','Infecção que atinge o osso de suporte e pode deixar o dente mole.',perio),
 ('Bruxismo','Ranger ou apertar os dentes desgasta o esmalte e causa dor e trincas.',brux)]
import os,base64
def media(t,svg):
    f='fotos/%s.jpg'%t.lower()
    if os.path.exists(f):
        b=base64.b64encode(open(f,'rb').read()).decode()
        return f'<div class="ph" style="background-image:url(data:image/jpeg;base64,{b})"></div>'
    return svg
c=''.join(f'<div class="c">{media(t,svg)}<h3>{t}</h3><p>{d}</p></div>' for t,d,svg in cards)
html=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700;800&family=Inter:wght@400;500&display=swap" rel="stylesheet"><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#fff;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.brand{{position:absolute;top:62px;left:0;right:0;text-align:center;font:700 40px Poppins;color:#1d1410;letter-spacing:-.01em}}.brand b{{color:#ff7a1a}}
h1{{position:absolute;top:118px;left:0;right:0;text-align:center;font:800 104px/.96 Poppins;letter-spacing:-.04em;background:linear-gradient(90deg,#ff5a00,#ff9a2e 60%,#ffc15a);-webkit-background-clip:text;color:transparent}}
.g{{position:absolute;left:80px;top:332px;width:920px;display:grid;grid-template-columns:440px 440px;column-gap:40px;row-gap:26px}}
.ph{{width:440px;height:270px;border-radius:22px;border:2px solid #f0d9c4;background-size:cover;background-position:center}}
.c svg{{display:block;border-radius:22px;border:2px solid #f0d9c4}}
.c h3{{margin-top:18px;text-align:center;font:700 34px Poppins;color:#e8590c;letter-spacing:-.01em}}
.c p{{margin-top:8px;text-align:center;font:400 23px/1.3 Inter;color:#2a1f18;padding:0 8px}}
.ft{{position:absolute;bottom:34px;left:0;right:0;text-align:center;font:600 24px Poppins;color:#e8590c}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:14px;background:linear-gradient(90deg,#ff5a00,#ffc15a)}}
</style></head><body><div class="brand">@cisos<b>odonto</b></div><h1>Tipos de doenças<br>dos dentes</h1><div class="g">{c}</div><div class="ft">Na dúvida, agende sua avaliação ✦ @cisosodonto</div><div class="bar"></div></body></html>'''
open('doencas.html','w').write(html)
