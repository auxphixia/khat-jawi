"""Titik, baris (harakat), tanda ihmal dan pengisi: bentuknya dan cara meletaknya di ruang kosong."""
import math

import numpy as np
from shapely import affinity as af
from shapely.ops import unary_union
from shapely.strtree import STRtree

from .huruf import titik
from .pena import N, shape

KELAS = {
    'titik': ('titik1', 'titik2', 'titik2v', 'titik3', 'titik3b', 'hamzah'),   # wajib: menentukan huruf
    'baris': ('fatha', 'kasra', 'sukun', 'dammah', 'tegak', 'syaddah', 'maddah', 'fathatan', 'kasratan', 'dammatan', 'wasla', 'tegakbawah', 'waukecil', 'yakecil', 'mimkecil'),   # bacaan
    'ihmal': ('mim', 'sin', 'ra', 'ha', 'kaf'),                  # duduk dekat hurufnya sendiri
    'pengisi': ('v', 'tirnak', 'tirnakb', 'halus', 'titikhalus'),                       # hiasan: sikit sahaja
}
KELAS_BAGI = {j: k for k, js in KELAS.items() for j in js}


# ---------- bentuk, dilukis dengan pena yang lebih nipis ----------
def _slash(x,y,L=215,w=11):
    """straight slash, about a third of the main pen, 26 degrees, all parallel; L = length across"""
    return [N([(L/2,-L*.245,w),(L*.2,-L*.095,w),(-L*.2,L*.1,w*.92),(-L*.5,L*.245,w*.5)],a0=70,n=90).mv(x,y)]
def _ra(x,y,k=1.):  # ihmal mark of ra: a small thin ra
    return [N([(4,-34,3),(12,-22,9),(13,-4,9),(4,16,8),(-14,32,5),(-32,40,2)],n=50).sc(k).mv(x,y)]
def _ha(x,y,k=1.): # small two-eyed ha, ihmal mark of ha
    return [N([(-4,-26,5),(12,-14,9),(18,2,8),(6,12,8),(-12,9,8),(-15,-6,8),(-3,-18,6),(5,-4,6),(4,10,6)],n=70).sc(k).mv(x,y)]
def _sukun(x,y,k=1.): return [N([(-3,-15,3),(8,-10,9),(14,3,9),(2,13,7),(-11,9,10),(-12,-4,8),(-3,-14,4)],n=60).sc(k).mv(x,y)]
def _dammah(x,y,k=1.): return [N([(0,-6,6),(-11,-13,8),(-8,-27,8),(5,-30,9),(12,-16,9),(8,8,9),(-8,36,7),(-36,62,2)],n=70).sc(k).mv(x,y)]
def _tegak(x,y,k=1.): return [N([(0,-26,12),(5,-4,11),(3,18,8),(-4,34,2)],n=50,a0=30).sc(k).mv(x,y)]
def _tirnak(x,y,k=1.,m=1): # hook
    s=N([(1,-36,3),(-5,-20,7),(-10,-2,12),(-9,14,15),(1,24,11),(11,17,6),(15,5,2)],n=60)
    if m<0:s=s.aff([[-1,0],[0,1]])
    return [s.sc(k).mv(x,y)]
def _tirfil(x,y,k=1.): # small v
    return [N([(-26,-12,15),(-15,-4,14),(-6,12,8),(-2,26,3)],n=40,a0=60).sc(k).mv(x,y),N([(-3,26,3),(-1,2,6),(7,-18,8),(19,-22,12),(28,-17,9)],n=50).sc(k).mv(x,y)]
def _sin(x,y,k=1.):
    return [N([(40,-14,8),(37,0,7),(28,3,8),(23,-6,4)],n=30).sc(k).mv(x,y),N([(23,-6,3),(17,5,8),(8,9,8),(-10,22,9),(-34,36,7),(-50,42,2)],n=50).sc(k).mv(x,y)]
def _mim(x,y,k=1.): return [N([(-10,-10,4),(0,-20,8),(12,-14,9),(8,-4,8),(-6,-3,8),(-9,14,7),(-4,42,2)],n=60).sc(k).mv(x,y)]
def _kaf(x,y,k=1.): return [N([(22,-34,9),(4,-22,8),(8,-12,8),(20,-4,9),(8,8,9),(-24,14,8),(-36,8,3)],n=70).sc(k).mv(x,y)]


def _gelombang(lebar=1.):
    return [N([(-62 * lebar, 2, 4), (-44 * lebar, -14, 14), (-18 * lebar, -14, 15), (8 * lebar, 2, 15), (34 * lebar, 6, 14), (62 * lebar, -14, 3)], n=90)]


def hamzah():
    """kepala ain kecil dan kaki condong; dipakai sebagai tanda dan sebagai huruf"""
    return [N([(22, -32, 3), (3, -37, 11), (-17, -23, 14), (-13, -5, 12), (4, 3, 8)], n=90),
            N([(36, -13, 4), (12, 1, 12), (-16, 14, 14), (-40, 20, 3)], n=90)]


def _syaddah():
    return [N([(40, -30, 4), (38, -4, 14), (20, 8, 15), (5, -8, 9), (2, -26, 3)], n=60), N([(2, -26, 3), (0, 0, 13), (-20, 12, 15), (-38, -2, 12), (-42, -30, 4)], n=60)]


SKALA = {'titik1': 1.14, 'titik2': 1.14, 'titik3': 1.14, 'sukun': 1.42, 'dammah': 1.25, 'v': 1.4, 'tirnak': 1.35,
         'sin': 1.2, 'mim': 1.35, 'ra': 1.25, 'tegak': 1.7, 'tegakbawah': 1.7, 'titik3b': 1.14, 'wasla': 1.1, 'waukecil': 1.2, 'yakecil': 1.2, 'mimkecil': 1.35}


def garis_tengah(jenis, k=1.):
    """tarikan satu tanda kecil sebelum dipenakan"""
    if jenis == 'wasla':
        return [s.sc(k) for s in [N([(34, 8, 3), (22, -14, 12), (4, -14, 13), (-2, 4, 13), (14, 14, 13), (30, 6, 9)], n=60), N([(4, 14, 12), (-22, 16, 14), (-44, 4, 4)], n=40)]]
    if jenis == 'tegakbawah':
        return _tegak(0, 0, k)
    if jenis == 'waukecil':
        return [N([(14, -6, 6), (-2, -4, 8), (-8, -18, 8), (4, -28, 10), (15, -16, 10), (14, 4, 10), (-4, 24, 9), (-30, 34, 3)], n=70).sc(k)]
    if jenis == 'yakecil':
        return [N([(24, -26, 3), (18, -10, 11), (-2, -4, 11), (10, 8, 9), (6, 22, 11), (-22, 24, 9), (-34, 8, 3)], n=70).sc(k)]
    if jenis == 'mimkecil':
        return _mim(0, 0, k)
    if jenis == 'tirnakb':
        return _tirnak(0, 0, k, -1)
    return {'sukun': _sukun, 'dammah': _dammah, 'tegak': _tegak, 'tirnak': _tirnak, 'ra': _ra, 'ha': _ha, 'v': _tirfil,
             'sin': _sin, 'mim': _mim, 'kaf': _kaf}[jenis](0, 0, k)


def rupa(jenis, k=1., v=0, L=215, w=14):
    """bentuk satu tanda di sekitar (0, 0)"""
    if jenis not in KELAS_BAGI:
        raise SystemExit(f"Tanda '{jenis}' tiada. Yang ada: {', '.join(KELAS_BAGI)}")
    k = k * SKALA.get(jenis, 1.)
    if jenis == 'titik1':
        return unary_union([titik(0, 0, k, v=v)])
    if jenis == 'titik2':
        return unary_union([titik(25.5 * k, -6.5 * k, k, v=v), titik(-25.5 * k, 6.5 * k, k, v=v + 1)])
    if jenis == 'titik2v':
        return unary_union([titik(10 * k, -26 * k, k, v=v), titik(-10 * k, 25 * k, k, v=v + 1)])
    if jenis == 'titik3':
        return unary_union([titik(26.5 * k, 15 * k, k, v=v), titik(-26.5 * k, 22 * k, k, v=v + 1), titik(2 * k, -28 * k, k, v=v + 2)])
    if jenis == 'titik3b':
        return unary_union([titik(26.5 * k, -20 * k, k, v=v), titik(-26.5 * k, -13 * k, k, v=v + 1), titik(-2 * k, 30 * k, k, v=v + 2)])
    if jenis == 'hamzah':
        g = shape([q.sc(k) for q in hamzah()], 1., add=2.5, close=.8, sig=3.)
        b = g.bounds
        return af.translate(g, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)
    if jenis in ('fathatan', 'kasratan'):
        return unary_union([rupa('fatha', L=L, w=w), af.translate(rupa('fatha', L=L, w=w), -6, 40)])
    if jenis == 'dammatan':
        a = rupa('dammah', k)
        return unary_union([a, af.translate(a, 46, -4)])
    if jenis in ('fatha', 'kasra'):
        q = _slash(0, 0, L, w)
    elif jenis == 'syaddah':
        q = [s.sc(k) for s in _syaddah()]
    elif jenis == 'maddah':
        q = [s.sc(k) for s in _gelombang()]
    else:
        q = garis_tengah(jenis, k)
    ringan = {'v': .7, 'tirnak': .8, 'dammah': .9}.get(jenis, 1.)
    return shape([s.w(ringan) for s in q], 1.0, add=3., close=.8, sig=3.)


def letak(huruf, tanda, gap=8, jauh=70):
    """letak setiap tanda sedekat mungkin dengan tempat yang diminta tanpa menyentuh dakwat lain.

    x diukur dari tengah kumpulan huruf bernombor 'h', y dari garis dasar.
    Pulangkan (tanda siap, amaran). Tanda yang tiada ruang ditinggalkan dan disebut dalam amaran.
    """
    dakwat = [g for _, g in huruf]
    siap, amaran = [], []
    for i, t in enumerate(tanda):
        if not 0 <= t['h'] < len(huruf):
            raise SystemExit(f"tanda[{i}] ({t['jenis']}): h = {t['h']}, tetapi hanya ada {len(huruf)} kumpulan (0 hingga {len(huruf) - 1})")
        b = huruf[t['h']][1].bounds
        x, y = (b[0] + b[2]) / 2 + t['x'], t['y']
        g = rupa(t['jenis'], **{k: t[k] for k in ('k', 'v', 'L', 'w') if k in t})
        T = STRtree(dakwat)
        ruang = t.get('gap', gap)
        dapat = None
        for r in np.arange(0, jauh, 3):
            n = min(max(1, int(r * 2)), 48)
            for a in np.linspace(0, 2 * math.pi, n, endpoint=False):
                p = (r * math.cos(a), r * math.sin(a))
                if len(T.query(af.translate(g, x + p[0], y + p[1]), predicate='dwithin', distance=ruang)) == 0:
                    dapat = p
                    break
            if dapat:
                break
        nama = f"tanda[{i}] {t['jenis']} pada kumpulan {t['h']} ({huruf[t['h']][0]})"
        if dapat is None:
            amaran.append(f'TIADA RUANG: {nama}')
            continue
        if math.hypot(*dapat) > 25:
            amaran.append(f'teranjak {math.hypot(*dapat):.0f} unit: {nama}')
        q = af.translate(g, x + dapat[0], y + dapat[1])
        siap.append((i, t['jenis'], q))
        dakwat.append(q)
    return siap, amaran
