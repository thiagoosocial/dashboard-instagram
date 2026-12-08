"""Gera post 'Talvez voce possa estar estragando as suas facetas!' (1080x1350) para DSK e Cisos a partir de fundo.png"""
T={'dsk':dict(handle='@dskoralclinic',btn='linear-gradient(90deg,#6a3f2c,#b8825a)',arrow='#6a3f2c'),
   'cisos':dict(handle='@cisosodonto',btn='linear-gradient(90deg,#d4480a,#ff9b45)',arrow='#d4480a')}
for k,c in T.items():
    h=c['handle']
    html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Facetas – {h}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,300;0,400;0,700;0,800;1,300;1,400;1,700;1,800&family=Playfair+Display:ital,wght@1,700;1,900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;background:url(fundo.png) 0 0/1080px 1350px;color:#fff;font-family:'Inter',sans-serif}}
.hd{{position:absolute;top:93px;font-size:13px;letter-spacing:.06em;text-transform:uppercase;font-style:italic;font-weight:300;white-space:nowrap}}
.hd b{{font-weight:800}}
.t1{{position:absolute;left:262px;top:776px;font-size:45px;font-weight:800;letter-spacing:-.02em;line-height:1}}
.t2{{position:absolute;left:341px;top:820px;font-size:45px;font-style:italic;font-weight:300;line-height:1;letter-spacing:-.01em}}
.t3{{position:absolute;left:0;width:1080px;text-align:center;top:824px;font-family:"Playfair Display",serif;font-style:italic;font-weight:900;font-size:141px;line-height:1;letter-spacing:-.045em}}
.t4{{position:absolute;left:242px;top:962px;font-size:45px;font-weight:300;line-height:1;letter-spacing:-.01em}}
.t5{{position:absolute;left:372px;top:956px;font-family:"Playfair Display",serif;font-style:italic;font-weight:900;font-size:128px;line-height:1;letter-spacing:-.04em}}
.btn{{position:absolute;left:372px;top:1123px;width:336px;height:56px;border-radius:30px;background:{c['btn']};display:flex;align-items:center;justify-content:center;gap:14px;font-weight:800;font-size:21px;letter-spacing:.005em;box-shadow:0 6px 18px rgba(0,0,0,.4)}}
.ic{{width:26px;height:26px;border-radius:50%;background:#fff;display:grid;place-items:center}}
.ft{{position:absolute;left:0;right:0;top:1246px;text-align:center}}
.ft div{{font-size:15px;font-weight:700;letter-spacing:.02em;margin-top:2px}}
</style></head><body><div class="s" id="s">
<div class="hd" style="left:101px"><b>{h}</b></div>
<div class="hd" style="right:101px">Odontologia<b>&amp;</b>Saúde</div>
<div class="t1">Talvez você</div><div class="t2">possa estar</div>
<div class="t3">Estragando</div><div class="t4">as suas</div><div class="t5">facetas!</div>
<div class="btn">ENTENDA O MOTIVO <span class="ic"><svg width="16" height="16" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="{c['arrow']}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span></div>
<div class="ft"><svg width="84" height="30" viewBox="0 0 84 30"><path d="M2 12C26 24 56 22 82 4C60 14 30 16 2 12Z" fill="#fff"/></svg><div>{h}</div></div>
</div></body></html>'''
    open(f'facetas_{k}.html','w').write(html)
