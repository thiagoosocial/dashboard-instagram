"""
Carrossel Muse (Meta) — design TWITTER do Leno (Montserrat, post de texto + imagem).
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
        box = f'<div class="ph" style="background-image:url(file://{photo})"></div>{shade}{visual}'
    else:
        box = f'<div class="slot"><span>{label}</span></div>{visual}'
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE}.txt{{font-size:{size}px}}</style></head><body><div class="slide">
<div class="head"><div class="av"></div><div class="who"><div class="nm">Reinaldo Heleno {BADGE}</div><div class="hd">@reinaldoheleno</div></div></div>
<div class="txt">{text}</div><div class="img{" lt" if (light and os.path.exists(photo)) else ""}">{box}</div></div></body></html>"""
    return html


CREDIT = {n: "" for n in range(1, 9)}
LIGHT = {2, 4}
NOIMG = {5, 7, 8}
BIG = {5: 40, 7: 44, 8: 58}
src = lambda t: f'<div class="src">Fonte: {t}</div>'
S = []
S.append((44, "<b>A Meta lançou no Brasil um agente de IA que executa tarefas por você, 24 horas por dia.</b>" + G +
          "Conheça o Muse, a IA da Meta que funciona dentro do WhatsApp e do Instagram." + G +
          '<div style="font-size:.6em;color:#6b6b6b">Arrasta pro lado →</div>',
          fig(("n", "24 h", "por dia, executando por você", 64), ("ar",), ("n", "Muse", "a IA da Meta no WhatsApp e no Instagram", 56, True)), ""))
S.append((38, "<b>Um chatbot responde. Um agente executa.</b>" + G +
          "Você diz o objetivo. O Muse monta o plano, abre o navegador, preenche formulários, compara preços e volta para pedir sua aprovação antes de comprar ou enviar um e-mail." + src("Meta"),
          "", ""))
S.append((29, "O <b>Muse chegou ao Brasil em 3 de dezembro</b>, em português, para maiores de 18 anos. Funciona pelo WhatsApp, pelos apps de Android e iOS e pelo site muse.ai." + G +
          "Estreia com <b>mais de 20 parceiros</b> nas áreas de compras, viagens, beleza, automóveis e entretenimento, liberados aos poucos. O uso é <b>gratuito</b> para a maioria das tarefas do dia a dia, com planos pagos para quem precisa de mais." + src("Meta Brasil e Exame"),
          fig(("n", "3 dez", "chegada ao Brasil, em português", 54), ("n", "20+", "parceiros na estreia", 54, True)), ""))
S.append((33, "Você escolhe quais apps e serviços o Muse acessa e <b>pode desconectar quando quiser</b>. A Meta diz que o agente <b>não vê senhas nem dados de cartão</b> e exige aprovação explícita antes de fechar compras ou reservas." + G +
          "<b>Um ponto de atenção:</b> por padrão, as conversas ajudam a treinar a IA da Meta. Dá para desativar nas configurações." + src("Meta e imprensa"),
          "", ""))
S.append((40, "Quem lidera empresa sempre teve alguém para resolver o operacional: <b>assessor, secretária, time</b>. O dono de negócio pequeno fazia tudo isso sozinho, de madrugada." + G +
          "Fornecedor para cobrar, orçamento para pedir, planilha para fechar. Em qualquer empresa, <b>o recurso mais escasso de quem lidera é atenção</b>, e esse tipo de tarefa consome a semana sem fazer o negócio crescer. <b>É exatamente o que um agente absorve.</b>",
          "", ""))
S.append((27, "<b>O que quase ninguém está percebendo:</b> a Meta não lançou só um assistente. Colocou um agente <b>dentro do WhatsApp</b>, onde o brasileiro já passa o dia, ligado a parceiros de compras, viagens e serviços." + G +
          "Quando o agente compara, escolhe e compra, <b>a disputa deixa de ser pelo clique e passa a ser pela recomendação</b>. Quem tem a confiança da audiência e do agente leva a venda. Para mídia e creators, <b>confiança vira um ativo ainda mais raro</b>.",
          fig(("n", "Clique", "a disputa de ontem", 46), ("ar",), ("n", "Recomendação", "a disputa de agora", 46, True)), ""))
S.append((44, "A IA vai transformar e eliminar funções, isso é inegável. <b>Mas também reduz o custo de empreender e de operar.</b>" + G +
          "Quem aprender a delegar para agentes agora ganha uma vantagem difícil de alcançar. <b>Tecnologia nova favorece quem a usa primeiro, não quem a comenta depois.</b>",
          "", ""))
S.append((58, "<b>Quem na sua vida vive afogado no operacional e precisa de um Muse?</b>" + G +
          "Compartilhe este conteúdo com essa pessoa.", "", ""))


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
