# Gera natal.html (6 slides 1080x1350): fundos recoloridos (base/*.png) + texto em HTML
def letter(corpo, size, top, to=64):
    return f'<div class="letter" style="top:{top}px"><div class="to" style="font-size:{to}px">Querido Papai Noel,</div><div class="body" style="font-size:{size}px">{corpo}</div></div>'
def slide(i, bg, inner): return f'<div class="slide" id="s{i}" style="background-image:url(base/{bg}.png)">{inner}</div>'
S=[]
S.append(slide(1,'capa','''<div class="cv"><div class="q">QUERIDO</div><div class="pn">PAPAI<br>NOEL</div>
<svg class="ar" width="130" height="20" viewBox="0 0 130 20"><path d="M0 10H126M116 2l10 8-10 8" fill="none" stroke="#f7efe8" stroke-width="2"/></svg>
<div class="h">@dskoralclinic</div></div>'''))
S.append(slide(2,'carta13',letter("<b>Quero um sorriso sem vergonha,</b><br>que eu sorria nas fotos da ceia<br>sem esconder os dentes<br>e sem pensar duas vezes.",29,520,50)))
S.append(slide(3,'carta14',letter("<b>Quero uma limpeza<br>em dia.</b>",54,520,56)))
S.append(slide(4,'carta14',letter("<b>Quero uma avaliação<br>sem julgamento,</b><br>sem sermão<br>e sem susto.",36,515,50)))
S.append(slide(5,'carta14',letter("Quero <b>aquele tratamento</b><br>que eu venho adiando<br>o ano inteiro.",36,520,52)))
S.append(slide(6,'carta14',letter("Este ano não quero<br>mais coisas materiais.<br><b>Quero cuidar de mim.</b>",37,520,52)))
html='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Carrossel – Querido Papai Noel</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Yellowtail&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:'Poppins',sans-serif;display:flex;flex-direction:column;gap:40px;align-items:center;padding:40px}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background-size:1080px 1350px}
.cv{position:absolute;left:0;right:0;top:515px;text-align:center;color:#f7efe8}
.q{font-size:48px;font-weight:300;letter-spacing:.09em}
.pn{font-size:150px;font-weight:800;line-height:.9;letter-spacing:-.06em;margin-top:12px}
.ar{display:block;margin:38px auto 0}
.h{margin-top:46px;font-size:30px;font-weight:600;letter-spacing:-.01em}
.letter{position:absolute;left:280px;width:560px;text-align:center;color:#4a342a}
.to{font-family:'Yellowtail';color:#7a4a37;line-height:1;margin-bottom:18px}
.body{line-height:1.22;letter-spacing:-.025em}
.body b{font-weight:600}
</style></head><body>
'''+"\n".join(S)+"\n</body></html>"
open('natal.html','w').write(html)
