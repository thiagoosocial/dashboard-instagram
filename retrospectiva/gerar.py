"""Gera o HTML dos 9 slides (1080x1920) da Retrospectiva Odontologica 2026 em um tema (dsk | cisos)."""
import sys
tema=sys.argv[1]
FEED=len(sys.argv)>2 and sys.argv[2]=='feed'
SH=1350 if FEED else 1920
PFX='feed_' if FEED else ''
F=lambda a,b: b if FEED else a
CFG={
 'dsk':dict(handle='@dskoralclinic',A='#ecc9a0',B='#f3dc9c',C='#f4a07c',body='#f0dcc4',
            strip='linear-gradient(#e3b57e,#f3dcb6 55%,#c98a50)',card='#0f0b09',star=('#fff1dc','#d9a067','#7a3f22'),
            tooth=('#fff4e2','#e6b684','#6b3a22','#f4d8ae','#b0703f','#3a2016'),glow='#c98a50'),
 'cisos':dict(handle='@cisosodonto',A='#ffb27a',B='#ffd36b',C='#ff7a45',body='#ffe0c4',
            strip='linear-gradient(#ff9a40,#ffe0b8 55%,#ff6a1a)',card='#0e0805',star=('#fff1dc','#ff9b45','#b53d0a'),
            tooth=('#fff4e2','#ffbe7e','#a8380a','#ffd9a8','#ff7a1a','#4a1a06'),glow='#ff9b45'),
}[tema]
U=f'''<div class="ui t"><div class="c"><svg width="34" height="34" viewBox="0 0 24 24"><path d="M15 4 7 12l8 8" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div class="h">{CFG['handle']}</div>
<div class="c"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M3 9v6h4l5 4V5L7 9z" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/><path d="M16 8.5c1.6 1.8 1.6 5.2 0 7" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg></div></div>'''
def B(share=False):
    sh='<div class="share">Compartilhar story</div>' if share else ''
    return f'<div class="av">Avançar</div><div class="ui b"><div class="c dn"><svg width="38" height="38" viewBox="0 0 24 24"><path d="M12 4v15M6 13l6 6 6-6" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>{sh}</div>'
def star(x,y,s,rot=0):
    a,b,c=CFG['star']; i=f'{x}{y}'.replace('.','')
    return f'<svg class="sp" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg)" viewBox="-70 -70 140 140"><defs><linearGradient id="g{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".45" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs><path d="M0 -66 Q5 -7 66 0 Q5 7 0 66 Q-5 7 -66 0 Q-5 -7 0 -66Z" fill="url(#g{i})"/><path d="M0 -30 Q3 -3 30 0 Q3 3 0 30 Q-3 3 -30 0 Q-3 -3 0 -30Z" fill="#fff" opacity=".85"/></svg>'
def tooth(size,rot=0,uid='t'):
    t=CFG['tooth']
    return f'''<svg style="width:{size}px;height:{size*1.2}px;transform:rotate({rot}deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))" viewBox="0 0 200 240"><defs>
<linearGradient id="{uid}a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t[0]}"/><stop offset=".22" stop-color="{t[1]}"/><stop offset=".45" stop-color="{t[2]}"/><stop offset=".62" stop-color="{t[3]}"/><stop offset=".82" stop-color="{t[4]}"/><stop offset="1" stop-color="{t[5]}"/></linearGradient>
<linearGradient id="{uid}b" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="{uid}f"><feGaussianBlur stdDeviation="2.2"/></filter></defs>
<path id="{uid}p" d="M100 22C78 8 40 12 30 42C22 66 38 92 42 118C46 150 44 210 62 222C80 232 84 190 100 188C116 190 120 232 138 222C156 210 154 150 158 118C162 92 178 66 170 42C160 12 122 8 100 22Z" fill="url(#{uid}a)" stroke="{t[0]}" stroke-opacity=".7" stroke-width="2"/>
<path d="M52 40C60 26 82 20 96 28C80 30 62 40 56 62C52 72 46 56 52 40Z" fill="#fff" opacity=".9" filter="url(#{uid}f)"/>
<path d="M150 70C156 90 150 120 146 150" fill="none" stroke="url(#{uid}b)" stroke-width="9" stroke-linecap="round" opacity=".8" filter="url(#{uid}f)"/>
<ellipse cx="100" cy="110" rx="26" ry="60" fill="url(#{uid}b)" opacity=".35" filter="url(#{uid}f)"/></svg>'''
CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#000;font-family:'Figtree',sans-serif;display:flex;flex-direction:column;gap:40px;align-items:center;padding:40px}}
.slide{{position:relative;width:1080px;height:{SH}px;overflow:hidden;background-size:cover;color:{CFG['body']}}}
.ui{{position:absolute;left:0;right:0;display:flex;align-items:center;z-index:9}}
.ui.t{{top:{F(130,64)}px;padding:0 70px;justify-content:space-between}}
.c{{width:{F(100,86)}px;height:{F(100,86)}px;border-radius:50%;background:rgba(24,16,12,.55);backdrop-filter:blur(8px);display:grid;place-items:center}}
.h{{background:rgba(24,16,12,.55);backdrop-filter:blur(8px);border-radius:60px;padding:22px 40px;font-weight:700;font-size:34px;color:#fff;letter-spacing:-.01em}}
.ui.b{{bottom:{F(70,40)}px;padding:0 70px;gap:50px}}
.av{{position:absolute;left:62px;bottom:{F(196,142)}px;font-size:23px;color:#fff;background:rgba(24,16,12,.4);padding:4px 12px;border-radius:8px;z-index:9}}
.share{{flex:0 0 auto;margin:0 auto;transform:translateX(-20px);background:#fff;color:#111;font-weight:700;font-size:34px;padding:0 50px;height:{F(100,86)}px;border-radius:60px;display:grid;place-items:center;letter-spacing:-.02em}}
.col{{position:absolute;left:90px;right:90px;text-align:center;display:flex;flex-direction:column;align-items:center}}
.u{{font-family:'Unbounded',sans-serif;font-weight:700;letter-spacing:-.03em;line-height:1.14}}
.p{{font-size:33px;line-height:1.28;font-weight:400}}.p b{{font-weight:800}}
.num{{font-family:'Unbounded',sans-serif;font-weight:900;line-height:1;letter-spacing:-.05em}}
.em{{font-family:'Noto Color Emoji'}}
.sp{{position:absolute;filter:drop-shadow(0 0 14px rgba(255,220,170,.55));z-index:6}}
'''
def S(i,inner,share=False,bg=None): return f'<div class="slide" id="s{i}" style="background-image:url(fundos_{PFX}{tema}/s{i}.jpg)">{U}{inner}{B(share)}</div>'
A,Bc,C=CFG['A'],CFG['B'],CFG['C']
sl=[]
sl.append(S(1,f'<div class="col" style="top:{F(740,440)}px"><div class="u" style="font-size:72px;color:{A}">Aperte os cintos.</div><div class="u" style="margin-top:64px;font-size:60px;line-height:1.2;color:#fff3e2;text-shadow:0 0 50px {A}66">Sua retrospectiva odontológica <span style="color:{Bc}">2026</span> chegou!</div></div>'))
sl.append(S(2,f'<div class="col" style="top:{F(790,520)}px"><div class="u" style="font-size:58px;color:{Bc}">Neste ano, você sorriu muito, mas muito!</div><div class="p" style="margin-top:34px;color:{Bc}">A gente acompanhou tudo.</div></div>'))
sl.append(S(3,f'<div class="col" style="top:{F(640,300)}px"><div class="u" style="font-size:44px;color:{Bc}">Se contar, ninguém acredita!</div><div class="num" style="font-size:{F(300,260)}px;color:{Bc};margin-top:{F(70,40)}px;text-shadow:0 0 60px {Bc}55">730</div><div class="u" style="font-size:56px;color:{Bc};margin-top:60px">escovações</div><div class="p" style="margin-top:50px;color:{Bc};font-size:32px">Parabéns pela constância. <b>Seu esmalte agradece.</b></div></div>',True))
sl.append(S(4,f'<div class="col" style="top:{F(470,285)}px"><div class="u" style="font-size:50px;color:{A}">Você foi ao dentista</div><div class="num" style="font-size:{F(480,330)}px;color:{A};margin-top:{F(30,20)}px;text-shadow:0 0 80px {A}44">2</div><div class="u" style="font-size:56px;color:{A};margin-top:20px">vezes em 2026</div><div class="p" style="margin-top:56px;color:{A};font-size:32px">Já é um ótimo começo. <b>Mas com certeza poderia ter ido mais.</b></div></div>',True))
sl.append(S(5,f'<div class="col" style="top:{F(780,480)}px"><div class="u" style="font-size:54px;color:{C}">Você alternou entre <b style="font-weight:900">251 desculpas</b> para adiar a consulta</div><div class="p" style="margin-top:44px;color:{C};font-size:31px">“Semana que vem”, “tô sem tempo”, “nem tá doendo”. Sua agenda deve estar pedindo arrego.</div></div>'))
items=[('Escovar antes de dormir <span class="em">🤍</span>',1),('Café logo cedo <span class="em">☕</span>',0),('Fio dental só às vezes',0),('“Depois eu marco”',0),('Sorrir para todas as fotos de fim de ano',0)]
rows=''
for n,(t,first) in enumerate(items,1):
    col='#fff' if first else C
    ic='<svg width="46" height="46" viewBox="0 0 24 24"><path d="M5 20V10M10 20V5M15 20V12M20 20V8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>' if first else f'<svg width="34" height="34" viewBox="0 0 24 24"><path d="M5 3l16 9-16 9z" fill="{C}"/></svg>'
    rows+=f'<div class="row" style="border-top:2px solid {C}88"><span class="n">{n}</span><span class="t u" style="color:{col};font-size:{40 if first else 40}px">{t}</span>{ic}</div>'
rows+=f'<div style="border-top:2px solid {C}88"></div>'
sl.append(S(6,f'<div class="col" style="top:{F(520,250)}px"><div class="u" style="font-size:40px;color:{C};margin-bottom:{F(46,24)}px">Seus hábitos mais frequentes de 2026</div><div class="list">{rows}</div></div>',True))
card=f'''<div class="card"><div class="circ">{tooth(F(260,175),-12,'c')}</div><div class="ctitle">Volta em<br>6 meses.</div><div class="cl"></div><div class="ch">{CFG['handle']}</div><div class="strip"><span class="v1">RETROSPECTIVA2026</span><span class="v2">{CFG['handle'].upper()}</span></div></div>'''
sl.append(S(7,f'<div class="col" style="top:{F(330,170)}px"><div class="u" style="font-size:{F(50,44)}px;color:{A}">O que você mais ouviu em 2026</div><div class="p" style="margin-top:36px;color:{A};font-size:31px">Depois de <b>12 meses</b> em conexão direta com o seu “depois eu marco”, era óbvio: você está no time dos que prometem voltar.</div></div>{card}{star(90,F(730,480),F(120,100))}{star(930,F(560,330),70,15)}{star(965,F(980,700),60)}{star(880,F(1480,1040),F(150,120))}{star(60,F(1400,980),90,-10)}{star(560,F(600,380),50)}',True))
sl.append(S(8,f'<div class="col" style="top:{F(330,170)}px"><div class="p" style="color:{A};font-size:36px;font-weight:500;margin-bottom:26px">Você e o seu sorriso tinham química.</div><div class="p" style="color:{A};font-size:32px;font-weight:500">Seu status dental:</div><div class="u" style="font-size:58px;color:{A};margin-top:14px">Relacionamento<br>à distância</div></div><div class="obj">{tooth(F(420,320),-24,'o')}</div><div class="col" style="top:{F(1380,930)}px"><div class="p" style="color:{A};font-size:31px">Vocês se amam, mas só se veem <b>uma ou duas vezes</b> por ano.</div></div>',True))
sl.append(S(9,f'<div class="col" style="top:{F(730,430)}px"><div class="p" style="color:{Bc};font-size:36px;font-weight:700;margin-bottom:22px">Veredito:</div><div class="u" style="font-size:56px;color:{Bc}">Você ainda precisa visitar seu dentista antes do final do ano.</div><div class="btn">Estamos te esperando</div></div>'))
CSS+=f'''.list{{width:100%;text-align:left}}
.row{{display:flex;align-items:center;gap:34px;padding:{F(36,22)}px 8px;min-height:{F(150,104)}px}}
.row .n{{font-size:40px;font-weight:400;color:#fff;width:44px;text-align:center}}
.row .t{{flex:1;line-height:1.18}}
.obj{{position:absolute;left:0;right:0;top:{F(780,500)}px;display:flex;justify-content:center}}
.card{{position:absolute;left:100px;top:{F(690,470)}px;width:880px;height:{F(1000,690)}px;border-radius:80px 80px 80px 80px;background:{CFG['card']};overflow:hidden;z-index:5;box-shadow:0 30px 80px rgba(0,0,0,.45);
 background-image:radial-gradient({CFG['glow']}55 1.2px,transparent 1.6px);background-size:34px 34px}}
.circ{{position:absolute;left:{F(55,50)}px;top:{F(45,30)}px;width:{F(560,380)}px;height:{F(560,380)}px;border-radius:50%;background:radial-gradient(circle at 40% 35%,{CFG['glow']}aa,#2a1810 70%);border:6px solid #e8dccd22;display:grid;place-items:center}}
.ctitle{{position:absolute;left:62px;top:{F(630,430)}px;font-family:'Anton',sans-serif;font-size:{F(124,92)}px;line-height:.98;color:#fdf1de;letter-spacing:-.005em}}
.cl{{position:absolute;left:62px;right:190px;bottom:{F(84,70)}px;border-top:2px solid #ffffff44}}
.ch{{position:absolute;left:62px;bottom:34px;font-weight:700;font-size:28px;color:{A}}}
.strip{{position:absolute;right:0;top:0;bottom:0;width:130px;background:{CFG['strip']};border-radius:0 80px 80px 0}}
.strip span{{position:absolute;writing-mode:vertical-rl;color:#1a0f0a;white-space:nowrap}}
.v1{{left:30px;top:{F(40,30)}px;font-family:'Anton';font-size:{F(56,46)}px;line-height:1;letter-spacing:.005em}}
.v2{{left:42px;top:{F(560,400)}px;font-weight:800;font-size:{F(28,24)}px;letter-spacing:.04em}}
.btn{{margin-top:70px;background:{Bc};color:#1a0f0a;font-weight:700;font-size:38px;padding:0 64px;height:130px;border-radius:70px;display:grid;place-items:center;letter-spacing:-.02em}}
'''
html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Retrospectiva odontológica 2026 – {CFG['handle']}</title>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;700;800&family=Unbounded:wght@500;700;900&family=Anton&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{chr(10).join(sl)}
</body></html>'''
open(f'retro_{PFX}{tema}.html','w').write(html)
