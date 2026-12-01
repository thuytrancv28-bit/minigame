# Khung hình "vuốt râu" từ tranh thứ hai (đã căn theo tranh gốc): nền + bàn tay vuốt râu tách riêng
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as nd
src=np.array(Image.open('src2a.png').convert('RGB'))
H,W=src.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
R,G,B=[src[...,i].astype(int) for i in range(3)]
bg=(R>70)&(G<60)&(B<60)&(np.abs(B-G)<=9)&(R>G*2.2)
lab,n=nd.label(bg); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
fg=~np.isin(lab,list(edge)); fg=nd.binary_opening(fg,iterations=2)
lab2,n2=nd.label(fg); sizes=nd.sum(fg,lab2,range(1,n2+1)); fg=nd.binary_fill_holes(lab2==np.argmax(sizes)+1)
fgA=nd.gaussian_filter(fg.astype(float),1.0)
def poly(pts,blur):
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(pts,fill=255);return nd.gaussian_filter(np.array(m,float)/255,blur)
HAND=[(572,418),(706,422),(714,470),(702,560),(642,602),(578,642),(572,700),(542,742),(472,772),(404,764),(384,704),(440,642),(498,560),(518,498),(556,440)]
mh=poly(HAND,4)*fgA
hole=nd.binary_dilation(mh>.3,iterations=3)
bgr=cv2.cvtColor(src,cv2.COLOR_RGB2BGR)
inp=cv2.cvtColor(cv2.inpaint(bgr,hole.astype(np.uint8)*255,12,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB)
# vùng râu bị tay che: lấp bằng sợi râu thật lấy từ đoạn râu phía dưới (cách 185px)
luma=src.astype(float)@[.299,.587,.114]
beardsrc=np.zeros_like(src); ok=np.zeros((H,W),bool)
for y in range(400,620):
    ys=min(H-1,y+185)
    row=src[ys]; lum=luma[ys]
    m=(xx[y]>=588)&(xx[y]<=716)&(lum>120)
    beardsrc[y][m]=row[m]; ok[y]|=m
ok=ok&hole
okf=nd.gaussian_filter(ok.astype(float),2.5)
inp=(inp*(1-okf[...,None])+beardsrc*okf[...,None]).astype(np.uint8)
soft=nd.gaussian_filter(hole.astype(float),2)
base=(src*(1-soft[...,None])+inp*soft[...,None]).astype(np.uint8)
def save(rgb,a,name,scale=.7):
    im=Image.fromarray(np.dstack([rgb,(np.clip(a,0,1)*255).astype(np.uint8)]),'RGBA')
    im=im.resize((round(W*scale),round(H*scale)),Image.LANCZOS); im.save(name,'WEBP',quality=86,method=6)
save(base,fgA,'F2_base.webp'); save(src,mh,'F2_hand.webp')
