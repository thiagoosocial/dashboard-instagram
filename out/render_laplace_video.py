import numpy as np, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
Image.MAX_IMAGE_PIXELS=None
W,H,FPS=720,1280,30
D=12.37
BASE='/tmp/claude-0'
os.chdir(BASE+'/lp')
# ---------- photos ----------
def load(n):
    im=ImageOps.exif_transpose(Image.open(f'a/a{n:02d}.jpg')).convert('RGB')
    return im
def crop(im,cx=0.5,zoom=1.0,cy=0.5):
    iw,ih=im.size
    ch=ih/zoom; cw=ch*9/16
    if cw>iw: cw=iw/zoom if zoom>1 else iw; ch=cw*16/9
    x0=min(max(cx*iw-cw/2,0),iw-cw); y0=min(max(cy*ih-ch/2,0),ih-ch)
    return im.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((W,H),Image.LANCZOS)
intro=[13,8,1,11]                       # one hero exterior per piano strike
ext=[5,6,12,14,15,16,17,18,4,2]
inn=[3,10,19,20,22,23,24,25,26,27,28,30,31,32,33,34,35,38,39]
run=[]
for i in range(max(len(ext),len(inn))):
    if i<len(inn): run.append((inn[i],0.5,1.0,0.5))
    if i<len(ext): run.append((ext[i],0.5,1.0,0.5))
# second pass with a tighter framing to fill all beats
more=[(31,0.25,1.0,0.5),(33,0.75,1.0,0.5),(39,0.7,1.0,0.5),(28,0.8,1.0,0.5),(22,0.3,1.0,0.5),(2,0.75,1.0,0.5),(15,0.5,1.35,0.4),(14,0.5,1.0,0.5),(10,0.5,1.3,0.55)]
run+=more
cache={}
def photo(n):
    if n not in cache: cache[n]=load(n)
    return cache[n]
# ---------- logos ----------
lp=Image.open(BASE+'/-home-user-dashboard-instagram/afbd63b2-9593-59b7-ba5e-ebfb8cba15a2/images/2.png').convert('RGB').crop((14,18,188,82))
lum=np.asarray(lp).astype(float).mean(2)
al=np.clip((lum-85)/110,0,1)
lap=Image.fromarray(np.dstack([np.full(lum.shape,255,np.uint8)]*3+[(al*255).astype(np.uint8)]),'RGBA')
end=Image.open(BASE+'/w/cli/end.png').convert('RGB')
def logo(box):
    a=np.asarray(end.crop(box)).astype(float); d=np.abs(a-np.array([34,38,76.])).max(2)
    return Image.fromarray(np.dstack([np.clip(a,0,255).astype(np.uint8),(np.clip((d-25)/90,0,1)*255).astype(np.uint8)]),'RGBA')
fbr=logo((165,795,305,900))
def fit(im,w): return im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
lap=fit(lap,170); fbr=fit(fbr,70)
# ---------- timing (piano strikes, measured on the reference audio) ----------
strikes=[0.0,1.10,2.42,3.87]
notes=[x+0.04 for x in [6.34,6.49,6.65,6.82,6.98,7.14,7.30,7.45,7.62,7.78,7.94,8.09,8.25,8.42,8.58,8.74,8.89,9.06,9.22,9.38,9.54,9.69,9.86,10.02,10.18,10.33,10.50,10.66,10.82,10.98,11.13,11.30,11.46,11.62,11.77,11.94,12.10,12.26]]
cuts=strikes+notes                       # every cut lands on a piano hit
shots=[(n,0.5,1.0,0.5) for n in intro]+run[:len(notes)]
letters=list(zip('HOME',strikes))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',58)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
CX0,CX1,CY0,CY1=217,506,609,712; LW=8
def frame(f):
    t=f/FPS
    i=max(j for j,x in enumerate(cuts) if x<=t+1e-6)
    n,cx,z,cy=shots[i]; dt=t-cuts[i]
    zz=z*(1.0+0.05*max(0,1-dt/0.16))           # punch on each beat
    im=crop(photo(n),cx,zz,cy)
    im=Image.blend(im,Image.new('RGB',(W,H),(0,0,0)),0.10)
    # soft dark band in the centre cell so HOME always reads
    band=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(band).rectangle([CX0,CY0,CX1,CY1],fill=(0,0,0,85))
    im=Image.alpha_composite(im.convert('RGBA'),band).convert('RGB')
    d=ImageDraw.Draw(im)
    def sl(ts,first=False): return ease((t-ts)/0.15) if first else ease((t-(ts-0.18))/0.18)
    a1,a2,a3,a4=sl(0.0,True),sl(1.10),sl(2.42),sl(3.87)
    def pos(a,final): return int(-LW+(final+LW)*a)
    if a1>0: y=pos(a1,CY0-LW); d.rectangle([0,y,W,y+LW-1],fill='white')
    if a2>0: y=pos(a2,CY1); d.rectangle([0,y,W,y+LW-1],fill='white')
    if a3>0: x=pos(a3,CX0-LW); d.rectangle([x,0,x+LW-1,H],fill='white')
    if a4>0: x=pos(a4,CX1); d.rectangle([x,0,x+LW-1,H],fill='white')
    # HOME, one letter per strike
    tot='HOME'; sp=22; widths=[d.textlength(c,font=font) for c in tot]; total=sum(widths)+sp*3
    x=(W-total)/2; yc=(CY0+CY1)//2+4
    ov=Image.new('RGBA',(W,H),(0,0,0,0))
    for (c,tt),wd in zip(letters,widths):
        if t>=tt:
            p=min((t-tt)/0.12,1); s=1+0.35*(1-p)
            lay=Image.new('RGBA',(120,140),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            ld.text((60,70),c,font=font,fill=(0,0,0,230),anchor='mm'); lay=lay.filter(ImageFilter.GaussianBlur(6))
            ImageDraw.Draw(lay).text((60,70),c,font=font,fill=(255,255,255,int(255*min(1,p*2))),anchor='mm')
            lay=lay.resize((int(120*s),int(140*s)))
            ov.alpha_composite(lay,(int(x+wd/2-lay.width/2),int(yc-lay.height/2)))
        x+=wd+sp
    im=Image.alpha_composite(im.convert('RGBA'),ov)
    # logos
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); gap=34; tw=lap.width+gap+fbr.width; x0=(W-tw)//2; y0=62
    sh.alpha_composite(lap,(x0,y0)); sh.alpha_composite(fbr,(x0+lap.width+gap,y0+(lap.height-fbr.height)//2))
    a=sh.split()[3].filter(ImageFilter.GaussianBlur(4)).point(lambda v:int(v*0.7))
    im.alpha_composite(Image.merge('RGBA',(Image.new('L',(W,H),0),)*3+(a,))); im.alpha_composite(sh)
    return im.convert('RGB')
if len(sys.argv)>1 and sys.argv[1]=='prev':
    ts=[0.3,1.3,3.0,4.5,7.0,9.0,11.0]
    s=Image.new('RGB',(360*len(ts),640))
    for k,tt in enumerate(ts): s.paste(frame(int(tt*FPS)).resize((360,640)),(k*360,0))
    s.save('build/prev.png'); sys.exit()
out=sys.argv[1] if len(sys.argv)>1 else 'out_laplace.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',BASE+'/w/src/ref.mp4','-map','0:v','-map','1:a','-t',str(D),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-shortest',out],stdin=subprocess.PIPE)
for f in range(int(D*FPS)): p.stdin.write(frame(f).tobytes())
p.stdin.close(); p.wait()
