"""
Carrossel Oscar no YouTube — design TWITTER do Leno (Montserrat, post de texto + imagem).
Fotos: coloque photos/s1.jpg ... s8.jpg (Caito Maia / Chilli Beans). Sem foto, o espaço mostra um quadro escuro
com o dado principal do slide. Com foto, o dado vira legenda sobre a imagem.
Uso: python3 build.py -> out/slide-XX.png (1080x1350) e out/carrossel.pdf
"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
F = f"file://{HERE}/fonts/"
AV = f"file://{HERE}/assets/avatar.png"
RED = "#ff2a2a"

fonts = "".join(f"@font-face{{font-family:'Montserrat';font-weight:{w};src:url('{F}montserrat-latin-{w}-normal.woff2') format('woff2');}}" for w in (400, 600, 700, 800))
BASE = fonts + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;background:#fff;font-family:'Montserrat',sans-serif;color:#000}}
.slide{{width:1080px;height:1350px;padding:112px 100px 60px 100px;display:flex;flex-direction:column}}
.head{{display:flex;align-items:center;margin-left:-15px;height:104px;flex:none}}
.av{{width:104px;height:104px;border-radius:50%;background:url('{AV}') center/cover;flex:none}}
.who{{margin-left:19px}}
.nm{{font-weight:800;font-size:28px;line-height:34px;display:flex;align-items:center;gap:6px}}
.hd{{font-weight:400;font-size:24px;line-height:30px;color:#4a4a4a;margin-top:2px}}
.txt{{margin-top:48px;font-weight:400;line-height:1.28;letter-spacing:-0.2px;flex:none}}
.txt b{{font-weight:700}} .txt p{{margin:0}} .txt .gap{{height:.9em}}
.src{{font-size:.62em;color:#6b6b6b;margin-top:.7em;line-height:1.3}}
.img{{flex:1;min-height:0;margin-top:34px;border-radius:26px;overflow:hidden;position:relative;background:#0b0b10;width:804px}}
.img .ph{{position:absolute;inset:0;background-size:cover;background-position:center}}
.img .shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 35%,rgba(0,0,0,.78) 100%)}}
.img .slot{{position:absolute;inset:0;background:radial-gradient(circle at 75% 15%,#4a0d14 0,#0b0b10 62%);display:flex;align-items:center;justify-content:center}}
.img .slot span{{position:absolute;top:18px;left:22px;font-size:17px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.35)}}
.credit{{position:absolute;top:14px;right:18px;z-index:3;font-size:15px;font-weight:600;color:rgba(255,255,255,.88);text-shadow:0 1px 4px rgba(0,0,0,.75)}}
.lt .credit{{color:rgba(0,0,0,.55);text-shadow:none}}
.img.lt{{border:2px solid #e3e3e3}}
.lt .fig{{color:#111}} .lt .fig .t{{color:rgba(0,0,0,.66)}} .lt .fig .ar{{color:rgba(0,0,0,.35)}}
.fig{{position:absolute;left:0;right:0;bottom:0;padding:22px 26px 24px;color:#fff;display:flex;align-items:flex-end;gap:18px;flex-wrap:nowrap;zoom:.9}}
.fig .n{{font-weight:800;letter-spacing:-.03em;line-height:1;white-space:nowrap}}
.fig .n.r{{color:#ff5555}} .lt .fig .n.r{{color:#e01616}}
.fig .t{{font-weight:600;font-size:19px;line-height:1.25;color:rgba(255,255,255,.88);max-width:300px}}
.fig .ar{{font-size:44px;font-weight:800;color:rgba(255,255,255,.5);line-height:1;align-self:center}}
"""
BADGE = '<svg width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#1d9bf0"/><path d="M7 12.5l3.2 3.2L17 8.8" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
G = '<div class="gap"></div>'


def fig(*parts):
    """parts: ('n','R$ 2 bi', 'legenda', red?) ou ('ar',)"""
    out = ""
    for p in parts:
        if p[0] == "ar":
            out += '<div class="ar">→</div>'
        else:
            size = p[3] if len(p) > 3 else 64
            red = " r" if (len(p) > 4 and p[4]) else ""
            out += f'<div><div class="n{red}" style="font-size:{size}px">{p[1]}</div><div class="t" style="margin-top:8px">{p[2]}</div></div>'
    return f'<div class="fig">{out}</div>'


def slide(n, text, size, visual, label):
    photo = os.path.join(HERE, "photos", f"s{n}.jpg")
    light = n in LIGHT
    if n in NOIMG:
        size = BIG[n]
        return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}.txt{{font-size:{size}px;flex:1;display:flex;flex-direction:column;justify-content:center;margin-top:0;padding-bottom:40px}}</style></head><body><div class="slide"><div class="head"><div class="av"></div><div class="who"><div class="nm">Reinaldo Heleno {BADGE}</div><div class="hd">@reinaldoheleno</div></div></div><div class="txt"><div>{text}</div></div></div></body></html>'
    if os.path.exists(photo):
        shade = "" if light else '<div class="shade"></div>'
        cr = f'<div class="credit">{CREDIT[n]}</div>' if CREDIT.get(n) else ''
        box = f'<div class="ph" style="background-image:url(file://{photo})"></div>{shade}{cr}{visual}'
    else:
        box = f'<div class="slot"><span>{label}</span></div>{visual}'
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE}.txt{{font-size:{size}px}}</style></head><body><div class="slide">
<div class="head"><div class="av"></div><div class="who"><div class="nm">Reinaldo Heleno {BADGE}</div><div class="hd">@reinaldoheleno</div></div></div>
<div class="txt">{text}</div><div class="img{" lt" if (light and os.path.exists(photo)) else ""}">{box}</div></div></body></html>"""
    return html


CREDIT = {3: "Foto: Busition / CC BY 4.0", 4: "Foto: Greg Hernandez / CC BY 2.0"}
LIGHT = set()
NOIMG = set()
BIG = {}
src = lambda t: f'<div class="src">Fonte: {t}</div>'
S = []
S.append((46, "<b>O Oscar vai sair da TV e passar no YouTube.</b>" + G + "E agora o valor do contrato é público." + G +
          '<div style="font-size:.6em;color:#6b6b6b">Arrasta pro lado →</div>',
          fig(("n", "2029 a 2033", "o Oscar, ao vivo, no YouTube", 54, True)), ""))
S.append((40, "<b style=\"font-size:1.55em;letter-spacing:-.02em\">US$ 415 milhões.</b>" + G +
          "É quanto o YouTube vai pagar pelos direitos globais do Oscar, de 2029 a 2033. Dá cerca de <b>US$ 83 milhões por ano</b>." + G +
          "O número saiu dos documentos financeiros da Academia, divulgados em 3 de dezembro de 2026." + src("Variety e The Hollywood Reporter"),
          fig(("n", "US$ 415 mi", "direitos globais, 2029 a 2033", 56, True), ("n", "~US$ 83 mi", "por ano", 46)), ""))
S.append((29.5, "O YouTube vai pagar <b>menos do que a ABC</b>. A emissora paga US$ 145 milhões em 2027 só pelos direitos nos Estados Unidos. O YouTube leva o mundo inteiro por cerca de US$ 83 milhões por ano." + G +
          "Por que a Academia aceita? Porque a audiência da cerimônia na TV <b>caiu de 55 milhões em 1998 para perto de 20 milhões</b>. Ela troca cheque por alcance global e ainda mantém os direitos de patrocínio da marca Oscar." + src("Variety e TechCrunch"),
          fig(("n", "US$ 145 mi", "ABC, só EUA, em 2027", 44), ("n", "~US$ 83 mi", "YouTube, mundo todo, por ano", 44, True)), "Foto · Dolby Theatre"))
S.append((36, "<b>Ao vivo, de graça, para o mundo inteiro.</b>" + G +
          "<b>1.</b> A cerimônia completa, com áudio e legendas em vários idiomas." + G +
          "<b>2.</b> Tudo em volta da festa: tapete vermelho, anúncio dos indicados, bastidores e o Baile dos Governadores." + G +
          "<b>3.</b> Em qualquer tela, com os anúncios vendidos pelo YouTube.",
          "", ""))
S.append((29.5, "<b>O Brasil já viu essa cena em 2026.</b>" + G +
          "A CazéTV transmitiu os <b>104 jogos da Copa de graça no YouTube</b>, e a semifinal entre Espanha e França teve pico de <b>mais de 23 milhões de espectadores simultâneos</b>, recorde mundial da plataforma." + G +
          "Segundo o YouTube, <b>mais de 90 milhões de adultos brasileiros</b> já assistem à plataforma na TV conectada." + src("YouTube"),
          fig(("n", "23 mi+", "pico simultâneo, Espanha × França", 58, True), ("n", "104", "jogos da Copa, de graça", 50)), ""))
S.append((32, "Quando o evento mais tradicional da TV muda de casa, o recado ao mercado é direto: <b>audiência, direitos e patrocínio estão migrando para a plataforma aberta</b>." + G +
          "Quem lidera um grupo de mídia precisa decidir <b>onde a sua audiência vai morar nos próximos cinco anos</b>. A pergunta deixou de ser se deve estar no YouTube. Passou a ser <b>como operar nele: com dados, audiência recorrente e receita</b>.",
          "", ""))
S.append((38, "A <b>One Big Media</b> estrutura a operação de canais e grupos de mídia no YouTube: <b>dados para decidir, estratégia de crescimento e gestão comercial</b>. Já são mais de 80 canais de grupos de mídia como parceiros." + G +
          "<b>Faça parte da nossa network. Vem com a gente.</b>",
          "", ""))


def main():
    out = os.path.join(HERE, "out"); tmp = os.path.join(out, "_html")
    os.makedirs(tmp, exist_ok=True)
    for i, (size, text, vis, label) in enumerate(S, 1):
        open(f"{tmp}/s{i:02d}.html", "w").write(slide(i, text, size, vis, label))
    env = {**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"]).decode().strip()}
    subprocess.check_call(["node", os.path.join(HERE, "shot.js"), tmp, out], env=env)
    from PIL import Image
    ims = [Image.open(f"{out}/slide-{i:02d}.png").convert("RGB") for i in range(1, len(S) + 1)]
    ims[0].save(f"{out}/carrossel.pdf", save_all=True, append_images=ims[1:], resolution=150)


if __name__ == "__main__":
    main()
