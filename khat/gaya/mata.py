"""Mata pena rata: lebar dan sudut tetap, hanya jalannya berubah. Tebal nipis huruf datang sendiri dari arah tarikan.

Nod: (x, y) atau (x, y, tekan) atau (x, y, tekan, pusing). tekan 1 = seluruh mata pena menyentuh kertas, .3 = satu sudut
sahaja (hujung tirus). pusing = darjah tambahan pada sudut pena. '/' = bucu: arah bertukar tanpa lengkung.
"""
import math

import numpy as np
import shapely
from scipy.interpolate import CubicSpline, PchipInterpolator
from shapely import affinity as af
from shapely.geometry import Polygon
from shapely.ops import unary_union

from .. import bentuk as B
from ..pena import St, halus
from . import Gaya


class Pena:
    def __init__(s, lebar=46., sudut=60., tebal=5., skala=4.):
        """lebar mata pena, sudutnya dari garis mendatar, tebal hujung pena, skala nod -> unit"""
        s.lebar, s.sudut, s.tebal, s.skala = lebar, sudut, tebal, skala

    def mata(s, k=1., pusing=0.):
        t = np.radians(s.sudut + pusing)
        return np.stack([np.cos(t), -np.sin(t)], -1) * (np.asarray(k) * s.lebar / 2)[..., None]

    def g(s, *nod, x=0., y=0., k=1.):
        """satu tarikan; x, y = anjakan dalam unit nod, k = pembesaran jalan"""
        C, H, potong = [], [], [[]]
        for p in nod:
            if p == '/':
                potong.append([potong[-1][-1]])
            else:
                potong[-1].append((*p, 1., 0.)[:4] if len(p) == 2 else (*p, 0.)[:4])
        for q in potong:
            q = np.array(q, float)
            p = (q[:, :2] * k + [x, y]) * s.skala
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T) ** .5)]
            n = max(8, int(np.hypot(*np.diff(p, axis=0).T).sum() / 4))
            t = np.linspace(0, d[-1], n)
            C.append(CubicSpline(d, p)(t) if len(q) > 2 else p[0] + (p[1] - p[0]) * np.linspace(0, 1, n)[:, None])
            H.append(s.mata(np.clip(PchipInterpolator(d, q[:, 2])(t), .05, 1.4), PchipInterpolator(d, q[:, 3])(t)))
        return St(np.concatenate(C), np.concatenate(H))

    def sapu(s, st, rujuk=None, had=.12, k=1.):
        """lukis semula satu garis tengah dengan pena ini; tirus asalnya kekal"""
        w = np.hypot(*st.h.T)
        f = np.clip(w / (rujuk or np.percentile(w, 85)), had, 1) * k
        return St(st.c, s.mata(f))

    def siap(s, strok, licin=4.):
        """gabung tarikan jadi satu bentuk"""
        P = []
        for q in strok:
            a, b = q.c - q.h, q.c + q.h
            P.append(shapely.convex_hull(shapely.multipoints(np.stack([a[:-1], b[:-1], b[1:], a[1:]], 1))))
        u = shapely.union_all(shapely.buffer(np.concatenate(P), s.tebal / 2, quad_segs=2))
        u = u.buffer(2.5, 6).buffer(-3, 6).buffer(.5, 4)
        return halus(u, licin, ang=30) if licin else u




class GayaPena(Gaya):
    """jenis khat yang semua hurufnya disapu dengan satu mata pena rata"""
    pena = Pena()
    halusan = 4.
    TANDA_K = .42           # pena baris berbanding pena huruf
    RUANG_TITIK = (1.36, .2)    # jarak dan beza tinggi dua titik, dalam lebar pena
    DUA, TIGA = 'titik', 'titik'    # 'sengkang' dan 'topi' bagi gaya yang mencantum titiknya

    def __init__(s, nama=''):
        s.nama = nama
        asal = lambda D: {c: (lambda f=f: s._sapu_bentuk(f())) for c, f in D.items()}
        s.ANGKA = {**asal(B.ANGKA), **s.angka()}
        s.BACA = {**asal(B.BACA), **s.baca()}
        s.RANGKA = s.rangka()

    def rangka(s):
        raise NotImplementedError

    def angka(s):
        return {}

    def baca(s):
        return {}

    def _sapu_bentuk(s, b):
        k = s.TINGGI_ANGKA
        g = [s.pena.sapu(q.sc(k), max(6, 24 * k)) for q in b.g]
        return B.Bentuk(g, b.keluar, b.dasar, b.tx * k if b.tx else b.tx)

    TINGGI_ANGKA = .8

    def siap(s, strok):
        return s.pena.siap(strok, s.halusan)

    def sambung(s, x, y, L):
        """sambungan yang dipanjangkan: sedikit melendut, seperti tarikan tangan"""
        z, d = s.pena.skala, min(6., L / 26)
        if L < 60:
            return [s.pena.g((x / z, y / z), ((x - L) / z, y / z))]
        return [s.pena.g((x / z, y / z), ((x - L * .25) / z, (y + d * .8) / z), ((x - L * .5) / z, (y + d) / z), ((x - L * .75) / z, (y + d * .8) / z), ((x - L) / z, y / z))]

    # ---------- titik dan baris ----------
    def titik(s, x=0., y=0., k=1.):
        """mata pena ditekan dan ditarik selebar dirinya sendiri: petak condong"""
        w = s.pena.lebar * s.TITIK_K * k / 2
        t = math.radians(s.pena.sudut)
        u, v = np.array([math.cos(t), -math.sin(t)]) * w, np.array([math.sin(t), math.cos(t)]) * w
        return Polygon([u + v + [x, y], u - v + [x, y], -u - v + [x, y], -u + v + [x, y]]).buffer(-2).buffer(3, 5)

    TITIK_K = .86

    def rupa(s, jenis, k=1., v=0, L=104, w=14, tekan=1., **_):
        W = s.pena.lebar * s.TITIK_K
        dx, dy = s.RUANG_TITIK[0] * W / 2, s.RUANG_TITIK[1] * W / 2
        if jenis == 'titik1':
            return s.titik(k=k)
        if jenis == 'titik2':
            return s.sengkang(k) if s.DUA == 'sengkang' else unary_union([s.titik(dx * k, -dy * k, k), s.titik(-dx * k, dy * k, k)])
        if jenis in ('titik3', 'titik3b'):
            if s.TIGA == 'topi':
                return s.topi(k, jenis == 'titik3b')
            t = 1 if jenis == 'titik3' else -1
            h = W * .56 * k * t
            return unary_union([s.titik(dx * k, h - dy * k, k), s.titik(-dx * k, h + dy * k, k), s.titik(0, -h, k)])
        kecil = Pena(s.pena.lebar * s.TANDA_K * tekan, s.pena.sudut, 5 if tekan == 1 else 4, 1)
        g = s.tanda_kecil(jenis, kecil, L)
        if g is None:
            g = [kecil.sapu(q.sc(s.TANDA_BESAR)) for q in _pusat(jenis, k)]
        g = shapely.union_all([kecil.siap(g, 3.)])
        b = g.bounds
        return af.translate(g, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)

    TANDA_BESAR = 1.

    def tanda_kecil(s, jenis, p, L):
        """fathah dan kasrah; gaya lain boleh menggantikannya"""
        a = [(L / 2, -L * .22, .9), (0, 0, 1), (-L / 2, L * .2, .35)]
        if jenis in ('fatha', 'kasra'):
            return [p.g(*a)]
        if jenis in ('fathatan', 'kasratan'):
            return [p.g(*a), p.g(*a, x=-5, y=36)]

    def sengkang(s, k):
        """dua titik yang dicantum jadi satu tarikan pendek"""
        w = s.pena.lebar * k
        return s.pena.siap([Pena(s.pena.lebar * .8 * k, s.pena.sudut, 4, 1).g((w * .62, -w * .12), (-w * .62, w * .14))], 3.)

    def topi(s, k, bawah=False):
        """tiga titik yang dicantum jadi bentuk topi"""
        w, t = s.pena.lebar * k, -1 if bawah else 1
        p = Pena(s.pena.lebar * .7 * k, s.pena.sudut, 4, 1)
        return p.siap([p.g((w * .8, w * .42 * t, .7), (w * .1, -w * .42 * t), '/', (-w * .75, w * .5 * t, .7))], 3.)


def _pusat(jenis, k):
    """garis tengah tanda kecil, sama untuk semua gaya; mata pena yang membezakannya"""
    from .. import tanda as T
    k = k * T.SKALA.get(jenis, 1.)
    if jenis == 'hamzah':
        return [q.sc(k) for q in T.hamzah()]
    if jenis == 'syaddah':
        return [q.sc(k) for q in T._syaddah()]
    if jenis == 'maddah':
        return [q.sc(k) for q in T._gelombang()]
    if jenis == 'dammatan':
        a = _pusat('dammah', 1.)
        return a + [q.mv(46, -4) for q in a]
    return T.garis_tengah(jenis, k)
