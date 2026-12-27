"""Enjin pena: satu goresan ialah jalur yang disapu mata pena, disimpan sebagai garis tengah dan separuh mata pena.

St  = satu goresan        F(nama,i) = goresan dari data/strok.json
N() = goresan lukisan sendiri dari titik (x, y, lebar)      chain() = sambung goresan jadi satu tarikan
shape() = gabung goresan jadi satu bentuk siap              Koordinat: y ke bawah.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, CubicSpline, PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from shapely import affinity as af
from shapely.geometry import Polygon
from shapely.ops import unary_union

DATA = Path(__file__).resolve().parent.parent / 'data' / 'strok.json'
_strok = {}


def _load(n):
    if not _strok:
        for k, v in json.loads(DATA.read_text()).items():
            _strok[k] = [(np.array(s['pusat']), np.array(s['pena']), s['titik']) for s in v]
    return _strok[n]


class St:
    """c: centre (n,2), h: half edge vector (n,2)"""
    def __init__(s,c,h): s.c=np.array(c,float);s.h=np.array(h,float)
    def mv(s,dx,dy): return St(s.c+[dx,dy],s.h)
    def sc(s,k,o=(0,0)): return St((s.c-o)*k+o,s.h*k)
    def aff(s,M): M=np.array(M,float);return St(s.c@M.T,s.h@M.T)
    def warp(s,f):
        a=f(s.c-s.h);b=f(s.c+s.h);return St((a+b)/2,(b-a)/2)
    def rot(s,deg,o=(0,0)):
        t=math.radians(deg);M=np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]])
        return St((s.c-o)@M.T+o,s.h@M.T)
    def cut(s,p0=None,p1=None):
        i=0 if p0 is None else int(np.hypot(*(s.c-p0).T).argmin());j=len(s.c)-1 if p1 is None else int(np.hypot(*(s.c-p1).T).argmin())
        return St(s.c[i:j+1],s.h[i:j+1])
    def taper(s,a=0,b=0,m=.12):
        """thin the first a / last b units of length to a point"""
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(s.c,axis=0).T))];L=d[-1];k=np.ones(len(d))
        if a:k*=np.clip(m+(1-m)*(d/a),0,1)**.8
        if b:k*=np.clip(m+(1-m)*((L-d)/b),0,1)**.8
        return St(s.c,s.h*k[:,None])
    def w(s,g): return St(s.c,s.h*g)
    def poly(s,gain=1.,add=0.):
        w=np.hypot(*s.h.T)*2+1e-6
        t=np.clip((w-9)/16,0,1);t=t*t*(3-2*t);k=1+(gain-1)*t+add/w
        h=s.h*k[:,None];a=s.c-h;b=s.c+h
        q=[]
        for i in range(len(a)-1):
            p=Polygon([a[i],a[i+1],b[i+1],b[i]])
            if not p.is_valid:p=p.convex_hull if p.area<1 else p.buffer(0) 
            q.append(Polygon([a[i],a[i+1],b[i+1],b[i]]).convex_hull)
        return unary_union([x.buffer(.35,2) for x in q if x.area>0])
def F(n,i,N=None):
    c,h,m=_load(n)[i];K=len(c);N=N or max(140,2*m)
    t=np.r_[[0]*3,np.linspace(0,1,K-2),[1]*3];s=np.linspace(0,1-1e-9,N)
    return St(BSpline(t,c,3)(s),BSpline(t,h,3)(s)*1.0)
def N(nodes,n=240,a0=None,a1=None):
    """own stroke from nodes (x,y,width[,edge angle deg])"""
    q=np.array([p[:3] for p in nodes],float);p=q[:,:2]
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T)**.5)];s=np.linspace(0,d[-1],n)
    cs=CubicSpline(d,p);c=cs(s);w=gaussian_filter1d(PchipInterpolator(d,q[:,2])(s),n/45,mode='nearest');g=cs(s,1);g/=np.hypot(*g.T)[:,None]+1e-9
    h=np.c_[-g[:,1],g[:,0]]*w[:,None]/2
    def fix(i,ang,rng):
        u=np.array([math.cos(math.radians(ang)),-math.sin(math.radians(ang))])
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];L=L if i==0 else L[-1]-L
        k=np.clip(1-L/rng,0,1);k=k*k*(3-2*k)
        hh=np.hypot(*h.T);uu=u*np.sign((h@u)+1e-9)[:,None]
        # keep perpendicular width while turning the edge
        v=h/hh[:,None]*(1-k[:,None])+uu*k[:,None];v/=np.hypot(*v.T)[:,None]
        nrm=np.c_[-g[:,1],g[:,0]];cosn=np.abs((v*nrm).sum(1)).clip(.45);h[:]=v*(hh/cosn)[:,None]
    if a0 is not None:fix(0,a0,np.max(q[:,2])*1.3)
    if a1 is not None:fix(-1,a1,np.max(q[:,2])*1.3)
    return St(c,h)
def halus(g,sig=9.,step=1.5,ang=38):
    """fair every outline: smooth along the edge, leaving true corners sharp"""
    out=[]
    def ring(r):
        c=np.array(r.coords)[:-1]
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[c,c[:1]],axis=0).T))];L=d[-1]
        if L<14:return None
        n=max(24,int(L/step));t=np.linspace(0,L,n,endpoint=False);cc=np.r_[c,c[:1]]
        p=np.c_[np.interp(t,d,cc[:,0]),np.interp(t,d,cc[:,1])]
        k=max(2,int(4.5/step));a=p-np.roll(p,k,0);b=np.roll(p,-k,0)-p
        th=np.degrees(np.abs(np.arctan2(a[:,0]*b[:,1]-a[:,1]*b[:,0],(a*b).sum(1))))
        q=[i for i in range(n) if th[i]>ang and th[i]>=max(th[(i+m)%n] for m in range(-k,k+1))]
        Q=[]
        for i in q:
            if not Q or i-Q[-1]>k:Q.append(i)
        if not Q:
            s2=min(sig,L/30)/step;return gaussian_filter1d(p,s2,axis=0,mode='wrap')
        o=[]
        for u,i in enumerate(Q):
            e=Q[(u+1)%len(Q)];m=(e-i)%n or n;seg=p[(i+np.arange(m+1))%n]
            s2=min(sig,m*step/7)/step
            if len(seg)>4:
                # odd reflection keeps end points and end directions
                x=2*seg[0]-seg[1:][::-1];y=2*seg[-1]-seg[:-1][::-1]
                f=gaussian_filter1d(np.r_[x,seg,y],s2,axis=0)[len(x):len(x)+len(seg)]
                f[0],f[-1]=seg[0],seg[-1];seg=f
            o.append(seg[:-1])
        return np.concatenate(o)
    for p in geoms(g):
        e=ring(p.exterior)
        if e is None:continue
        P=Polygon(e).buffer(0)
        for h in p.interiors:
            r=ring(h)
            if r is not None:P=P.difference(Polygon(r).buffer(0))
        out.append(P)
    return unary_union(out)
def shape(sts,gain=1.,add=0.,close=2.2,sig=13.):
    u=unary_union([s.poly(gain,add) for s in sts])
    u=u.buffer(close,8).buffer(-close,8).buffer(-.5,6).buffer(.5,6)
    return halus(u,sig).buffer(-.6,6).buffer(.6,6)
def mv(l,dx,dy): return [s.mv(dx,dy) for s in l]
def bbox(l):
    a=np.concatenate([np.r_[s.c-s.h,s.c+s.h] for s in l]);return (*a.min(0),*a.max(0))
def geoms(g): return [g] if g.geom_type=='Polygon' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='Polygon']
def pathd(g,nd=1):
    g=g.simplify(.06)
    o=[]
    for p in geoms(g):
        for r in [p.exterior,*p.interiors]:
            c=np.array(r.coords)[:-1];o.append('M'+'L'.join(f'{x:.{nd}f} {y:.{nd}f}' for x,y in c)+'Z')
    return ''.join(o)
def rev(s): return St(s.c[::-1],-s.h[::-1])
def cutl(s,p0,p1):
    """cut where p1 is looked up on the last pass, p0 on the first"""
    d0=np.hypot(*(s.c-p0).T);d1=np.hypot(*(s.c-p1).T);n=len(s.c)
    i=int(d0[:n//3].argmin());j=n//2+int(d1[n//2:].argmin());return St(s.c[i:j+1],s.h[i:j+1])
def _res(s,step=2.):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(s.c,axis=0).T)+1e-9)];t=np.linspace(0,d[-1],max(4,int(d[-1]/step)))
    f=lambda y:np.c_[np.interp(t,d,y[:,0]),np.interp(t,d,y[:,1])];return f(s.c),f(s.h)
def chain(*parts,r=12,step=2.):
    """one continuous stroke through consecutive parts; smooths only near the joints"""
    gf=gaussian_filter1d
    C=[];H=[];J=[];n=0
    for s in parts:
        c,h=_res(s,step)
        if C:
            if (H[-1][-1]@h[0])<0:h=-h
            g=np.hypot(*(c[0]-C[-1][-1]));k=int(g/step)
            if k>1:
                t=np.linspace(0,1,k+1)[1:-1,None];p0,p1=C[-1][-1],c[0]
                v0=C[-1][-1]-C[-1][-3];v0=v0/np.hypot(*v0)*g;v1=c[2]-c[0];v1=v1/np.hypot(*v1)*g
                e=(2*t**3-3*t**2+1)*p0+(t**3-2*t**2+t)*v0+(-2*t**3+3*t**2)*p1+(t**3-t**2)*v1
                C.append(e);H.append(H[-1][-1]*(1-t)+h[0]*t);n+=len(e);J.append(n-len(e)//2)
            else:J.append(n)
        C.append(c);H.append(h);n+=len(c)
    C=np.concatenate(C);H=np.concatenate(H);w=np.zeros(n);i=np.arange(n)
    for j in J:w=np.maximum(w,np.clip(1.6-np.abs(i-j)*step/(2.2*r),0,1))
    w=(w*w*(3-2*w))[:,None];sg=r/step
    return St(C*(1-w)+gf(C,sg,axis=0,mode='nearest')*w,H*(1-w)+gf(H,sg,axis=0,mode='nearest')*w)
