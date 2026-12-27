"""Kumpulan huruf thuluth. Setiap fungsi pulangkan senarai goresan (St).

Ukuran di sini ialah ukuran lembaran latihan asal (34 = satu titik); selepas pena ditebalkan
(PEN dalam susun.py) satu titik jadi lebih kurang 58. y ke bawah.
Bentuk yang bukan dari lembaran (lukisan sendiri, minta khattat semak): mim(), dal(), ha(), lamalif(), nga dan pa.
"""
import math

from shapely import affinity as af
from shapely.geometry import Polygon

from .pena import F, N, St, bbox, chain, cutl, mv, np, rev

# ---------- huruf tunggal ----------
def alif(v=0,h=1.2,w=1.1,tail=True):
    a=N([(0,-2,3),(-1,18,15),(2,52,25),(9,108,28),(20,180,27),(31,242,26),(38,300,23),(39,344,17),(34,372,9),(23,393,2)])
    b=N([(2,24,8),(11,50,18),(22,76,12),(26,104,3)],n=50)
    if v==2:a,b=a.rot(-4),b.rot(-4)
    return [a.sc(h/1.2),b.sc(h/1.2)]
def titik(x,y,k=1.,r=20,v=0):
    s=19.5*k;e=[(-s,-s*.96),(s*1.02,-s),(s*.97,s),(-s*1.0,s*1.03)]
    p=[]
    for i in range(4):
        a=np.array(e[i]);b=np.array(e[(i+1)%4])
        for t in np.linspace(0,1,9)[:-1]:
            m=a+(b-a)*t;p.append(m*(1+.015*math.sin(math.pi*t)))
    g=af.rotate(Polygon(p),r+[0,4,-4,7][v%4],origin=(0,0));return af.translate(g,x,y).buffer(-1.6).buffer(1.6,6)
def dal(v=0):
    """dal by the 1863-64 dotted album: about 6.6 dots high, 4.8 wide; broad cut head, belly at mid height on the right,
    lower arm running down-left to a sharp heel, short flick up"""
    # nodes in dots: x from the left edge, y from the head
    if v==0:q=[(1.18,.62,.62),(1.62,1.12,.80),(2.35,1.66,.84),(3.15,2.0,.80),(3.95,2.40,.66),(4.46,2.98,.46),(4.42,3.55,.48),(3.85,4.18,.66),(2.95,4.80,.80),(1.95,5.42,.84),(1.02,5.88,.74),(.42,5.84,.40),(.24,5.42,.24),(.24,4.85,.15),(.30,4.35,.05)]
    if v==1:q=[(1.05,.62,.62),(1.50,1.14,.80),(2.25,1.70,.84),(3.10,2.05,.80),(3.90,2.48,.66),(4.36,3.05,.46),(4.30,3.58,.48),(3.72,4.16,.66),(2.80,4.72,.80),(1.85,5.24,.84),(1.0,5.60,.72),(.45,5.52,.38),(.28,5.10,.22),(.30,4.60,.14),(.36,4.15,.05)]
    if v==2:q=[(1.28,.62,.62),(1.70,1.10,.80),(2.42,1.62,.84),(3.22,1.98,.80),(4.0,2.40,.66),(4.48,3.0,.46),(4.42,3.58,.48),(3.85,4.22,.66),(2.95,4.86,.80),(1.98,5.46,.84),(1.10,5.84,.74),(.52,5.80,.40),(.32,5.38,.24),(.32,4.8,.15),(.40,4.25,.05)]
    k=50/1.3;P=[(x*50,y*50,w*k) for x,y,w in q];x,y=P[0][:2]
    kait=N([(x+2,y-10,6),(x+22,y+2,18),(x+40,y+14,12),(x+56,y+25,2)],n=60)
    return mv([N(P,a0=74),kait],0,-6.2*50)
def ha(k=1.):
    q=[(-13,-72,4),(4,-56,20),(28,-24,30),(36,8,25),(20,32,20),(-8,42,24),(-32,28,28),(-40,-2,21),(-30,-36,11),(-16,-62,7),(-13,-73,5)]
    return [N(q).sc(k)]
def lamalif():
    a,b=bilah();a=a.cut(None,(1058,410))
    a=chain(a,N([(1066,424,29),(1090,466,27),(1099,504,25),(1084,538,28),(1046,553,33),(1010,546,28),(988,534,18)]),r=12)
    al=N([(1154,138,1),(1151,164,13),(1147,190,21),(1136,246,26),(1114,328,27),(1080,412,26),(1036,482,24),(998,522,19),(972,542,12),(946,556,2)])
    return [a,b,al]
LA=1.17
def lamalifb():
    l=lamalif();o=1045
    f=lambda q:St(np.c_[o+(q.c[:,0]-o)*np.where(q.c[:,1]<470,1+(LA-1)*np.clip((470-q.c[:,1])/80,0,1),1.),q.c[:,1]],q.h)
    return [f(q) for q in l]
def hamza(k=.37):
    return [F('ain',0).sc(k,(480,460)),F('ain',1).cut(None,(418,531)).taper(0,40,.1).sc(k,(480,460))]
KW=[(728,512,12),(706,511,21),(680,506,25),(660,488,17),(657,466,13),(668,444,20),(690,432,28),(714,440,32),(731,464,32),(739,492,29),(740,520,18)]
def kepw(): # closed waw head as one loop, starts and ends at the neck
    return [N([(728,512,12),(706,511,21),(680,506,25),(660,488,17),(657,466,13),(668,444,20),(690,432,28),(714,440,32),(731,464,32),(739,492,29),(740,520,18)],n=300)]
def wau(v=0,neck=False):
    if v==2:   # short open tail, 1863-64 album leaf 5: about 2.5 dots past the head, 3 dots deep
        t=N([(728,496,16),(740,518,17),(738,548,17),(720,588,25),(682,628,33),(628,662,35),(570,689,26),(510,712,3)])
    elif v==1:
        t=chain(N([(728,496,16),(741,516,17),(738,548,16)]),F('mim',2).cut((676,582),None).mv(738-684,548-565),r=12)
    else:
        t=chain(N([(728,496,16),(739,516,16)]),F('wau',2).cut((736,536),(526,562)),r=9).taper(0,40,.12)
    l=[*kepw(),t]
    if neck:l.append(F('wau',1).cut((700,518),(778,484)))
    return l
def nun():
    return [chain(N([(1040,392,18),(1050,422,29),(1066,462,27),(1076,488,16)],a0=62),F('nun',1).cut((1078,505),(778,516)),r=10).taper(0,45,.12)]
def baend(): return chain(N([(415,470,8),(408,468,20)]),F('kafba',3).cut((392,466),(59,440)),r=8).taper(0,40,.12)
def gigi(x,y,k=1.):
    return N([(x+6,y-108*k,4),(x+10,y-86*k,22),(x+8,y-50*k,28),(x-3,y-18,28),(x-26,y+6,31)])
def tl(s,b=16): return s.taper(0,b,.1)
def bilah():
    return [N([(882,172,3),(887,190,16),(906,222,27),(940,270,29),(985,321,30),(1040,385,30),(1079,440,27),(1100,488,18),(1105,512,10),(1106,534,2)]),N([(892,196,8),(908,207,17),(924,219,11),(937,231,2)],n=50)]
# ---------- kumpulan bersambung ----------
def majlis():
    s1=tl(F('sin',1));s2=tl(F('sin',2));s3=F('sin',3).cut((1676,412),(1401,494)).taper(0,45,.12)
    b=F('sin',0).cut((1930,412),(1826,382))
    lam=rev(F('la',0).cut((1129,390),(1100,160))).mv(912,-22)
    turun=chain(lam,N([(2044,386,25),(2036,410,27)]),b.cut((1916,424),None).mv(104,-10),r=12)
    ek=N([(2380,318,20),(2328,345,30),(2256,391,33),(2180,428,34),(2112,446,32),(2068,430,27),(2046,392,20),(2036,340,12)])
    turun=St(np.c_[turun.c[:,0],np.where(turun.c[:,1]<395,395+(turun.c[:,1]-395)*1.2,turun.c[:,1])],turun.h)   # lam as tall as alif
    gy=N([(1932,342,3),(1937,358,16),(1937,382,23),(1932,404,25),(1926,420,18)])   # tooth of ya stands above the teeth of sin
    return [s1,s2,s3,tl(b),gy,tl(turun),ek]+mim(MIM)
MIM=1
def mim(v):
    """head of mim running into jim: a slanting loop with a sharp corner at the right, no neck"""
    bar=F('jim',1).mv(1224,-66).rot(5.5,(2158,302))
    if v==0: # open slanting loop, exit stroke crosses under it
        a=N([(2276,246,3),(2254,220,11),(2236,190,15),(2233,160,17),(2252,138,24),(2284,142,31),(2326,170,33)],a1=56)
        b=N([(2322,186,32),(2288,206,29),(2246,226,27),(2208,252,27),(2184,278,25)],a0=66)
    if v==1: # lower, flatter wedge
        a=N([(2256,232,4),(2243,218,11),(2226,195,15),(2224,170,17),(2246,152,24),(2284,157,31),(2331,181,34)],a1=62)
        b=N([(2328,193,33),(2288,212,29),(2248,231,27),(2212,254,27),(2191,277,28),(2182,296,17)],a0=62)
    if v==2: # nearly closed wedge
        a=N([(2240,230,4),(2226,206,14),(2232,180,22),(2260,164,30),(2294,168,34),(2332,186,34)],a1=60)
        b=N([(2328,198,32),(2286,212,30),(2244,232,28),(2206,258,28),(2184,280,25)],a0=66)
    return [bar,a,b]
def tila():
    t=chain(gigi(1360,520),F('la',0).cut((1288,535),(1100,160)),r=14)
    return [t,*bilah(),chain(N([(1132,415,8),(1127,446,9)]),F('la',2).cut((1121,482),None),r=10)]
def qaf_ra():
    q=cutl(F('qaf',0),(1796,526),(1684,512)).w(.88)
    ra=F('fara',0).cut((470,452),(263,470)).taper(0,40,.12).mv(1690-500,524-442)
    lam=rev(F('la',0).cut((1130,400),(1100,160))).mv(668,40)
    return [chain(lam,N([(1802,470,24),(1804,505,25)]),q,ra,r=11)]
def alqur(): return qaf_ra()
def far(): return [chain(N([(x-178,y-121,w) for x,y,w in KW[:-1]]+[(562,392,24)],n=300),F('fara',0).cut((556,412),(263,468)),r=9).taper(0,40,.12)]
def ain():
    return [F('ainmed',0).cut((250,404),None),F('ainmed',1).cut(None,(146,334)),N([(168,336,34,),(152,350,24),(130,361,22)],n=30)]
def ngkat():
    k=[N([(662,48,12),(659,72,10),(640,106,7),(606,154,2)]),N([(668,38,31),(600,51,30),(500,86,30),(400,126,30),(337,158,28),(300,186,21),(285,206,13),(281,224,7)],a0=70),
       N([(285,200,10),(285,216,21),(299,244,29),(330,289,32),(371,335,32),(420,379,31),(463,419,29),(491,456,21),(493,482,21),(474,505,30),(436,512,35),(414,482,20),(411,440,2)]),baend()]
    dx,dy=580,62
    a=F('ainmed',2).cut((160,346),(92,384))
    keluar=chain(a,N([(66,404,26),(30,432,30),(-20,450,34),(-70,448,34),(-112,430,24)]),r=8).taper(20,0,.35).mv(dx,dy)
    g=chain(gigi(250,410),F('ainmed',0).cut((178,434),(9,345)),r=14).mv(dx,dy)
    a1=chain(F('ainmed',1).cut((26,332),(112,320)),N([(138,324,32),(160,331,34),(172,336,36)],a1=82),r=10).w(.74).mv(dx,dy-3)
    return k+[g,a1,keluar]
def yar(v=0):
    if v==0:
        r=chain(F('raj',1).cut((140,474),(52,634)),N([(20,650,28),(-20,664,20),(-60,675,12),(-104,683,2)]),r=16)
        return [tl(chain(gigi(262,492),F('raj',0).cut((196,501),None),r=14)),r]
    return [chain(gigi(545,420,.9),F('fara',0).cut((470,450),(262,470)),r=16).taper(0,40,.12)]
def hadal(kd=.94,kb=.95):
    """ha: pointed head leaning right, about 3 dots along the back, two eyes; joined dal: tall arm (about 5 dots above the join), short base"""
    X=lambda p:(842+(p[0]-560)*.633,510+(p[1]-1405)*.633)
    P=lambda q,**k:N([(*X(p),p[2]) for p in q],**k)
    b1=P([(648,1126,18),(688,1172,30),(752,1217,33),(804,1268,32),(818,1326,26),(792,1376,28),(738,1384,34),(676,1370,33),(612,1364,27),(556,1392,24)],a0=70)
    b2=P([(654,1160,18),(610,1196,22),(578,1242,26),(572,1294,28),(590,1338,28),(634,1360,24),(676,1366,16)])
    b3=P([(646,1176,10),(676,1222,17),(688,1276,18),(684,1328,20),(664,1360,20)])
    d=chain(N([(*X((612,1366)),26),(*X((556,1392)),25),(812,516,28)]),F('fadal',0).cut((790,513),None),r=10)
    d=St(np.c_[d.c[:,0],np.where(d.c[:,1]<430,430+(d.c[:,1]-430)*kd,d.c[:,1])],d.h)
    e=F('fadal',1).cut(None,(521,488)).taper(0,40,.12);e=St((e.c-[712,440])*[kb,kb]+[712,440],e.h)
    return [b1,b2,b3,d,e]
def tuw(v=0):
    l=wau(v,True);l[0]=l[0].sc(1.03,(735,512));l[-1]=chain(gigi(836,468,.95),rev(l[-1]).cut(None,(727,506)).taper(0,14,.5),r=14);return l

def pendek(l,y0,k):
    """lower a tall group: positions above y0 are drawn in by k, pen width unchanged"""
    return [St(np.c_[s.c[:,0],np.where(s.c[:,1]<y0,y0+(s.c[:,1]-y0)*k,s.c[:,1])],s.h) for s in l]
def majlisp(L=0):
    """majlis with the sin drawn as one long sweep; L adds length to the sweep"""
    m=majlis();lam_on=m[5:]                      # ya tooth base .. mim
    P=[] ;b=m[3].mv(104,-10)
    sw=F('sinpj',0).cut((1500,425),None);bw=F('sinpj',1).cut(None,(903,496)).taper(12,45,.12)
    dx=1826+104-1700-60;dy=-8
    mul=F('sin',1).cut((1826,383),(1796,434)).mv(104,-10)
    c=sw.c.copy();k=(c[:,0]-1168)/(1500-1168);t=np.clip(k,0,1);c[:,0]+=L*t;sw=St(c,sw.h)
    sw=sw.mv(1880-(1500+L),438-425);bw=bw.mv(1880-(1500+L),438-425)
    tip=N([(1168,386,3),(1171,398,13),(1178,414,22),(1190,428,20)],n=40).mv(1880-(1500+L),13)
    return [tl(chain(mul,sw,r=16)),bw,tip]+lam_on
def ngkatp(s=1.,ky=.92,tilt=0):
    """ngkat with the kaf arm drawn out by s"""
    k=ngkat();
    for i in (0,1):
        q=k[i];c=q.c.copy();u=np.clip(c[:,0]-300,0,None)
        if i==0: c[:,0]+= (664-300)*(s-1); 
        else: c[:,0]+=u*(s-1)
        k[i]=St(c,q.h)
    q=k[3];x=q.c[:,0];r=400;k[3]=St(np.c_[np.where(x<r,r+(x-r)*TA,x),q.c[:,1]],q.h)   # bowl of ta
    return pendek(k,420,ky)
TA=.95
