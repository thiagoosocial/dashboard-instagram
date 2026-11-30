"""Prepara os fundos do carrossel de Natal: recolore o vermelho das referencias para o marrom DSK
e apaga os textos originais (cobertura de textura). Uso: PYTHONPATH=<cv2> python3 preparar_fundos.py <dir_imagens>"""
import sys, numpy as np, cv2
src=sys.argv[1]; out='base'
rng=np.random.default_rng(3)

def recolor(bgr):
    hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV).astype(np.float32)   # H 0-180
    h,s,v=hsv[...,0],hsv[...,1]/255,hsv[...,2]/255
    w=np.clip((s-0.30)/0.25,0,1)                                  # peso: so papel vermelho saturado
    hd=((h+90)%180)-90                                            # desvio do vermelho (-90..90)
    nh=11+hd*0.35                                                 # ~22 graus (caramelo)
    ns=s*0.50
    nv=np.clip(v*0.88,0,1)
    H=h*(1-w)+nh*w; S=s*(1-w)+ns*w; V=v*(1-w)+nv*w
    res=np.stack([H%180,S*255,V*255],-1).astype(np.uint8)
    return cv2.cvtColor(res,cv2.COLOR_HSV2BGR)

# ---------- capa: apaga texto creme sobre a aba ----------
img=cv2.imread(f'{src}/12.jpg')
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
m=np.zeros(img.shape[:2],np.uint8)
y0,y1,x0,x1=480,900,260,830
box=(hsv[y0:y1,x0:x1,2]>150)&(hsv[y0:y1,x0:x1,1]<150)
m[y0:y1,x0:x1]=box*255
m=cv2.dilate(m,np.ones((9,9),np.uint8))
inp=cv2.inpaint(img,m,6,cv2.INPAINT_TELEA)
f=inp.astype(np.float32)
hp=f-cv2.GaussianBlur(f,(0,0),5)
sh=np.roll(hp,-420,axis=0)                                        # textura de uma area limpa
mk=(cv2.GaussianBlur(m,(0,0),2)/255.0)[...,None]
f=f+sh*mk*1.1
cv2.imwrite(f'{out}/capa.png',recolor(np.clip(f,0,255).astype(np.uint8)))

# ---------- cartas: apaga texto do cartao ----------
for n in (13,14):
    img=cv2.imread(f'{src}/{n}.jpg')
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    light=((hsv[...,2]>200)&(hsv[...,1]<60)).astype(np.uint8)
    region=np.zeros_like(light); region[480:840,220:910]=1
    light*=region
    filled=cv2.morphologyEx(light,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
    txt=((filled==1)&(light==0)).astype(np.uint8)*255
    txt=cv2.dilate(txt,np.ones((7,7),np.uint8))
    txt=cv2.bitwise_and(txt,(cv2.erode(filled,np.ones((9,9),np.uint8))*255))
    inp=cv2.inpaint(img,txt,5,cv2.INPAINT_TELEA).astype(np.float32)
    strip=img[500:530,300:800].astype(np.float32); std=strip.std()
    mk=(cv2.GaussianBlur(txt,(0,0),1.5)/255.0)[...,None]
    inp=inp+rng.normal(0,min(std,2.5),inp.shape).astype(np.float32)*mk
    cv2.imwrite(f'{out}/carta{n}.png',recolor(np.clip(inp,0,255).astype(np.uint8)))
print('ok')
