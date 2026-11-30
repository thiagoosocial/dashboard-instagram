# Gera natal.html (6 slides 1080x1350) – carrossel "Querido Papai Noel" na identidade DSK
DEFS = """
<defs>
 <filter id="paper" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" seed="4" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0.35 0 0 0 0.7  0.35 0 0 0 0.7  0.35 0 0 0 0.7  0 0 0 0 1" result="g"/>
  <feBlend in="SourceGraphic" in2="g" mode="multiply" result="m"/>
  <feComposite in="m" in2="SourceAlpha" operator="in"/>
 </filter>
 <filter id="fiber" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.035 0.05" numOctaves="4" seed="9" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0.5 0 0 0 0.62  0.5 0 0 0 0.62  0.5 0 0 0 0.62  0 0 0 0 1" result="g"/>
  <feBlend in="SourceGraphic" in2="g" mode="multiply" result="m"/>
  <feComposite in="m" in2="SourceAlpha" operator="in"/>
 </filter>
 <filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="22" stdDeviation="22" flood-color="#3b2418" flood-opacity=".30"/></filter>
 <filter id="sh2" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="-8" stdDeviation="9" flood-color="#2b170d" flood-opacity=".28"/></filter>
 <filter id="shl" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#3b2418" flood-opacity=".22"/></filter>
 <linearGradient id="gF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9755a"/><stop offset="1" stop-color="#8a5a42"/></linearGradient>
</defs>"""

def capa():
    return f"""<svg width="1080" height="1350" viewBox="0 0 1080 1350">{DEFS}
  <rect width="1080" height="1350" fill="#7e503c" filter="url(#fiber)"/>
  <path d="M-10 505 L505 1070 Q540 1100 575 1070 L1090 505 L1090 1360 L-10 1360Z" fill="#6f4333" filter="url(#fiber)"/>
  <path d="M-10 505 L505 1070 Q540 1100 575 1070 L1090 505 L1090 -10 L-10 -10Z" fill="#8c5c44" filter="url(#sh2)"/>
  <path d="M-10 505 L505 1070 Q540 1100 575 1070 L1090 505 L1090 -10 L-10 -10Z" fill="#8c5c44" filter="url(#fiber)"/>
</svg>"""

def carta(letter_top):
    # envelope aberto com carta; letter_top = y do topo da carta
    return f"""<svg width="1080" height="1350" viewBox="0 0 1080 1350">{DEFS}
  <rect width="1080" height="1350" fill="#efe1d5" filter="url(#paper)"/>
  <g filter="url(#sh)">
   <rect x="150" y="520" width="780" height="640" rx="14" fill="#7a4a37"/>
   <path d="M150 530 L540 220 L930 530Z" fill="#a06b50" stroke="#a06b50" stroke-width="30" stroke-linejoin="round"/>
  </g>
  <path d="M150 530 L540 220 L930 530Z" fill="#a06b50" stroke="#a06b50" stroke-width="30" stroke-linejoin="round" filter="url(#fiber)"/>
  <rect x="150" y="520" width="780" height="640" rx="14" fill="#7a4a37" filter="url(#fiber)" opacity=".0"/>
  <g filter="url(#shl)"><rect x="220" y="{letter_top}" width="640" height="560" rx="4" fill="#fbf6ef" filter="url(#paper)"/></g>
  <g filter="url(#sh2)">
   <path d="M150 560 L540 850 L150 1080Z" fill="#94623f" opacity="0"/>
  </g>
  <path d="M150 548 L540 1050 L150 1160Z" fill="#9a6a50" filter="url(#fiber)"/>
  <path d="M930 548 L540 1050 L930 1160Z" fill="#9a6a50" filter="url(#fiber)"/>
  <path d="M150 1160 L540 1040 L930 1160Z" fill="#b07a5d" filter="url(#fiber)"/>
</svg>"""

def slide(i, svg, content, cover=False):
    return f'<div class="slide" id="s{i}">{svg}<div class="head"><span>@dskoralclinic</span></div>{content}</div>'

def carta_txt(corpo, size=54, top=470):
    return f'<div class="letter" style="top:{top}px"><div class="to">Querido Papai Noel,</div><div class="body" style="font-size:{size}px">{corpo}</div></div>'

slides=[]
slides.append(slide(1, capa(), """
 <div class="cv"><div class="q">QUERIDO</div><div class="pn">PAPAI<br>NOEL</div><div class="ar"><svg width="130" height="20" viewBox="0 0 130 20"><path d="M0 10H126M116 2l10 8-10 8" fill="none" stroke="#f7efe8" stroke-width="2"/></svg></div></div>
 <div class="em" style="left:130px;top:640px;font-size:76px;transform:rotate(-12deg)">⭐</div>
 <div class="em" style="right:120px;top:600px;font-size:84px;transform:rotate(10deg)">✨</div>
 <div class="em" style="right:300px;top:1000px;font-size:70px">🤎</div>""", True))
slides.append(slide(2, carta(370), carta_txt("<b>Quero um sorriso sem vergonha,</b><br>que eu sorria nas fotos da ceia<br>sem esconder os dentes<br>e sem pensar duas vezes.", 35, 450)+'<div class="em" style="right:100px;top:790px;font-size:70px;z-index:6;transform:rotate(10deg)">🤎</div>'))
slides.append(slide(3, carta(370), carta_txt("<b>Quero uma limpeza<br>em dia.</b>", 62, 470)+'<div class="em" style="left:90px;top:300px;font-size:80px;transform:rotate(-12deg)">✨</div>'))
slides.append(slide(4, carta(370), carta_txt("<b>Quero uma avaliação sem julgamento,</b><br>sem sermão e sem susto.", 41, 470)+'<div class="em" style="right:90px;top:330px;font-size:78px;transform:rotate(10deg)">⭐</div>'))
slides.append(slide(5, carta(370), carta_txt("Quero <b>aquele tratamento</b><br>que eu venho adiando<br>o ano inteiro.", 42, 470)+'<div class="em" style="left:100px;top:880px;font-size:76px;transform:rotate(-10deg)">🤎</div>'))
slides.append(slide(6, carta(370), carta_txt("Este ano não quero<br>mais coisas materiais.<br><b>Quero cuidar de mim.</b>", 46, 460)+'<div class="em" style="right:100px;top:300px;font-size:84px;transform:rotate(12deg)">✨</div>'))

html = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Carrossel – Querido Papai Noel</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Yellowtail&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:'Poppins',sans-serif;display:flex;flex-direction:column;gap:40px;align-items:center;padding:40px}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden}
.slide>svg{position:absolute;left:0;top:0}
.head{position:absolute;top:72px;left:0;right:0;text-align:center;font-size:28px;font-weight:600;color:#5a4337;letter-spacing:-.01em;z-index:5}
#s1 .head{color:#f1e4d9}
.em{font-family:'Noto Color Emoji';position:absolute;line-height:1;z-index:6;filter:drop-shadow(0 6px 10px rgba(60,40,20,.28))}
.cv{position:absolute;left:0;right:0;top:520px;text-align:center;color:#f7efe8;z-index:4}
.q{font-size:50px;font-weight:300;letter-spacing:.08em}
.pn{font-size:150px;font-weight:800;line-height:.92;letter-spacing:-.06em;margin-top:10px}
.ar{margin-top:44px}
.letter{position:absolute;left:250px;width:580px;text-align:center;color:#4a342a;z-index:3}
.to{font-family:'Yellowtail';font-size:68px;color:#7a4a37;line-height:1;margin-bottom:22px}
.body{line-height:1.22;letter-spacing:-.025em;font-weight:400}
.body b{font-weight:600}
</style></head><body>
""" + "\n".join(slides) + "\n</body></html>"
open('natal.html','w').write(html)
