HANDLE='@cisosodonto'
OR='#e8590c'; DK='#c2410c'; CREAM='#fff1dc'; HI='#ffe2ae'
css=f'''
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#222;width:1080px}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;margin-bottom:20px;font-family:'Inter Tight',sans-serif}}
.bg{{position:absolute;inset:0;width:1080px;height:1350px}}
.cal{{position:absolute;left:0;top:0;width:1280px;height:1600px;transform:scale(.84375);transform-origin:0 0}}
.cal img.b{{position:absolute;inset:0;width:1280px;height:1600px}}
.ttl{{position:absolute;left:90px;width:1000px;top:622px;text-align:center;font:800 58px/1 'Inter Tight';letter-spacing:-.045em;color:{DK};transform:rotate(-3deg)}}
.sub{{position:absolute;left:130px;width:900px;top:690px;text-align:center;font:400 31px/1 'Nothing You Could Do',cursive;color:{DK};transform:rotate(-4deg)}}
.st{{position:absolute;left:518px;width:470px;height:409px;display:flex;align-items:center;justify-content:center;font:400 41px/1.12 'Inter Tight';letter-spacing:-.025em;color:{CREAM};text-align:center}}
.st b{{font-weight:700;color:{HI}}}
.bt{{position:absolute;left:140px;width:1000px;text-align:center;font:500 48px/1.08 'Inter Tight';letter-spacing:-.04em;color:{DK}}}
.bt u{{text-decoration-thickness:3px;text-underline-offset:5px}}
.hd{{position:absolute;left:0;width:1280px;top:1478px;text-align:center;font:600 28px 'Inter Tight';letter-spacing:.14em;color:{DK}}}
.tape{{position:absolute;left:955px;top:985px;width:125px;height:50px;background:rgba(245,232,200,.92);transform:rotate(-14deg);box-shadow:0 2px 4px rgba(0,0,0,.18)}}
.stk{{position:absolute;left:870px;top:975px;width:310px;height:355px}}
/* photo slides */
.tx{{position:absolute;color:{OR}}}
.box{{position:absolute;background:{OR};color:{CREAM};text-align:center;font:400 52px/1.12 'Inter Tight';letter-spacing:-.03em;display:flex;align-items:center;justify-content:center}}
.box b{{font-weight:700;color:{HI}}}
'''
def cal(n,title,sub,stamp,bottom,top_st,top_bt,sticker=False):
    st=f'<div class="st" style="top:761px"><div>{stamp}</div></div>'
    stk='<img class="stk" src="img/sticker.png"><div class="tape"></div>' if sticker else ''
    return f'''<section class="s" id="s{n}"><div class="cal"><img class="b" src="img/cal_final.png"><div class="ttl">{title}</div><div class="sub">{sub}</div>{st}{stk}<div class="bt" style="top:{top_bt}px">{bottom}</div><div class="hd">{HANDLE}</div></div></section>'''
cover=f'''<section class="s" id="s1"><img class="bg" src="img/bg_cover.png">
<div class="tx" style="left:160px;top:176px;font:italic 600 168px/1 'Cormorant Garamond',serif;letter-spacing:-.03em">Cronograma</div>
<div class="tx" style="left:205px;top:340px;font:400 70px/1 'Inter Tight';letter-spacing:-.04em">para começar <b style="font-weight:800">2027</b></div>
<div class="tx" style="left:168px;top:420px;font:400 70px/1 'Inter Tight';letter-spacing:-.04em">com o <b style="font-weight:800;text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:8px">sorriso dos sonhos</b></div>
<div class="box" style="left:142px;top:1176px;width:796px;height:98px"><div>Comece 2027 com <b>sorriso novo.</b></div></div></section>'''
final=f'''<section class="s" id="s5"><img class="bg" src="img/bg_final.png">
<div class="tx" style="left:0;width:1080px;top:286px;text-align:center;color:#3a1a08;font:800 60px/1.1 'Inter Tight';letter-spacing:-.04em">O sorriso que você deseja<br>começa com uma decisão.</div>
<div class="tx" style="left:0;width:1080px;top:424px;text-align:center;color:{DK};font:300 56px/1.13 'Inter Tight';letter-spacing:-.035em">Planeje seu tratamento agora e dê<br>o primeiro passo para um <b style="font-weight:800;color:#3a1a08">2027</b><br><b style="font-weight:800;text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:8px">cheio de sorrisos!</b></div>
<div class="box" style="left:142px;top:1080px;width:796px;height:154px;font-size:47px"><div>Quer começar 2027 com um sorriso<br>novo? <b>Agende sua avaliação!</b></div></div>
<div class="box" style="left:420px;top:1262px;width:240px;height:44px;font:600 24px 'Inter Tight';letter-spacing:.1em;border-radius:22px">{HANDLE}</div></section>'''
s2=cal(2,'Consulta odontológica','Avaliação + planejamento personalizado','Antes de definir qualquer procedimento, <b>é preciso entender suas queixas e avaliar a saúde do seu sorriso.</b>',
 'É nessa consulta que organizamos as prioridades<br>e criamos um <u>planejamento pensado para você.</u>',870-60,1300)
s3=cal(3,'Início do tratamento','Limpeza + restaurações + tratamentos necessários','Se houver <b>tártaro, cáries, necessidade de restaurações, dor</b> ou algum incômodo, esses cuidados entram no planejamento.',
 'A ordem de cada procedimento é definida de<br>acordo com as <u>necessidades do seu sorriso.</u>',870-40,1272)
s4=cal(4,'A transformação final','Clareamento dentário + sorriso mais branco','Com a saúde do sorriso em dia, o clareamento entra para deixá-lo <b>ainda mais branco e iluminado.</b>',
 'Esse é o momento de chegar nas festas<br>de fim de ano com <u>o sorriso branquinho.</u>',870-40,1330,True)
html=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600;700;800&family=Cormorant+Garamond:ital,wght@1,600&family=Nothing+You+Could+Do&display=swap" rel="stylesheet"><style>{css.replace("top:{};","")}</style></head><body>{cover}{s2}{s3}{s4}{final}</body></html>'''
open('cronograma.html','w').write(html)
