import numpy as np, subprocess, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
Image.MAX_IMAGE_PIXELS=None
W,H,FPS=720,1280,30
D=12.37
S=-0.04
os.chdir('/tmp/claude-0/w')
# ---- photos (pre-downscaled) ----
order=[1,16,11,6,13,15,3,9,14,4,12,8,7,10,5]
photos={}
for n in order:
    p=f'build/p{n}.jpg'
    if not os.path.exists(p):
        im=ImageOps.exif_transpose(Image.open(f'drive/F-{n}.jpg')); im=im.resize((4096,2304),Image.LANCZOS); im.save(p,quality=92)
    photos[n]=Image.open(p).convert('RGB')
def crop(n,cx,zoom=1.0,cy=0.5):
    im=photos[n]; ch=int(2304/zoom); cw=int(ch*9/16)
    x0=int(min(max(cx*4096-cw/2,0),4096-cw)); y0=int(min(max(cy*2304-ch/2,0),2304-ch))
    return im.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BILINEAR)
# ---- logos from client video end card ----
end=Image.open('cli/end.png').convert('RGB')
def logo(box,tint=None):
    c=end.crop(box); a=np.asarray(c).astype(float)
    bg=np.array([34,38,76.]); d=np.abs(a-bg).max(2); al=np.clip((d-25)/90,0,1)
    rgb=np.clip(a,0,255).astype(np.uint8)
    out=np.dstack([rgb,(al*255).astype(np.uint8)]); return Image.fromarray(out,'RGBA')
walk=logo((170,350,545,490)); fbr=logo((165,795,305,900))
def fit(im,w): return im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
walk=fit(walk,150); fbr=fit(fbr,70)
# ---- audio onsets ----
onsets=[6.34]
t=6.34
notes=[x-S for x in [6.34,6.49,6.65,6.82,6.98,7.14,7.30,7.45,7.62,7.78,7.94,8.09,8.25,8.42,8.58,8.74,8.89,9.06,9.22,9.38,9.54,9.69,9.86,10.02,10.18,10.33,10.50,10.66,10.82,10.98,11.13,11.30,11.46,11.62,11.77,11.94,12.10,12.26]]
letters=[('H',0.0),('O',1.10),('M',2.42),('E',3.87)]
# shot list: (photo, cx, zoom, cy)
seq=[]
random.seed(4)
cx_opts=[0.2,0.5,0.8,0.35,0.65]
k=0
for i in range(len(notes)):
    n=order[i%len(order)]; cx=cx_opts[(i//len(order)*2+i)%5]; seq.append((n,cx,1.0,0.5))
# ---- brick/hands ----
hands=None
hands=ImageOps.fit(Image.open('hands_src.webp').convert('RGB'),(W,H),Image.LANCZOS)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',58)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
CX0,CX1,CY0,CY1=217,506,609,712   # center cell
def center_cell():
    return hands.crop((CX0,CY0,CX1,CY1))
cell=center_cell()
bgbase=crop(1,0.3,1.0)

FD='/usr/share/fonts/opentype/inter/'
f_big=ImageFont.truetype(FD+'Inter-ExtraBold.otf',118)
f_sub=ImageFont.truetype(FD+'Inter-SemiBold.otf',44)
f_tag=ImageFont.truetype(FD+'Inter-Bold.otf',40)
PINK=(232,60,255)
def shadowed(draw_fn,size=(W,H),blur=6,op=140):
    lay=Image.new('RGBA',size,(0,0,0,0)); draw_fn(ImageDraw.Draw(lay),(0,0,0,op))
    return lay.filter(ImageFilter.GaussianBlur(blur))
# timeline of the lettering (inside the quiet gap of the music, before the piano run)
LT_CASA=[('C',4.10),('A',4.30),('S',4.50),('A',4.70)]
LT_SUB=5.05; LT_TAG=5.55
def lettering(im,t):
    if t<LT_CASA[0][1]: return im
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); sh=Image.new('RGBA',(W,H),(0,0,0,0))
    # CASA (letter by letter, pop)
    ws=[ImageDraw.Draw(ov).textlength(c,font=f_big) for c,_ in LT_CASA]
    sp=6; tot=sum(ws)+sp*3; x=(W-tot)/2; y=300
    for (c,tt),wd in zip(LT_CASA,ws):
        if t>=tt:
            p=min((t-tt)/0.12,1); a=int(255*min(1,p*2)); s=1+0.3*(1-p)
            lay=Image.new('RGBA',(220,220),(0,0,0,0)); ImageDraw.Draw(lay).text((110,110),c,font=f_big,fill=(255,255,255,a),anchor='mm')
            lay=lay.resize((int(220*s),int(220*s)),Image.LANCZOS)
            ov.alpha_composite(lay,(int(x+wd/2-lay.width/2),int(y-lay.height/2)))
        x+=wd+sp
    # subtitle: two lines fade/slide up
    if t>=LT_SUB:
        p=ease((t-LT_SUB)/0.3); a=int(255*p); dy=int(14*(1-p))
        d=ImageDraw.Draw(ov)
        for i,line in enumerate(['Sua casa no','Funcionários']):
            d.text((W/2,386+i*54+dy),line,font=f_sub,fill=(255,255,255,a),anchor='mm')
    # pink tag: wipe left->right
    if t>=LT_TAG:
        p=ease((t-LT_TAG)/0.35); txt='está ganhando forma.'
        d=ImageDraw.Draw(ov); tw=int(d.textlength(txt,font=f_tag)); bw=tw+56; bh=66
        bx=int((W-bw)/2); by=476
        box=Image.new('RGBA',(bw,bh),PINK+(255,)); ImageDraw.Draw(box).text((bw/2,bh/2+1),txt,font=f_tag,fill=(25,20,50,255),anchor='mm')
        vis=max(1,int(bw*p)); ov.alpha_composite(box.crop((0,0,vis,bh)),(bx,by))
    # soft shadow from the alpha of everything except the pink box
    a=ov.split()[3].filter(ImageFilter.GaussianBlur(7)).point(lambda v:int(v*0.55))
    shadow=Image.merge('RGBA',(Image.new('L',(W,H),0),)*3+(a,))
    out=im.convert('RGBA'); out.alpha_composite(shadow); out.alpha_composite(ov)
    return out.convert('RGB')
def frame(f):
    t=f/FPS
    # background
    if t<notes[0]:
        im=hands.copy()
    else:
        i=max(j for j,x in enumerate(notes) if x<=t+1e-6)
        n,cx,z,cy=seq[i]; dt=t-notes[i]
        zz=z*(1.0+0.05*max(0,1-dt/0.16))   # punch on beat
        im=crop(n,cx,zz,cy).copy()
    # darken slightly for legibility
    im=Image.blend(im,Image.new('RGB',(W,H),(0,0,0)),0.0 if t<notes[0] else 0.12)
    d=ImageDraw.Draw(im)
    LW=8
    # grid lines
    def sl(ts,first=False):
        return ease((t-ts)/0.15) if first else ease((t-(ts-0.18))/0.18)
    a1=sl(0.0,True); a2=sl(1.10); a3=sl(2.42); a4=sl(3.87)
    def pos(a,final): return int(-LW+(final+LW)*a)
    if a1>0: y=pos(a1,CY0-LW); d.rectangle([0,y,W,y+LW-1],fill='white')
    if a2>0: y=pos(a2,CY1); d.rectangle([0,y,W,y+LW-1],fill='white')
    if a3>0: x=pos(a3,CX0-LW); d.rectangle([x,0,x+LW-1,H],fill='white')
    if a4>0: x=pos(a4,CX1); d.rectangle([x,0,x+LW-1,H],fill='white')
    # center cell (brick + hands) appears with 'H'
    if True:
        im.paste(cell,(CX0,CY0))
        # shadow behind text
    # HOME letters
    shown=[(c,tt) for c,tt in letters if t>=tt]
    if shown:
        tot=''.join(c for c,_ in letters); sp=22
        widths=[d.textlength(c,font=font) for c in tot]; total=sum(widths)+sp*3
        x=(W-total)/2; yc=(CY0+CY1)//2+4
        ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
        for (c,tt),wd in zip(letters,widths):
            if t>=tt:
                p=min((t-tt)/0.12,1); s=1+0.35*(1-p)
                lay=Image.new('RGBA',(120,140),(0,0,0,0)); ld=ImageDraw.Draw(lay)
                ld.text((60,70),c,font=font,fill=(0,0,0,230),anchor='mm')
                lay=lay.filter(ImageFilter.GaussianBlur(6))
                ld=ImageDraw.Draw(lay); ld.text((60,70),c,font=font,fill=(255,255,255,int(255*min(1,p*2))),anchor='mm')
                lay=lay.resize((int(120*s),int(140*s)))
                ov.alpha_composite(lay,(int(x+wd/2-lay.width/2),int(yc-lay.height/2)))
            x+=wd+sp
        im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
    im=lettering(im,t)
    # logos top
    im=im.convert('RGBA')
    sh=Image.new('RGBA',(W,H),(0,0,0,0))
    gap=34; tw=walk.width+gap+fbr.width; x0=(W-tw)//2; y0=70
    sh.alpha_composite(walk,(x0,y0)); sh.alpha_composite(fbr,(x0+walk.width+gap,y0+(walk.height-fbr.height)//2))
    shadow=sh.filter(ImageFilter.GaussianBlur(4)); 
    im.alpha_composite(Image.merge('RGBA',(Image.new('L',(W,H),0),)*3+(shadow.split()[3].point(lambda v:int(v*0.7)),)))
    im.alpha_composite(sh)
    return im.convert('RGB')
import sys
if len(sys.argv)>1 and sys.argv[1]=='prev':
    for tt in [3.0,4.5,5.2,5.9,8.0]:
        frame(int(tt*FPS)).save(f'build/prev_{tt}.png')
    sys.exit()
src='src/ref.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',src,'-map','0:v','-map','1:a','-t',str(D),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-shortest','out_home.mp4'],stdin=subprocess.PIPE)
for f in range(int(D*FPS)):
    p.stdin.write(frame(f).tobytes())
p.stdin.close();p.wait()
