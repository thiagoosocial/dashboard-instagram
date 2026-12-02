"""
Carrossel "YouTube paga quem posta Shorts" — design CRIATIVO do Leno (caderno: polaroides, anotações à mão, marca-texto neon).
Fotos: Neal Mohan (Wikimedia Commons, CC BY-SA 4.0, Andrew Federman), player de Shorts (domínio público),
recortes do post de referência (prints do convite e card do blog do YouTube).
Uso: python3 build.py -> out/slide-XX.png (1080x1350) e out/carrossel.pdf
"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
A = f"file://{HERE}/assets/"
R = f"file://{HERE}/assets/refs/"
F = f"file://{HERE}/fonts/"

NAME, HANDLE = "Reinaldo Heleno", "@reinaldoheleno"
NAVY, BLUE, PURPLE, NEON, SKY, PAPER = "#142544", "#3157F7", "#8140FA", "#E2FC51", "#79AAF7", "#F2EEE5"
TOTAL = 8

NOISE = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='3' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .2  0 0 0 .6 0'/></filter>"
         "<rect width='300' height='300' filter='url(%23n)'/></svg>")

ff = lambda fam, w, f: f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('{F}{f}.woff2') format('woff2');}}"
fonts = (ff("Brico", 700, "bricolage-grotesque-latin-700-normal") + ff("Brico", 800, "bricolage-grotesque-latin-800-normal")
         + ff("Hand", 600, "caveat-latin-600-normal") + ff("Hand", 700, "caveat-latin-700-normal")
         + "".join(ff("DM Sans", w, f"dm-sans-latin-{w}-normal") for w in (400, 500, 700)))

CSS = fonts + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;background:#000}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'DM Sans',sans-serif;
  display:flex;flex-direction:column;padding:56px 66px 50px}}
.paper{{background:{PAPER};color:{NAVY}}}
.dark{{background:radial-gradient(80% 50% at 100% 0%,#1d2c5e 0%,rgba(20,37,68,0) 70%),#0c1222;color:#fff}}
.grain{{position:absolute;inset:0;background:url("{NOISE}");pointer-events:none;z-index:20}}
.paper .grain{{opacity:.16;mix-blend-mode:multiply}} .dark .grain{{opacity:.07;mix-blend-mode:screen}}
.hdr{{position:relative;z-index:6;display:flex;align-items:center;justify-content:space-between;flex:none;height:60px}}
.hh{{font-family:'Brico';font-weight:700;font-size:29px;letter-spacing:-.015em}}
.main.spread{{justify-content:space-between;padding-bottom:78px}}
.who{{display:flex;align-items:center;gap:18px}}
.av{{width:84px;height:84px;border-radius:50%;background:url('{A}avatar.png') center/cover;border:4px solid {NEON};box-shadow:0 6px 18px rgba(0,0,0,.25)}}
.paper .av{{border-color:{NAVY}}}
.nm{{font-family:'Brico';font-weight:800;font-size:30px;letter-spacing:-.02em;line-height:1.1;display:flex;align-items:center;gap:8px}}
.hd{{font-family:'Hand';font-weight:600;font-size:34px;line-height:1;opacity:.75;margin-top:2px}}
.pg{{font-family:'Brico';font-weight:700;font-size:29px;letter-spacing:-.01em}}
.main{{position:relative;z-index:5;flex:1;display:flex;flex-direction:column;min-height:0;padding-top:26px}}
h1{{font-family:'Brico';font-weight:800;letter-spacing:-.04em;line-height:1.1}}
.hl{{color:{NAVY};background:linear-gradient(103deg,rgba(226,252,81,0) 0,{NEON} 2.5%,{NEON} 97%,rgba(226,252,81,0) 100%);
  padding:.02em .14em .06em;border-radius:.3em .12em .34em .14em/.22em .32em .14em .3em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.body{{font-size:30px;line-height:1.42;font-weight:400}}
.body b{{font-weight:700}} .body p+p{{margin-top:.6em}}
.dark .body{{color:rgba(255,255,255,.9)}} .paper .body{{color:#2b3550}}
.hand{{font-family:'Hand';font-weight:700;line-height:1.02;letter-spacing:.005em}}
.dark .hand.k{{color:{NEON}}} .paper .hand.k{{color:{PURPLE}}}
.src{{font-size:21px;margin-top:14px;opacity:.55}}
.next{{position:absolute;right:70px;bottom:44px;z-index:7;display:flex;align-items:center;gap:6px;font-family:'Hand';font-weight:700;font-size:46px}}
.dark .next{{color:{NEON}}} .paper .next{{color:{PURPLE}}}
.pola{{position:absolute;background:#fff;padding:18px 18px 72px;box-shadow:0 22px 40px rgba(0,0,0,.28),0 2px 6px rgba(0,0,0,.2);z-index:4}}
.pola .ph{{width:100%;height:100%;background-size:cover;background-position:center}}
.pola .cap{{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-family:'Hand';font-weight:700;font-size:42px;color:{NAVY}}}
.tape{{position:absolute;width:150px;height:46px;background:rgba(235,225,190,.82);box-shadow:0 2px 6px rgba(0,0,0,.18);z-index:8;
  clip-path:polygon(2% 0,98% 6%,100% 94%,0 100%)}}
.sticky{{position:absolute;background:{NEON};color:{NAVY};padding:20px 22px 22px;box-shadow:0 14px 26px rgba(0,0,0,.22);z-index:5}}
.sticky .n{{font-family:'Brico';font-weight:800;font-size:60px;letter-spacing:-.04em;line-height:1}}
.sticky .t{{font-family:'Hand';font-weight:700;font-size:32px;line-height:1.05;margin-top:6px}}
"""

BADGE = ('<svg width="26" height="26" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#1d9bf0"/>'
         '<path d="M7 12.5l3.2 3.2L17 8.8" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


# ---------------------------------------------------------------- rabiscos (SVG)
def scribble_circle(w, h, color, sw=6, style=""):
    return (f'<svg style="position:absolute;pointer-events:none;overflow:visible;{style}" width="{w}" height="{h}" viewBox="0 0 220 100" preserveAspectRatio="none">'
            f'<path d="M30 20 C 80 -4, 190 2, 208 40 C 224 78, 130 100, 62 92 C 8 86, -6 50, 26 26 C 40 14, 70 8, 96 8" '
            f'fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>')


def underline(w, color, sw=6, style=""):
    return (f'<svg style="position:absolute;pointer-events:none;overflow:visible;{style}" width="{w}" height="18" viewBox="0 0 300 18" preserveAspectRatio="none">'
            f'<path d="M3 11 C 50 3, 90 15, 140 8 S 230 4, 297 9" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>')


def arrow(color, w=150, h=90, flip=False, rot=0, style=""):
    tr = f"transform:rotate({rot}deg) scaleX({-1 if flip else 1});"
    return (f'<svg style="position:absolute;pointer-events:none;overflow:visible;{tr}{style}" width="{w}" height="{h}" viewBox="0 0 170 100">'
            f'<path d="M6 80 C 30 20, 90 4, 150 46 M126 24 L152 48 L120 60" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def next_arrow(txt="arrasta"):
    return (f'<div class="next"><span>{txt}</span><svg width="86" height="40" viewBox="0 0 86 40"><path d="M4 22 C 24 12, 44 30, 78 18 M62 6 L80 18 L64 32" '
            f'fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


def hdr(n, avatar=True):
    return (f'<div class="hdr"><div class="hh">{HANDLE}</div><div class="pg">{n:02d}/{TOTAL:02d}</div></div>')


def mini_av(size=84, ring=None):
    ring = ring or NEON
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:url({A}avatar.png) center/cover;'
            f'border:4px solid {ring};box-shadow:0 6px 18px rgba(0,0,0,.28);flex:none"></div>')


def page(n, inner, cls="paper", nxt="arrasta", avatar=True, extra="", spread=False):
    nx = next_arrow(nxt) if nxt else ""
    sp = " spread" if spread else ""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="slide {cls}">{extra}{hdr(n, avatar)}<div class="main{sp}">{inner}</div>{nx}<div class="grain"></div></div></body></html>')


def pola(img, x, y, w, h, rot, cap="", pos="center", tape_rot=-4):
    capd = f'<div class="cap">{cap}</div>' if cap else ""
    pad = 72 if cap else 18
    return (f'<div class="pola" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);padding-bottom:{pad}px">'
            f'<div class="ph" style="background-image:url({R}{img}.png);background-position:{pos}"></div>{capd}'
            f'<div class="tape" style="left:{w/2-75}px;top:-26px;transform:rotate({tape_rot}deg)"></div></div>')



def make_cover_bg():
    """Retrato do Neal Mohan menor (rosto inteiro entre título e texto), com o próprio fundo desfocado preenchendo a tela."""
    from PIL import Image, ImageFilter, ImageEnhance
    import numpy as np
    src = Image.open(f"{HERE}/assets/refs/neal_full.jpg").convert("RGB")
    s = max(1080 / src.width, 1350 / src.height)
    bg = src.resize((int(src.width * s) + 2, int(src.height * s) + 2), Image.LANCZOS)
    bg = bg.crop((0, 0, 1080, 1350)).filter(ImageFilter.GaussianBlur(46))
    bg = ImageEnhance.Brightness(bg).enhance(.62)
    fw = 760; fh = int(src.height * fw / src.width)
    fg = src.resize((fw, fh), Image.LANCZOS)
    mask = np.full((fh, fw), 255, dtype="float")
    f = 110
    ramp = np.linspace(0, 1, f)
    mask[:, :f] *= ramp[None, :]; mask[:, -f:] *= ramp[::-1][None, :]
    mask[:f, :] *= ramp[:, None]
    out = bg.copy(); x, y = (1080 - fw) // 2, 468 - int(fh * .04)
    out.paste(fg, (x, y), Image.fromarray(mask.astype("uint8")))
    out.save(f"{HERE}/assets/refs/cover_bg.png")


def card_img(name, w, rot, tape=True, tape_left=None, extra=""):
    t = f'<div class="tape" style="left:{tape_left if tape_left is not None else w/2-75}px;top:-26px;transform:rotate(-3deg)"></div>' if tape else ""
    return (f'<div style="position:relative;width:{w}px;transform:rotate({rot}deg);{extra}">'
            f'<img src="{R}{name}.png" style="display:block;width:100%;border-radius:10px;box-shadow:0 22px 40px rgba(0,0,0,.3)">{t}</div>')


def s1():
    make_cover_bg()
    yt = (f'<div style="position:absolute;left:0;right:0;top:42px;display:flex;justify-content:center;align-items:center;gap:12px;z-index:7">'
          f'<svg width="86" height="60" viewBox="0 0 86 60"><rect width="86" height="60" rx="16" fill="#ff0000"/><path d="M34 16l26 14-26 14z" fill="#fff"/></svg>'
          f'<div style="font-family:Brico;font-weight:800;font-size:56px;letter-spacing:-.05em;color:#fff">YouTube</div></div>')
    layers = (f'<div style="position:absolute;inset:0;background:url({R}cover_bg.png) center/cover"></div>'
              f'<div style="position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(to bottom,rgba(9,13,26,.66) 0,rgba(9,13,26,.34) 340px,rgba(9,13,26,0) 560px)"></div>'
              f'<div style="position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(to top,rgba(9,13,26,.97) 0,rgba(9,13,26,.86) 250px,rgba(9,13,26,0) 560px)"></div>' + yt
              + '<div style="position:absolute;right:14px;top:620px;z-index:7;transform:rotate(90deg);transform-origin:right top;font-size:14px;color:rgba(255,255,255,.6);white-space:nowrap">Foto: Andrew Federman / CC BY-SA 4.0</div>')
    ic = 'fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    player = f"""<div style="position:absolute;left:44px;right:44px;bottom:34px;z-index:7;color:#fff">
        <div style="position:relative;height:5px;background:rgba(255,255,255,.35);border-radius:3px"><div style="width:11%;height:5px;background:#ff2d2d;border-radius:3px"></div>
          <div style="position:absolute;left:11%;top:-6px;width:16px;height:16px;border-radius:50%;background:#ff2d2d"></div></div>
        <div style="display:flex;align-items:center;gap:26px;margin-top:22px;font-size:23px;font-weight:500">
          <svg width="28" height="28" viewBox="0 0 28 28"><path d="M6 3l19 11-19 11z" fill="#fff"/></svg>
          <svg width="28" height="28" viewBox="0 0 28 28"><path d="M4 4l15 10-15 10z M23 4v20" fill="#fff" stroke="#fff" stroke-width="3"/></svg>
          <svg width="30" height="28" viewBox="0 0 30 28"><path d="M3 10h6l8-6v20l-8-6H3z" fill="#fff"/><path d="M21 9c3 3 3 7 0 10" {ic}/></svg>
          <span>0:20 / 4:56 • Intro</span><span style="flex:1"></span>
          <svg width="30" height="28" viewBox="0 0 30 28"><rect x="3" y="4" width="24" height="20" rx="4" {ic}/><path d="M8 13h6M17 13h5M8 18h4M15 18h7" {ic}/></svg>
          <svg width="28" height="28" viewBox="0 0 28 28"><circle cx="14" cy="14" r="5" {ic}/><circle cx="14" cy="14" r="10" {ic} stroke-dasharray="4 3.4"/></svg>
          <svg width="30" height="28" viewBox="0 0 30 28"><rect x="3" y="5" width="24" height="18" rx="3" {ic}/><rect x="14" y="13" width="10" height="7" rx="1" fill="#fff"/></svg>
          <svg width="28" height="28" viewBox="0 0 28 28"><path d="M4 10V4h6M18 4h6v6M24 18v6h-6M10 24H4v-6" {ic}/></svg></div></div>"""
    bottom = f"""<div style="position:absolute;left:66px;right:66px;bottom:128px;z-index:7;color:#fff">
        <div style="font-size:33px;line-height:1.36;font-weight:400;color:rgba(255,255,255,.94)">O bônus está em teste em <b>seis países</b>, e o <b>Brasil é um deles</b>.</div>
        <div class="hand" style="font-size:60px;color:{NEON};text-align:right;margin-top:14px">Arrasta pro lado →</div></div>"""
    inner = f"""<h1 style="font-size:82px;text-align:center;margin-top:46px;line-height:1.1;white-space:nowrap">O YOUTUBE COMEÇOU<br><span class="hl">A PAGAR</span> QUEM POSTA<br>SHORTS TODO MÊS.</h1>"""
    return page(1, inner, "dark", nxt="", extra=layers + bottom + player)


def s2():
    inner = f"""<div class="pola" style="left:650px;top:30px;width:350px;height:640px;transform:rotate(3.5deg);padding-bottom:18px">
        <div class="ph" style="background-image:url({R}shorts_player.png)"></div><div class="tape" style="left:100px;top:-26px;transform:rotate(3deg)"></div></div>
      <div style="width:560px"><h1 style="font-size:64px">O convite só chega para canais <span class="hl">já monetizados</span>, do Programa de Parcerias.</h1>
        <div class="body" style="margin-top:30px;font-size:30px"><p>Não existe formulário nem candidatura: o YouTube <b>escolhe e avisa</b> por e-mail ou no YouTube Studio. Os critérios de escolha não são públicos.</p></div></div>
      <div><div class="hand k" style="font-size:56px;position:relative">Ou seja, quem recebe é quem já provou que entrega.{underline(560,PURPLE,7,'left:0;bottom:-26px')}</div>
        <div class="body" style="margin-top:44px;font-size:34px">E esse é justamente o perfil de canal que a <b>One Big Media</b> atende.</div>
        <div class="src">Fonte: YouTube, via Tubefilter e Music Ally</div></div>"""
    return page(2, inner, "paper", spread=True)


def s3():
    inner = f"""<h1 style="font-size:66px">O programa foi lançado em <span class="hl">meados de outubro</span>, e as metas e os valores variam por convite.</h1>
      <div style="position:relative;height:470px;margin:14px 0 0 -6px">
        <div class="pola" style="left:0;top:14px;width:340px;height:450px;transform:rotate(-3.5deg);padding-bottom:18px"><div class="ph" style="background-image:url({R}invite_app.png);background-size:cover"></div><div class="tape" style="left:95px;top:-26px;transform:rotate(-4deg)"></div></div>
        <div class="pola" style="left:360px;top:44px;width:580px;height:420px;transform:rotate(3deg);padding-bottom:18px"><div class="ph" style="background-image:url({R}invite_mail.png);background-size:cover"></div><div class="tape" style="left:215px;top:-26px;transform:rotate(2deg)"></div></div></div>
      <div class="body" style="font-size:29px;line-height:1.4"><p>Convites compartilhados por criadores mostram <b>16 Shorts por mês</b>, com <b>US$ 300 de pagamento mínimo e até US$ 2.000</b>, ou <b>12 Shorts por mês</b>, com até US$ 1.000.</p>
        <p>Nos convites divulgados, o programa vai de <b>novembro a janeiro</b>. O bônus extra por visualizações engajadas <b>não é garantido</b>.</p></div>
      <div><div class="src">Fonte: NetInfluencer e Upstream</div></div>"""
    return page(3, inner, "dark", spread=True)


def s4():
    inner = f"""<h1 style="font-size:66px">O YouTube não explicou a escolha. Mas o <span class="hl">calendário ajuda</span> a ler o movimento.</h1>
      <div style="margin:6px 0 0 12px">{card_img('blog_card', 900, -1.5, True, 380)}</div>
      <div class="body" style="font-size:28px;line-height:1.4"><p>A partir de <b>1º de fevereiro de 2027</b>, canais novos precisarão de <b>8.000 horas ou 20 milhões de views de Shorts</b>, o dobro de hoje. E todo canal do programa precisará de <b>10 milhões de views qualificadas de Shorts em 90 dias</b> para dividir a receita de Shorts.</p>
        <p>Quem já bate a régua atual pode pedir entrada <b>antes de 1º de fevereiro</b>. Pedidos feitos a partir dessa data seguem a régua nova.</p></div>
      <div class="src" style="margin-top:0">Fonte: YouTube Official Blog, 10/08/2026</div>"""
    return page(4, inner, "paper", spread=True)


def s5():
    st = lambda mes, txt, x, rot, w=620: (f'<div class="sticky" style="position:relative;margin-left:{x}px;width:{w}px;transform:rotate({rot}deg)"><div class="n" style="font-size:54px">{mes}</div><div class="t" style="font-size:36px">{txt}</div></div>')
    ar = lambda x, rot=0: f'<svg width="120" height="70" viewBox="0 0 170 100" style="margin-left:{x}px;transform:rotate({rot}deg);overflow:visible"><path d="M10 10 C 30 60, 90 80, 140 70 M118 50 L142 70 L112 88" fill="none" stroke="{NEON}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    inner = f"""<div style="display:flex;flex-direction:column;gap:6px">
        {st('Setembro','lançou os Shorts em temporadas e episódios',0,-1.5)}{ar(300)}
        {st('Outubro','passou a priorizar Shorts originais sobre reuploads e começou o bônus por constância',300,1.5,680)}{ar(560)}
        {st('Fevereiro','a régua sobe',120,-1,520)}</div>
      <div><h1 style="font-size:60px">O incentivo está sendo desenhado na mesma direção: <span class="hl">rotina, originalidade e formato recorrente.</span></h1></div>"""
    return page(5, inner, "dark", spread=True)


def s6():
    inner = f"""<div style="display:flex;align-items:flex-start;gap:26px;margin-top:2px">
        <div style="width:150px;height:150px;border-radius:50%;background:url({A}avatar.png) center/cover;border:5px solid {NAVY};flex:none;margin-top:60px"></div>
        <div style="position:relative;background:{NAVY};color:#fff;border-radius:46px 46px 46px 10px;padding:34px 40px 40px;box-shadow:0 20px 40px rgba(20,37,68,.25)">
          <h1 style="font-size:70px">Quem desenha o incentivo mostra onde quer <span class="hl">oferta.</span></h1></div></div>
      <div class="body" style="font-size:33px;line-height:1.42"><p>O YouTube quer <b>volume previsível de conteúdo original</b>, vindo de canais que já provaram entrega.</p>
        <p>Para canal grande, o bônus é pequeno. O que pesa é o recado:</p></div>
      <div class="hand k" style="font-size:78px;position:relative;line-height:1">Constância virou critério de receita.{underline(780,PURPLE,8,'left:0;bottom:-30px')}</div>
      <div class="body" style="font-size:30px;opacity:.85">E é um piloto, então metas, valores e prazos podem mudar.</div>"""
    return page(6, inner, "paper", avatar=False, spread=True)


def s7():
    phone = lambda rot, op=1: (f'<div style="width:96px;height:168px;border-radius:16px;background:linear-gradient(160deg,{NEON},#a8c24a);transform:rotate({rot}deg);box-shadow:0 12px 22px rgba(0,0,0,.35);opacity:{op};position:relative"><div style="position:absolute;left:34px;top:62px;width:0;height:0;border-left:30px solid {NAVY};border-top:22px solid transparent;border-bottom:22px solid transparent"></div></div>')
    big = f'<div style="width:190px;height:150px;border-radius:18px;background:#fff;box-shadow:0 14px 26px rgba(0,0,0,.35);position:relative;flex:none"><div style="position:absolute;left:72px;top:46px;border-left:48px solid {NAVY};border-top:29px solid transparent;border-bottom:29px solid transparent"></div></div>'
    arrow_ = f'<svg width="80" height="40" viewBox="0 0 80 40" style="flex:none"><path d="M4 20 C 24 10, 44 30, 74 18 M58 6 L76 18 L60 32" fill="none" stroke="{NEON}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    cal = f'<div style="width:170px;border-radius:14px;background:#fff;color:{NAVY};padding:12px 12px 14px;box-shadow:0 14px 26px rgba(0,0,0,.35);flex:none"><div class="hand" style="font-size:34px;line-height:1">calendário</div><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:10px">{"".join(f"<i style=\"height:14px;border-radius:3px;background:{NEON if i%3==0 else '#d9dce6'}\"></i>" for i in range(15))}</div></div>'
    inner = f"""<h1 style="font-size:84px">Constância em escala é <span class="hl">operação, não esforço.</span></h1>
      <div style="display:flex;align-items:center;gap:18px;justify-content:space-between;margin-top:6px">{big}{arrow_}<div style="display:flex;gap:10px;align-items:center">{phone(-6)}{phone(2)}{phone(-3)}{phone(5,.85)}</div></div>
      <div style="display:flex;gap:18px;align-items:center;justify-content:space-between;margin-top:-10px"><div class="hand k" style="font-size:42px;width:190px;text-align:center">1 conteúdo longo</div><div style="width:80px"></div><div class="hand k" style="font-size:42px;width:420px;text-align:center">vários cortes, no mesmo padrão</div></div>
      <div class="body" style="font-size:33px;line-height:1.42"><p>Um conteúdo longo vira vários cortes, no mesmo padrão, <b>com calendário fixo e dados para saber o que repetir</b>.</p></div>
      <div class="hand k" style="font-size:52px;position:relative;line-height:1.1">Canal que depende de uma pessoa gravando mais não escala. Canal com processo, sim.{underline(330,NEON,7,'left:330px;bottom:-20px')}</div>"""
    return page(7, inner, "dark", spread=True)


def s8():
    inner = f"""<div style="display:flex;align-items:flex-end;gap:22px">
        <div style="font-family:Brico;font-weight:800;font-size:340px;letter-spacing:-.08em;line-height:.8;color:{NEON};text-shadow:0 0 70px rgba(226,252,81,.22)">60</div>
        <h1 style="font-size:70px;padding-bottom:10px;line-height:1.12">dias para a<br>régua de<br><span class="hl">1º de fevereiro.</span></h1></div>
      <div class="body" style="font-size:33px"><p>Faltam cerca de 60 dias. A <b>One Big Media</b> acompanha cada mudança do YouTube de perto, com equipe certificada pela plataforma, e estrutura a estratégia dos canais para as novas regras.</p></div>
      <div style="position:relative;width:700px;transform:rotate(-2.5deg);margin-left:6px">
        <img src="{R}obm_profile.png" style="display:block;width:100%;border-radius:22px;border:2px solid rgba(255,255,255,.25);box-shadow:0 28px 54px rgba(0,0,0,.55)">
        <div class="tape" style="left:275px;top:-26px;transform:rotate(-2deg)"></div></div>
      <div class="hand k" style="font-size:58px;width:680px;line-height:1.05">Faça parte da nossa network. Vem com a gente.</div>
      <img src="{A}logo_white.png" style="position:absolute;right:66px;bottom:50px;height:110px;width:auto;opacity:.9;z-index:7">
      <div style="position:absolute;right:66px;bottom:176px;z-index:7">{mini_av(110)}</div>"""
    return page(8, inner, "dark", nxt="", spread=True)


SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8]


def main():
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, "_html"); os.makedirs(tmp, exist_ok=True)
    for i, fn in enumerate(SLIDES, 1):
        open(f"{tmp}/s{i:02d}.html", "w").write(fn())
    env = {**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"]).decode().strip()}
    subprocess.check_call(["node", os.path.join(HERE, "shot.js"), tmp, out], env=env)
    from PIL import Image
    ims = [Image.open(f"{out}/slide-{i:02d}.png").convert("RGB") for i in range(1, len(SLIDES) + 1)]
    ims[0].save(f"{out}/carrossel.pdf", save_all=True, append_images=ims[1:], resolution=150)


if __name__ == "__main__":
    main()
