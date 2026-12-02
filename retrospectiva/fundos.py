"""Gera os fundos (arcos desfocados, ondas fluidas, brilhos + grão) da retrospectiva, por tema de cor."""
import numpy as np, sys, os
from PIL import Image, ImageFilter
import os
W,H=1080,int(os.environ.get('HH','1920'))
K=H/1920.0
YV=None
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
yv=yy/K  # coordenada virtual (1920)
def hx(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],np.float32)

THEMES={
 'dsk':dict(bg='#17110e', core='#b9803f', edge='#f2d5a8', halo='#7a3f22', hi='#fff1dc', core2='#8c3f24', edge2='#e9a070',
   fluid=['#22150f','#7a3f22','#c98a50','#f1d9b2','#d9694a','#7a3f22','#22150f'],
   coral=['#22120e','#a3472f','#e8825c','#f6c9a8','#c2553a','#5a2a1f','#22120e'],
   glow='#7b4a30', glow2='#c98a50'),
 'cisos':dict(bg='#130c07', core='#ff7a1a', edge='#ffd29b', halo='#b53d0a', hi='#fff1dc', core2='#c23a08', edge2='#ffa24d',
   fluid=['#240f05','#b53d0a','#ff7a1a','#ffc47a','#ff5a1f','#8a2a05','#240f05'],
   coral=['#240d05','#c2420c','#ff8a4a','#ffd0a8','#ff5a1f','#7a2a08','#240d05'],
   glow='#a8470f', glow2='#ff9b45'),
}
def noise(seed,s,amp=1.0):
    r=np.random.default_rng(seed); h,w=H//s+3,W//s+3
    a=r.normal(size=(h,w)).astype(np.float32)
    im=Image.fromarray(a,'F').resize((W+2*s,H+2*s),Image.BICUBIC)
    return np.asarray(im)[s:s+H,s:s+W]*amp
def sstep(a,b,x):
    t=np.clip((x-a)/(b-a+1e-9),0,1); return t*t*(3-2*t)
def pal(stops,t):
    S=np.array([hx(c) for c in stops]); n=len(S)-1; x=np.clip(t,0,.9999)*n
    i=x.astype(int); f=(x-i)[...,None]; return S[i]*(1-f)+S[i+1]*f
def blur(a,r):
    out=[np.asarray(Image.fromarray(np.clip(a[...,c],0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32) for c in range(a.shape[-1])]
    return np.stack(out,-1)
def blur1(a,r):
    return np.asarray(Image.fromarray(np.clip(a*255,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
def comp(base,rgb,alpha):
    return base*(1-alpha[...,None])+rgb*alpha[...,None]

def arcs_layer(T,cx,cy,sign,d0,spacing,L,asp,nbands,wmask=0.5):
    dx=xx-cx; dy=(yy-cy)*sign
    d=np.sqrt(dx**2+(dy/asp)**2)+1e-6
    u=dy/(np.sqrt(dx**2+dy**2)+1e-6)
    mask=sstep(0.30,0.30+wmask,u)
    f=(d-d0)/spacing
    idx=np.floor(f); ph=f-idx
    amp=np.clip(1-(d-d0)/L,0,1)**0.9*(f>0)*(f<nbands)
    core=np.exp(-((ph-0.5)/0.22)**2); edge=np.exp(-((ph-0.5)/0.42)**2)
    odd=(idx%2==1)[...,None]
    A=np.where(odd,hx(T['core2']),hx(T['core']));E=np.where(odd,hx(T['edge2']),hx(T['edge']))
    Hh=hx(T['halo']);Hi=hx(T['hi'])
    c=core[...,None]; e=edge[...,None]
    rgb=Hh*(1-e)+E*(e*(1-c))+A*c
    rgb=rgb+Hi*(np.exp(-((ph-0.5)/0.10)**2)[...,None])*0.18
    return rgb, np.clip(edge*amp*mask*1.15,0,1)

def finish(img,seed,grain=13):
    r=np.random.default_rng(seed+99)
    g=r.normal(0,grain,(H,W)).astype(np.float32)
    g=np.asarray(Image.fromarray(np.clip(g+128,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)),np.float32)-128
    img=img+g[...,None]*1.2+r.normal(0,3,(H,W,3)).astype(np.float32)
    return Image.fromarray(np.clip(img,0,255).astype(np.uint8))

def make(T,kind,seed=1):
    bg=np.ones((H,W,3),np.float32)*hx(T['bg'])
    vign=0.0
    if kind in('arcs_tb','arcs_big'):
        big=kind=='arcs_big'
        layers=[]
        rgb,a=arcs_layer(T,540,120*K,1,60*K,(120 if not big else 150)*K,(640 if not big else 760)*K,0.80,4 if not big else 6,0.5)
        layers.append((rgb,a))
        rgb,a=arcs_layer(T,540,H-120*K,-1,70*K,(140 if not big else 170)*K,(880 if not big else 960)*K,0.85,5 if not big else 7,0.5)
        layers.append((rgb,a))
        for rgb,a in layers:
            pr=blur(rgb*a[...,None],26*K**.5); pa=blur1(a,26*K**.5)
            sharp=blur(rgb*a[...,None],12); sa=blur1(a,12)
            for p_,a_ in((pr,pa),(sharp,sa*0.55)):
                bg=bg*(1-a_[...,None])+p_*1.0
    elif kind.startswith('fluid'):
        pl=T['coral'] if 'coral' in kind else T['fluid']
        w=noise(seed,480,0.7)+noise(seed+5,240,0.28)
        xn=xx/W; yn=yy/H
        t=(yn*3.0+xn*0.25+w*0.45)
        t=t-np.floor(t)
        col=pal(pl,t)
        yw=yn+w*0.05
        m=sstep(0.70,1.0,yw)*0.95
        if 'bt' in kind or 'top' in kind:
            m=np.maximum(m,sstep(0.22,0.0,yw)*(0.9 if 'top' in kind else 0.55)*sstep(0.9,0.2,xn+w*.1+0.15))
        lay=col*m[...,None]
        lay=blur(lay,22); ma=blur1(m,22)
        bg=bg*(1-ma[...,None])+lay
    elif kind=='glow':
        cx,cy=540,1150
        r=np.sqrt(((xx-cx)/760)**2+((yv-cy)/980)**2)
        g=np.clip(1-r,0,1)**1.8
        bg=bg*(1-g[...,None]*0.9)+hx(T['glow'])*g[...,None]*0.95
        top=sstep(0.55,0.0,yy/H)
        bg=bg*(1-top[...,None]*0.4)+hx(T['bg'])*top[...,None]*0.4
        # luz inferior direita
        r2=np.sqrt(((xx-1000)/520)**2+((yv-1700)/620)**2); g2=np.clip(1-r2,0,1)**2
        bg=bg+hx(T['glow2'])*g2[...,None]*0.55
    elif kind=='glow_obj':
        r=np.sqrt(((xx-560)/430)**2+((yv-(1000 if K==1 else 720))/520)**2)
        g=np.clip(1-r,0,1)**1.4
        bg=bg*(1-g[...,None])+(hx(T['glow'])*0.9+hx(T['glow2'])*0.25)*g[...,None]
        r3=np.sqrt(((xx-540)/760)**2+((yv-(1000 if K==1 else 720))/900)**2); g3=np.clip(1-r3,0,1)**2.2
        bg=bg+hx(T['glow'])*g3[...,None]*0.25
        bt=sstep(0.78,1.0,yy/H)
        bg=bg+hx(T['glow'])*bt[...,None]*0.35
    return finish(bg,seed)

if __name__=='__main__':
    out=sys.argv[1]; name=sys.argv[2]; T=THEMES[name]
    os.makedirs(out,exist_ok=True)
    kinds={'s1':'arcs_tb','s2':'fluid_bt','s3':'fluid_b','s4':'arcs_tb','s5':'fluid_coral_bt','s6':'fluid_top','s7':'glow','s8':'glow_obj','s9':'arcs_big'}
    for i,(k,v) in enumerate(kinds.items()):
        make(T,v,seed=i+3).save(f'{out}/{k}.jpg',quality=95)
    print('ok')
