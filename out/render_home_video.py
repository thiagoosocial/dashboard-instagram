import numpy as np, subprocess, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
Image.MAX_IMAGE_PIXELS=None
W,H,FPS=720,1280,30
D=12.37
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
notes=[6.34,6.49,6.65,6.82,6.98,7.14,7.30,7.45,7.62,7.78,7.94,8.09,8.25,8.42,8.58,8.74,8.89,9.06,9.22,9.38,9.54,9.69,9.86,10.02,10.18,10.33,10.50,10.66,10.82,10.98,11.13,11.30,11.46,11.62,11.77,11.94,12.10,12.26]
letters=[('H',1.06),('O',2.37),('M',3.83),('E',6.34)]
# shot list: (photo, cx, zoom, cy)
seq=[]
random.seed(4)
cx_opts=[0.2,0.5,0.8,0.35,0.65]
k=0
for i in range(len(notes)):
    n=order[i%len(order)]; cx=cx_opts[(i//len(order)*2+i)%5]; seq.append((n,cx,1.0,0.5))
# ---- brick/hands ----
hands=None
if os.path.exists('hands_hi.png'): hands=Image.open('hands_hi.png').convert('RGB')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',62)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
CX0,CX1,CY0,CY1=110,610,455,815   # center cell
def center_cell():
    w,h=CX1-CX0,CY1-CY0
    if hands is not None:
        im=ImageOps.fit(hands,(w,h),Image.LANCZOS,centering=(0.5,0.5))
    else:
        im=Image.new('RGB',(w,h),(150,60,40))
    return im
cell=center_cell()
bgbase=crop(1,0.3,1.0)
def frame(f):
    t=f/FPS
    # background
    if t<notes[0]:
        z=1.0+0.06*t/notes[0]; im=crop(1,0.3,z).copy()
    else:
        i=max(j for j,x in enumerate(notes) if x<=t+1e-6)
        n,cx,z,cy=seq[i]; dt=t-notes[i]
        zz=z*(1.0+0.05*max(0,1-dt/0.16))   # punch on beat
        im=crop(n,cx,zz,cy).copy()
    # darken slightly for legibility
    im=Image.blend(im,Image.new('RGB',(W,H),(0,0,0)),0.12)
    d=ImageDraw.Draw(im)
    LW=8
    # grid lines
    a1=ease((t-0.2)/0.8); a2=ease((t-0.8)/0.9); a3=ease((t-1.8)/0.8); a4=ease((t-2.6)/0.8)
    y1=int(-LW+(CY0-LW/2+LW)*a1); y2=int(-LW+(CY1-LW/2+LW)*a2)
    d.rectangle([0,y1,W,y1+LW],fill='white') if a1>0 else None
    d.rectangle([0,y2,W,y2+LW],fill='white') if a2>0 else None
    x1=int(-LW+(CX0-LW/2+LW)*a3); x2=int(-LW+(CX1-LW/2+LW)*a4)
    if a3>0: d.rectangle([x1,0,x1+LW,H],fill='white')
    if a4>0: d.rectangle([x2,0,x2+LW,H],fill='white')
    # center cell (brick + hands) appears with 'H'
    if t>=letters[0][1]-0.1:
        k=ease((t-(letters[0][1]-0.1))/0.35)
        c=cell if k>=1 else cell.resize((cell.width,max(1,int(cell.height*k))))
        im.paste(c,(CX0+LW,CY0+LW+(cell.height-c.height)//2)) if False else im.paste(cell.crop((LW,LW,cell.width-LW,cell.height-LW)),(CX0+LW,CY0+LW))
        # shadow behind text
    # HOME letters
    shown=[(c,tt) for c,tt in letters if t>=tt]
    if shown:
        tot=''.join(c for c,_ in letters); sp=26
        widths=[d.textlength(c,font=font) for c in tot]; total=sum(widths)+sp*3
        x=(W-total)/2; yc=(CY0+CY1)//2
        ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
        for (c,tt),wd in zip(letters,widths):
            if t>=tt:
                p=min((t-tt)/0.12,1); s=1+0.35*(1-p)
                lay=Image.new('RGBA',(120,140),(0,0,0,0)); ld=ImageDraw.Draw(lay)
                ld.text((60,70),c,font=font,fill=(0,0,0,150),anchor='mm')
                lay=lay.filter(ImageFilter.GaussianBlur(5))
                ld=ImageDraw.Draw(lay); ld.text((60,70),c,font=font,fill=(255,255,255,int(255*min(1,p*2))),anchor='mm')
                lay=lay.resize((int(120*s),int(140*s)))
                ov.alpha_composite(lay,(int(x+wd/2-lay.width/2),int(yc-lay.height/2)))
            x+=wd+sp
        im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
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
    for tt in [0.5,1.5,3.0,5.0,6.5,9.0]:
        frame(int(tt*FPS)).save(f'build/prev_{tt}.png')
    sys.exit()
src='src/ref.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',src,'-map','0:v','-map','1:a','-t',str(D),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-shortest','out_home.mp4'],stdin=subprocess.PIPE)
for f in range(int(D*FPS)):
    p.stdin.write(frame(f).tobytes())
p.stdin.close();p.wait()
