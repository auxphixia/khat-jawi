"""Eksport ke SVG dan PNG: hitam lutsinar, emas lutsinar, emas atas gelap, dan dakwat atas kertas lama (PNG sahaja)."""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw as ID, ImageFilter as IF
from scipy.ndimage import distance_transform_edt, gaussian_filter as G2, map_coordinates

from .pena import geoms, pathd, shape
from .susun import PEN, goresan

VERSI = {'hitam': 'hitam-lutsinar', 'emas': 'emas-lutsinar', 'gelap': 'emas-gelap', 'kertas': 'kertas-lama'}
DAKWAT = '#0d0b0a'
EMAS = [(0, '#b57a1f'), (.16, '#d9a640'), (.32, '#f6dc8b'), (.42, '#fdf0b8'), (.55, '#e8bd57'), (.75, '#bf8426'),
        (.88, '#a4691a'), (1, '#b57a1f')]
P = 780             # panjang ulangan kilat emas
RUANG = {'hitam': (60, 60), 'emas': (60, 60), 'gelap': (300, 430), 'kertas': (300, 430)}


def _rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


class Kanvas:
    def __init__(s, bentuk, px, py, lebar):
        b = np.array([g.bounds for g in bentuk])
        s.bentuk = bentuk
        s.x0, s.y0 = b[:, 0].min() - px, b[:, 1].min() - py
        s.vw, s.vh = b[:, 2].max() + px - s.x0, b[:, 3].max() + py - s.y0
        s.W, s.z = lebar, lebar / s.vw
        s.H = int(round(s.vh * s.z))

    def svg(s, isi, defs='', latar=''):
        d = ''.join(f'<path d="{pathd(g, 2)}"/>' for g in s.bentuk)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{s.x0:.1f} {s.y0:.1f} {s.vw:.1f} {s.vh:.1f}">'
                f'{defs}{latar}<g fill="{isi}" fill-rule="evenodd">{d}</g></svg>')

    def topeng(s, bentuk=None, ss=4):
        """liputan dakwat 0 hingga 1 bagi setiap piksel, tepi dilicinkan"""
        A = np.zeros((s.H, s.W), np.float32)
        for g in s.bentuk if bentuk is None else bentuk:
            for p in geoms(g):
                b = (np.array(p.bounds) - [s.x0, s.y0] * 2) * s.z
                xa, ya = max(int(b[0]) - 1, 0), max(int(b[1]) - 1, 0)
                xb, yb = min(int(b[2]) + 2, s.W), min(int(b[3]) + 2, s.H)
                if xb <= xa or yb <= ya:
                    continue
                t = Image.new('L', ((xb - xa) * ss, (yb - ya) * ss))
                d = ID.Draw(t)
                for k, r in enumerate([p.exterior, *p.interiors]):
                    q = ((np.array(r.coords) - [s.x0, s.y0]) * s.z - [xa, ya]) * ss - .5
                    d.polygon([tuple(v) for v in q], fill=0 if k else 255)
                m = np.asarray(t.reduce(ss), np.float32) / 255
                T = A[ya:yb, xa:xb]
                A[ya:yb, xa:xb] = 1 - (1 - T) * (1 - m)
        return A

    def emas(s):
        dx, dy = P * .52, P * .86
        x = np.arange(s.W, dtype=np.float32) + .5
        y = np.arange(s.H, dtype=np.float32) + .5
        t = ((x[None] * dx + y[:, None] * dy) / s.z / (dx * dx + dy * dy)) % 1
        o = [k for k, _ in EMAS]
        w = np.array([_rgb(c) for _, c in EMAS], float)
        return np.stack([np.interp(t, o, w[:, k]) for k in range(3)], -1)


def _tulis(out, fail, k, versi):
    asas = Path(out) / f'{fail}-{VERSI[versi]}'
    if versi == 'kertas':
        kertas_lama(k).save(f'{asas}.png')
        return [f'{asas}.png']
    A = k.topeng()
    grad = (f'<linearGradient id="e" gradientUnits="userSpaceOnUse" spreadMethod="repeat" x1="{k.x0:.0f}" y1="{k.y0:.0f}" '
            f'x2="{k.x0 + P * .52:.0f}" y2="{k.y0 + P * .86:.0f}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in EMAS) + '</linearGradient>')
    if versi == 'gelap':
        svg = k.svg('url(#e)', f'<defs>{grad}<radialGradient id="g" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#1d1a17"/>'
                    '<stop offset="1" stop-color="#080706"/></radialGradient></defs>',
                    f'<rect x="{k.x0 - 9:.1f}" y="{k.y0 - 9:.1f}" width="{k.vw + 18:.1f}" height="{k.vh + 18:.1f}" fill="url(#g)"/>')
        yy, xx = np.mgrid[0:k.H, 0:k.W].astype(np.float32)
        r = np.clip(np.hypot(xx / k.W - .5, yy / k.H - .5) / .75, 0, 1)[..., None]
        latar = np.array(_rgb('#1d1a17')) * (1 - r) + np.array(_rgb('#080706')) * r
        im = Image.fromarray((latar * (1 - A[..., None]) + k.emas() * A[..., None]).round().astype(np.uint8))
    else:
        svg = k.svg(DAKWAT) if versi == 'hitam' else k.svg('url(#e)', f'<defs>{grad}</defs>')
        warna = np.broadcast_to(_rgb(DAKWAT), (k.H, k.W, 3)) if versi == 'hitam' else k.emas()
        im = Image.fromarray(np.dstack([warna, A * 255]).round().astype(np.uint8))
    Path(f'{asas}.svg').write_text(svg)
    im.save(f'{asas}.png')
    return [f'{asas}.svg', f'{asas}.png']


def eksport(tajuk, out, versi=tuple(VERSI), lebar=6000):
    Path(out).mkdir(parents=True, exist_ok=True)
    fail = []
    for v in versi:
        k = Kanvas(tajuk.bentuk, *RUANG[v], lebar)
        k.tajuk = tajuk
        fail += _tulis(out, tajuk.nama, k, v)
    return fail


def kertas_lama(k):
    """dakwat perang gelap di atas kertas lama; tekstur kertas dijana sendiri, bukan gambar orang lain"""
    W, Hh, z, x0, y0 = k.W, k.H, k.z, k.x0, k.y0
    A = k.topeng()
    # ---------- kertas ----------
    rng = np.random.default_rng(23)
    def noise(scale,ax=(1,1)):
        h,w=int(Hh/scale/ax[1])+4,int(W/scale/ax[0])+4;n=rng.standard_normal((h,w));a=np.asarray(Image.fromarray(n.astype(np.float32)).resize((W,Hh),Image.BICUBIC));return (a-a.mean())/a.std()
    tone=.02*noise(1100)+.008*noise(330)+.008*noise(110)+.014*noise(28)+.016*noise(7)+.02*noise(2.2)
    yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32);u=(xx/W-.5)*2;v=(yy/Hh-.5)*2
    tone-=.07*np.clip(np.maximum(abs(u),abs(v))-.72,0,1)**1.3*2.2
    fb=Image.new('L',(W,Hh),0);d=ID.Draw(fb)
    for _ in range(3400):   # fibres
        x,y=rng.uniform(0,W),rng.uniform(0,Hh);t=rng.uniform(0,6.28);c=rng.normal(0,.05);p=[(x,y)]
        for _ in range(int(rng.integers(5,16))):t+=c+rng.normal(0,.09);x+=8*math.cos(t);y+=8*math.sin(t);p.append((x,y))
        d.line(p,fill=int(rng.integers(30,120)),width=int(rng.integers(1,4)))
    fb=np.asarray(fb.filter(IF.GaussianBlur(1.3)),np.float32)/255;sg=np.where(noise(300)>0,1,-.8)
    tone-=.16*fb*sg
    cr=Image.new('L',(W,Hh),0);d=ID.Draw(cr)
    for _ in range(7):       # soft creases
        x,y=rng.uniform(0,W),rng.choice([0,Hh]);t=rng.uniform(.9,2.2)*(1 if y==0 else -1);p=[(x,y)]
        for _ in range(int(rng.integers(20,60))):t+=rng.normal(0,.06);x+=22*math.cos(t);y+=22*math.sin(t);p.append((x,y))
        d.line(p,fill=150,width=3)
    c1=np.asarray(cr.filter(IF.GaussianBlur(2)),np.float32)/255;c2=np.roll(np.asarray(cr.filter(IF.GaussianBlur(5)),np.float32)/255,4,1);tone+=.10*c1-.13*c2
    base=np.array([204,181,143],np.float32)/255;pap=base*(1+tone[...,None]*np.array([.85,1.,1.25]))
    sp=Image.new('L',(W,Hh),0);d=ID.Draw(sp)
    for _ in range(60):
        x,y,r=rng.uniform(0,W),rng.uniform(0,Hh),abs(rng.normal(0,2.2))+1;d.ellipse([x-r,y-r*rng.uniform(.6,1),x+r,y+r],fill=int(rng.integers(40,120)))
    sp=np.asarray(sp.filter(IF.GaussianBlur(2.2)),np.float32)/255;jau=distance_transform_edt(A[::4,::4]<.04);jau=np.asarray(Image.fromarray(jau.astype(np.float32)).resize((W,Hh),Image.BILINEAR));sp*=np.clip((jau-28)/18,0,1)  # no spots near the writing: they must not pass for dots
    pap*=1-sp[...,None]*np.array([.45,.6,.75])
    # ---------- dakwat mengikut tarikan setiap goresan ----------
    ton=np.full((Hh,W),np.nan,np.float32)
    def splat(st):
        c=(st.c-[x0,y0])*z;h=st.h*z;L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];n=int(L[-1]*1.25)+2;w=np.hypot(*h.T).max()*2;m=int(w*1.4)+3
        t=np.linspace(0,L[-1],n);C=np.c_[np.interp(t,L,c[:,0]),np.interp(t,L,c[:,1])];Hv=np.c_[np.interp(t,L,h[:,0]),np.interp(t,L,h[:,1])]
        q=np.linspace(-1.08,1.08,m);X=C[:,None]+Hv[:,None]*q[None,:,None]
        # how much darker (-) or drier (+) than the pool: darker where the pen starts and stops, dry only late in long fast strokes
        e=np.minimum(t,L[-1]-t)/150;v=np.repeat((-.10*np.exp(-e)*(L[-1]>150*z))[:,None],m,1)
        if L[-1]>560*z:
            k=np.clip((t/L[-1]-.6)/.25,0,1)*np.clip((L[-1]-t)/(80*z),0,1);v=v+(k[:,None]*.17)*(np.clip(.35+q[None,:],0,1)**1.3)
        ix=np.clip(X[...,0].astype(int),0,W-1).ravel();iy=np.clip(X[...,1].astype(int),0,Hh-1).ravel();vv=v.ravel()
        ya,yb,xa,xb=iy.min(),iy.max()+1,ix.min(),ix.max()+1
        a=np.zeros((yb-ya,xb-xa),np.float32);k=np.zeros_like(a);np.add.at(a,(iy-ya,ix-xa),vv);np.add.at(k,(iy-ya,ix-xa),1);p=np.where(k>0,a/np.maximum(k,1),np.nan)
        T=ton[ya:yb,xa:xb];ton[ya:yb,xa:xb]=np.where(np.isnan(p),T,np.where(np.isnan(T),p,np.minimum(T,p)-.05))
    for item, (_, g) in zip(k.tajuk.item, k.tajuk.huruf):
        l = goresan(item)
        g0 = shape(l, PEN)
        for q in l:
            splat(q.mv(g.bounds[0] - g0.bounds[0], g.bounds[1] - g0.bounds[1]))
    m0=~np.isnan(ton);t0=np.where(m0,ton,0);sg=14   # soften inside the ink so no joint shows an edge
    ton=G2(t0,sg)/np.maximum(G2(m0.astype(np.float32),sg),.02);ton*=np.clip(G2(m0.astype(np.float32),sg)*3,0,1)
    kolam=.27+.075*noise(620)+.045*noise(210)      # the pool itself drifts slowly along the line
    tepi=np.clip(1-distance_transform_edt(A>.5)/7,0,1)
    ton=np.clip(kolam+ton-.05*tepi+.012*noise(9),.03,1)
    cm=np.array([[21,11,8],[31,17,11],[45,25,15],[64,37,22],[92,56,34]],np.float32)/255
    f=np.clip(ton*1.25,0,1)*4;i0=np.clip(f.astype(int),0,3);fr=(f-i0)[...,None];ink=cm[i0]*(1-fr)+cm[i0+1]*fr
    # ink sits in the paper: edge a little uneven, faint grain showing
    j=.3*noise(26)+.12*noise(6);k2=.3*noise(26)+.12*noise(6);A2=map_coordinates(A,[yy+j,xx+k2],order=1);A2=G2(A2,.55)
    g=np.clip(1+1.1*(tone-G2(tone,6)),.75,1.3)[...,None]
    out=pap*(1-A2[...,None])+ink*g*A2[...,None]
    return Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8))
