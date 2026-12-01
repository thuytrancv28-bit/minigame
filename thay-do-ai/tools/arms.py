# Tay có khớp (vai, khuỷu, cổ tay) cho đoạn kết "giơ tay chào". Sinh SVG + CSS keyframes rồi ghép vào index.html.
import math,re,sys
S=(140,218); L1=60; L2=50          # vai, dài cánh tay trên, dài cẳng tay
E0=(S[0],S[1]+L1); W0=(S[0],S[1]+L1+L2)  # tư thế gốc: cả tay buông thẳng xuống
def ik(w,elbow_out=True):
    dx,dy=w[0]-S[0],w[1]-S[1]; d=min(math.hypot(dx,dy),L1+L2-0.01)
    a=math.atan2(dy,dx); c=(L1*L1+d*d-L2*L2)/(2*L1*d); b=math.acos(max(-1,min(1,c)))
    cand=[]
    for a1 in (a+b,a-b):
        e=(S[0]+L1*math.cos(a1),S[1]+L1*math.sin(a1)); cand.append((a1,e))
    # chọn khuỷu thấp hơn vai và chìa ra ngoài (bên trái), như người ngồi thật
    ok=[c for c in cand if c[1][1]>S[1]+12] or cand
    a1,e=min(ok,key=lambda c:c[1][0])
    a2=math.atan2(w[1]-e[1],w[0]-e[0]); return a1,a2,e
def pose(w,phi):
    a1,a2,e=ik(w)
    t1=math.degrees(a1)-90; t2=math.degrees(a2-a1); t3=phi-math.degrees(a2)
    norm=lambda x:(x+180)%360-180
    return norm(t1),norm(t2),norm(t3)
# (cổ tay, hướng bàn tay tuyệt đối, kiểu tay) — tay bên trái màn hình; tay phải là ảnh gương
P={'ban':((146,298),8,'flat'),'nhac':((150,287),-12,'flat'),'nguc':((166,250),-78,'fist'),
   'xoe':((158,232),-96,'open'),'gio':((100,196),-128,'open'),'gio2':((96,190),-140,'open')}
J={k:pose(v[0],v[1]) for k,v in P.items()}
for k,v in J.items(): print(k,[round(x,1) for x in v],[round(x) for x in ik(P[k][0])[2]])
# dòng thời gian (3.6s)
TL=[(0,'ban'),(9,'nhac'),(22,'nguc'),(34,'xoe'),(48,'gio'),(58,'gio2'),(66,'gio'),(74,'gio2'),(82,'gio'),(90,'nguc'),(100,'ban')]
def kf(name,idx):
    vals=[];prev=None
    for p,k in TL:
        v=J[k][idx]
        if prev is not None:
            while v-prev>180: v-=360
            while v-prev<-180: v+=360
        vals.append((p,v));prev=v
    return '@keyframes '+name+'{'+''.join(f'{p}%{{transform:rotate({v:.1f}deg)}}' for p,v in vals)+'}'
css=[kf('moVai',0),kf('moKhuyu',1),kf('moCo',2)]
# hiện/ẩn từng kiểu bàn tay
def vis(name,kind):
    pts=[]
    for p,k in TL: pts.append(f'{p}%{{opacity:{1 if P[k][2]==kind else 0}}}')
    return '@keyframes '+name+'{'+''.join(pts)+'}'
css+= [vis('tFlat','flat'),vis('tFist','fist'),vis('tOpen','open')]
D='3.6s'
css.append(f'''.thay .poseMo{{display:none}}.thay.mo .poseMo{{display:inline}}
.thay.mo .armL,.thay.mo .armR{{visibility:hidden}}
.thay .vai{{transform-box:view-box;transform-origin:{S[0]}px {S[1]}px}}
.thay .khuyu{{transform-box:view-box;transform-origin:{E0[0]}px {E0[1]}px}}
.thay .co{{transform-box:view-box;transform-origin:{W0[0]}px {W0[1]}px}}
.thay.mo .vai{{animation:moVai {D} ease-in-out both}}
.thay.mo .khuyu{{animation:moKhuyu {D} ease-in-out both}}
.thay.mo .co{{animation:moCo {D} ease-in-out both}}
.thay.mo .tFlat{{animation:tFlat {D} steps(1,end) both}}
.thay.mo .tFist{{animation:tFist {D} steps(1,end) both}}
.thay.mo .tOpen{{animation:tOpen {D} steps(1,end) both}}
.thay.mo .body,.thay.mo .poseMo{{animation-name:moNhun;animation-duration:{D};animation-timing-function:ease-in-out;animation-fill-mode:both}}
.thay.mo .body{{animation-name:moNhun,breath;animation-duration:{D},4s;animation-iteration-count:1,infinite}}
@keyframes moNhun{{0%,46%{{translate:0 0}}52%{{translate:0 -14px}}58%{{translate:0 2px}}66%{{translate:0 -12px}}74%{{translate:0 2px}}82%,100%{{translate:0 0}}}}
.thay.mo .m-in{{transform:scaleY(1.1)}}
.thay.mo .lid{{animation:none;transform:scaleY(.5)}}''')
CSS='\n'.join(css)

# ---- SVG ----
H='fill="url(#gHand)" stroke="#9b6a4c" stroke-width="1.3" stroke-linejoin="round"'
Ln='stroke="#a8714f" stroke-width="1.1" fill="none" stroke-linecap="round"'
SL='fill="url(#gSleeve)" stroke="#0b0c11" stroke-width="2" stroke-linejoin="round"'
FD='stroke="#4a5270" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".7"'
x,y=S; ex,ey=E0; wx,wy=W0
upper=f'''<path d="M{x-17} {y} C{x-18} {y+22} {x-17} {y+44} {x-15} {ey+4} L{x+15} {ey+4} C{x+17} {y+44} {x+18} {y+22} {x+17} {y} A17 17 0 0 0 {x-17} {y}Z" {SL}/>
       <path d="M{x-9} {y+14} C{x-10} {y+30} {x-10} {y+42} {x-8} {y+52}" {FD}/>'''
fore=f'''<path d="M{ex-16} {ey} C{ex-17} {ey+18} {ex-20} {ey+34} {ex-18} {wy} C{ex-9} {wy+4} {ex+9} {wy+4} {ex+18} {wy} C{ex+18} {ey+34} {ex+17} {ey+18} {ex+16} {ey} A16 16 0 0 0 {ex-16} {ey}Z" {SL}/>
       <path d="M{ex-8} {ey+10} C{ex-10} {ey+24} {ex-12} {ey+36} {ex-13} {wy-4} M{ex+6} {ey+20} C{ex+8} {ey+30} {ex+9} {ey+38} {ex+10} {wy-3}" {FD}/>'''
cuff=f'<path d="M{wx-18} {wy} C{wx-9} {wy+4} {wx+9} {wy+4} {wx+18} {wy} L{wx+16.5} {wy+4.5} C{wx+8} {wy+8.5} {wx-8} {wy+8.5} {wx-16.5} {wy+4.5}Z" fill="#e6dcc8" stroke="#a89c84" stroke-width="1" stroke-linejoin="round"/>'
# bàn tay vẽ trong khung: cổ tay ở (0,0), ngón hướng lên (-y), ngón cái ở bên ngoài (-x)
open_=f'''<path d="M8 1 C10 -5 10.5 -11 9.8 -16 L10.8 -25 C11 -27.8 7.4 -27.9 7.2 -25.2 L6.6 -18 L6.7 -29.2 C6.7 -32 3 -32 3 -29.2 L2.8 -18.4 L2.6 -31.6 C2.6 -34.5 -1.2 -34.5 -1.2 -31.6 L-1.4 -18.2 L-1.8 -29.6 C-1.9 -32.4 -5.6 -32.2 -5.5 -29.4 L-5.4 -16.5 C-6.4 -14.2 -8.2 -12.6 -10.2 -13.2 L-15.4 -16.4 C-18 -18 -20.2 -14.8 -18 -12.6 L-12 -5.6 C-10.8 -2.4 -9.8 0 -8 1.6 C-3 3.6 4 3.4 8 1Z" {H}/>
         <path d="M-6.5 -9 C-2 -6.5 3 -7.5 7.5 -11 M-4.5 -3.5 C-0.5 -2.5 3.5 -3.5 6.5 -6" {Ln} opacity=".55"/>'''
fist=f'''<path d="M-9.5 1 C-11 -5 -11 -12 -8.8 -17.5 C-6.5 -21.5 6.5 -22 9.2 -17.5 C11.2 -12 10.8 -5 8.5 1 C3 3.6 -4 3.6 -9.5 1Z" {H}/>
         <path d="M-4.6 -20.3 L-4.4 -12.5 M-0.3 -21 L-0.2 -12.5 M4.2 -20.6 L4.2 -12.5" {Ln}/>
         <path d="M-10.6 -10.2 C-6 -9 -1 -9.4 3.6 -11.8 C2.2 -7.2 -4.6 -5.8 -10.4 -6.6Z" {H}/>'''
flat=f'''<path d="M-9 1 C-10.5 -7 -10.5 -15 -8.6 -22 C-6.6 -28 6.6 -28 8.6 -22 C10.5 -15 10.5 -7 8.5 1 C3 3.6 -4 3.6 -9 1Z" {H}/>
         <path d="M-4.2 -25.5 L-4.6 -17 M-0.1 -26.6 L-0.2 -17 M4.1 -25.6 L4.4 -17" {Ln}/>
         <path d="M8.6 -6 C12.5 -8 15 -12 14 -15.5 C12.5 -17.5 9.8 -16 9.6 -13Z" {H}/>'''
def hand(cls,body): return f'<g class="{cls}" transform="translate({wx} {wy+3}) rotate(180) scale(1.3)">{body}</g>'
arm=f'''<g class="vai">{upper}
       <g class="khuyu">{fore}
        {cuff}
        <g class="co">{hand("tFlat",flat)}{hand("tFist",fist)}{hand("tOpen",open_)}</g>
       </g>
      </g>'''
SVG=f'''<g class="poseMo" display="none">
      <path d="M296 296 L338 290" stroke="#c9952e" stroke-width="5" stroke-linecap="round"/><path d="M296 296 L286 298 L297 292Z" fill="#141010"/>
      <g class="moL">{arm}</g>
      <g class="moR" transform="translate(400 0) scale(-1 1)">{arm}</g>
     </g>'''
if __name__=='__main__':
    p=sys.argv[1]; s=open(p,encoding='utf-8').read()
    # thay tư thế chắp tay cũ bằng tư thế giơ tay
    s=re.sub(r'<g class="poseChap".*?</g>\s*(?=</svg>)', SVG+'\n    ', s, count=1, flags=re.S) if 'class="poseChap"' in s else re.sub(r'<g class="poseMo".*?</g>\s*</g>\s*</g>\s*(?=</svg>)', SVG+'\n    ', s, count=1, flags=re.S)
    a=s.find('/* @mo-css */'); 
    if a>=0:
        b=s.index('/* @mo-css-end */')+len('/* @mo-css-end */'); s=s[:a]+s[b:]
    anchor='@media(prefers-reduced-motion:reduce)'
    s=s.replace(anchor,'/* @mo-css */\n'+CSS+'\n/* @mo-css-end */\n'+anchor,1)
    open(p,'w',encoding='utf-8').write(s); print('ok', s.count('class="poseMo"'))
