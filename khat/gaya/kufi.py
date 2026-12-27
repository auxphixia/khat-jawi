"""Kufi awal: garis dasar tebal dan lurus, batang pendek berkepala serong, kepala bulat bermata kecil, kaf dan dal dua garis selari.

Bentuk dipelajari dari helaian al-Quran Kufi abad ke-8 hingga ke-9, Freer Gallery, F1930.62 (lihat KREDIT.md). Mushaf itu
hampir tiada titik huruf dan barisnya titik merah; di sini titik bulat dan baris biasa dipakai supaya teks Jawi boleh dibaca,
dan mata huruf dibuka sedikit lebih besar.
Unit terus: garis dasar dari y = -22 hingga 22, sambungan kanan di x = 0, puncak batang di y = -290.
"""
import math

import numpy as np
import shapely
from scipy.interpolate import CubicSpline
from shapely import affinity as af
from shapely.geometry import Point

from ..bentuk import Bentuk
from ..pena import St
from .mata import GayaPena, Pena

H, T, BATANG = 22, -290, 19         # separuh tebal garis dasar, puncak batang, separuh lebar batang
b = lambda *s, keluar=None, dasar=0, tx=0, dalam=None: Bentuk([q for a in s for q in (a if isinstance(a, list) else [a])], keluar and (keluar, 0), dasar, tx, dalam)


def tepi(*p, n=20):
    """satu tepi melalui titik p; '/' = bucu"""
    ruas, q = [], [p[0]]
    for a in p[1:]:
        if a == '/':
            ruas.append(q)
            q = [q[-1]]
        else:
            q.append(a)
    ruas.append(q)
    K = []
    for q in ruas:
        q = np.array(q, float)
        if len(q) == 1:
            continue
        if len(q) == 2:
            K.append(q[0] + (q[1] - q[0]) * np.linspace(0, 1, n)[:, None])
        else:
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T) ** .6)]
            K.append(CubicSpline(d, q)(np.linspace(0, d[-1], n * 2)))
    return np.concatenate(K)


def rata(k, n=60):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(k, axis=0).T))]
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, k[:, i]) for i in (0, 1)], -1)


def pita(a, c, x=0, y=0):
    """bentuk di antara dua tepi"""
    a, c = rata(tepi(*a)) + [x, y], rata(tepi(*c)) + [x, y]
    return St((a + c) / 2, (c - a) / 2)


def isi(*p, pusat, r=0, x=0, y=0):
    """bentuk penuh dengan satu mata bulat berjejari r di pusat"""
    a = tepi(*p) + [x, y]
    o = np.array(pusat, float) + [x, y]
    t = np.arctan2(*(a - o).T[::-1])
    c = o + r * np.stack([np.cos(t), np.sin(t)], -1)
    return St((a + c) / 2, (c - a) / 2)


def garis(x0, x1, y=0, kiri=0, kanan=0, t=H):
    """garis mendatar dari x0 (kanan) ke x1 (kiri); kiri/kanan = serong hujungnya"""
    return pita([(x0 + kanan, y - t), (x1 + kiri, y - t)], [(x0, y + t), (x1, y + t)])


def batang(x, atas=T, bawah=H, w=BATANG, s=30):
    """batang tegak, kepalanya serong dengan bucu tajam di kanan"""
    k = [St([(x, atas + s), (x, bawah)], [(-w, 0), (-w, 0)])]
    return k + [pita([(x + w, atas), (x + w * .1, atas + s * .62), (x - w, atas + s)], [(x + w, atas + s + 1), (x - w, atas + s + 1)])]


def gigi(x, atas, w=44):
    """gigi tirus seperti mata gergaji, sisi kanannya tegak"""
    return pita([(x, atas), (x - w * .34, atas * .62), (x - w, -H - 10)], [(x, H), (x - w, H)])


def cakera(x, y, r=60, mata=19):
    p = [(x + r * math.cos(t) * 1., y + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)]
    return isi(*p, pusat=(x + r * .06, y), r=mata)


def kotak(x, p, hujung=0, atas=-76):
    """dua garis selari yang bercantum di kanan: badan sad, ta, kaf dan dal"""
    k = 40
    return [pita([(x - 26, atas), '/', (x - p + hujung, atas)], [(x - 26, atas + k), '/', (x - p, atas + k)]),
            pita([(x - 25, atas), (x - 6, atas + 9), (x, atas + 34), '/', (x, H)], [(x - 25, atas + k), '/', (x - 40, atas + k), '/', (x - 40, H)])]


# ---------- alif, ba, gigi
def alif_t():
    return b(pita([(19, T), (19, -80), (24, -42), (40, -24), (62, -24), (84, -36)], [(-19, T + 30), (-19, -64), (-11, -8), (14, 18), (48, 10), (84, -36)]),
             pita([(19, T), (2, T + 18), (-19, T + 30)], [(19, T + 31), (-19, T + 31)]), tx=0)


def alif_h():
    return b(garis(2, -30), batang(-34, bawah=H + 6), tx=-34)


def gigi_a(): return b(gigi(0, -124), garis(0, -78), keluar=-78, tx=-14)
def gigi_m(): return b(garis(2, -96), gigi(-22, -96), keluar=-96, tx=-34)
def ba_t(): return b(gigi(0, -118), garis(0, -236, kiri=20), tx=-118)
def ba_h(): return b(garis(2, -262, kiri=20), gigi(-22, -96), tx=-140)


# ---------- nun, ya
# kaki di hujung bawah batang; hujung kirinya naik sedikit seperti mangkuk
kaki = lambda x, y, p=128: pita([(x + BATANG, y - 2 * H), (x - p * .5, y - 2 * H + 1), (x - p * .8, y - 2 * H - 8), (x - p, y - 2 * H - 44)], [(x + BATANG, y), '/', (x - p + 22, y), '/', (x - p, y - 2 * H - 44)])


def nun_t():
    # dalam mushaf lama kepalanya melengkung ke kiri; dengan titik di atas ia terbaca zai, jadi di sini giginya tegak dan titiknya di dalam
    return b(gigi(0, -136, 38), St([(-19, -20), (-19, 122)], [(-19, 0), (-19, 0)]), kaki(-19, 122), tx=-86)


def nun_h(): return b(garis(2, -24), gigi(-8, -112, 38), St([(-27, -20), (-27, 122)], [(-19, 0), (-19, 0)]), kaki(-27, 122), tx=-94)


balik = lambda x=0, hujung=44: pita([(x, -H), (x - 56, -H), (x - 106, -6), (x - 126, 46), (x - 100, 92), (x - 46, 104), '/', (x + hujung - 26, 104)],
                                    [(x, H), (x - 50, H), (x - 78, 32), (x - 84, 46), (x - 70, 58), (x - 40, 62), '/', (x + hujung, 62)])


def ya_t():
    """kepala terbuka ke kanan dan kaki lari ke kiri (seperti ya hujung على dalam helaian contoh), supaya tidak dibaca ha atau ain"""
    q = [(2, -146), (-34, -140), (-66, -116), (-72, -78), (-44, -50), (-10, -26), (2, 10), (-20, 46), (-66, 58), (-112, 52), (-150, 26)]
    w = np.interp(np.linspace(0, 1, 160), (0, .16, .3, .45, .62, .8, .93, 1), (12, 17, 20, 21, 22, 22, 15, 3))
    k = rata(tepi(*q), 160)
    d = np.gradient(k, axis=0)
    d = d[:, ::-1] * [1, -1] / np.hypot(*d.T)[:, None]
    return b(St(k, d * w[:, None]), tx=-70)


def ya_h(): return b(balik(2), tx=-62)


# ---------- jim: garis serong memotong garis dasar
serong = lambda x: pita([(x - 118, -138), (x - 84, -112), (x - 36, -52), (x + 6, H)], [(x - 142, -104), (x - 104, -80), (x - 66, -34), (x - 46, H)])
ekor_jim = lambda x: pita([(x + 6, H), (x - 40, H), (x - 84, 44), (x - 100, 88), (x - 78, 132), (x - 26, 146), (x + 70, 128)],
                          [(x, -H), (x - 60, -20), (x - 122, 20), (x - 146, 86), (x - 118, 154), (x - 40, 186), (x + 70, 128)])


def ha_a(): return b(serong(0), garis(6, -172), keluar=-172, tx=-60)
def ha_m(lebih=0): return b(serong(-24), garis(2, -196), keluar=-196, tx=-84)
def ha_h(lebih=0): return b(garis(2, -30), serong(-24), ekor_jim(-24), tx=-84, dalam=(-52, 84))
def ha_t(): return b(serong(0), ekor_jim(0), tx=-60, dalam=(-28, 84))


# ---------- dal, ra
condong = lambda x, atas=-150: pita([(x + 50, atas), (x - 4, -36)], [(x + 58, atas + 8), (x + 34, -36)])       # garis serong di hujung atas


def dal_t(): return b(kotak(0, 104, 8), garis(-20, -132, kiri=24), condong(-104, -146), tx=-60)
def dal_h(): return b(garis(2, -24), kotak(-14, 104, 8), garis(-20, -146, kiri=24), condong(-118, -146), tx=-74)


ekor_ra = lambda x: pita([(x, -30), (x, 20), (x - 14, 62), (x - 52, 86), (x - 116, 82)], [(x - 38, -30), (x - 40, 10), (x - 54, 32), (x - 76, 42), (x - 98, 40)])


def ra_t(): return b(pita([(0, -92), (0, -28)], [(-38, -62), (-38, -28)]), ekor_ra(0), tx=-20)
def ra_h(): return b(garis(2, -26), pita([(-14, -58), (-14, -28)], [(-52, -34), (-52, -28)]), ekor_ra(-14), tx=-34)


# ---------- sin, sad, ta
def sin_a(): return b(gigi(0, -120), gigi(-46, -106), gigi(-92, -96), garis(0, -174), keluar=-174, tx=-60)
def sin_m(): return b(garis(2, -194), gigi(-22, -106), gigi(-68, -100), gigi(-114, -94), keluar=-194, tx=-80)
turun = lambda x: [St([(x - 19, -20), (x - 19, 122)], [(-19, 0), (-19, 0)]), kaki(x - 19, 122, 140)]
def sin_t(): return b(gigi(0, -120), gigi(-46, -106), gigi(-92, -96, 38), garis(0, -110), turun(-92), tx=-60)
def sin_h(): return b(garis(2, -132), gigi(-22, -106), gigi(-68, -100), gigi(-114, -94, 38), turun(-114), tx=-80)


badan_sad = lambda x: kotak(x, 150) + [garis(x - 20, x - 170), gigi(x - 142, -118, 40)]


def sad_a(): return b(badan_sad(0), garis(-140, -238), keluar=-238, tx=-80)
def sad_m(): return b(garis(2, -30), badan_sad(-16), garis(-156, -254), keluar=-254, tx=-96)
def sad_t(): return b(badan_sad(0), turun(-142), tx=-80)
def sad_h(): return b(garis(2, -30), badan_sad(-16), turun(-158), tx=-96)


badan_ta = lambda x: kotak(x, 146) + [St([(x - 133, -76), (x - 133, H)], [(-17, 0), (-17, 0)])] + [pita([(x - 72, T), (x - 100, -76)], [(x - 108, T + 26), (x - 138, -60)])]


def ta_a(): return b(badan_ta(0), garis(-20, -210), keluar=-210, tx=-50)
def ta_m(): return b(garis(2, -30), badan_ta(-16), garis(-36, -226), keluar=-226, tx=-66)
def ta_t(): return b(badan_ta(0), garis(-20, -190, kiri=22), tx=-50)
def ta_h(): return b(garis(2, -30), badan_ta(-16), garis(-36, -206, kiri=22), tx=-66)


# ---------- ain
sabit = lambda x=0, y=0: pita([(x - 8, y - 142), (x - 52, y - 142), (x - 98, y - 112), (x - 106, y - 62), (x - 82, y - 16)], [(x - 22, y - 98), (x - 48, y - 98), (x - 62, y - 84), (x - 64, y - 62), (x - 44, y - 30)])
tiga = lambda x: isi((x + 4, -128), '/', (x - 108, -128), '/', (x - 52, -4), '/', (x + 4, -128), pusat=(x - 52, -90), r=16)


def ain_t(): return b(sabit(), ekor_jim(0), tx=-60)
def ain_a(): return b(sabit(), garis(10, -152), keluar=-152, tx=-56)
def ain_m(): return b(garis(2, -140), tiga(-16), keluar=-140, tx=-70)
def ain_h(): return b(garis(2, -30), tiga(-16), ekor_jim(-18), tx=-70)


# ---------- fa, qaf, wau: cakera di atas garis
leher = lambda x, y=-94, bawah=H: pita([(x + 1, y), (x, -40), '/', (x, bawah)], [(x - 34, y), (x - 38, -40), '/', (x - 38, bawah)])


def fa_a(): return b(cakera(-62, -96), leher(0), garis(0, -156), keluar=-156, tx=-62)
def fa_m(): return b(garis(2, -156), cakera(-78, -74), keluar=-156, tx=-78)
def fa_t(): return b(cakera(-62, -96), leher(0), garis(0, -258, kiri=20), tx=-62)
def fa_h(): return b(garis(2, -268, kiri=20), cakera(-78, -74), tx=-78)


def qaf_t(): return b(cakera(-62, -62), leher(0, -62, 122), kaki(-19, 122), tx=-62)
def qaf_h(): return b(garis(2, -120), cakera(-66, -62), leher(-4, -62, 122), kaki(-23, 122), tx=-66)


ekor_wau = lambda x, y=0: pita([(x, y - 60), (x - 2, y + 6), (x - 30, y + 52), (x - 92, y + 66), (x - 176, y + 40)], [(x - 22, y - 60), (x - 32, y - 8), (x - 54, y + 14), (x - 104, y + 22), (x - 176, y + 40)])


def wau_t(): return b(cakera(-62, -62), ekor_wau(0), tx=-62)
def wau_h(): return b(garis(2, -100), cakera(-66, -62), ekor_wau(-4), tx=-66)


# ---------- kaf, lam
badan_kaf = lambda x, p=190: kotak(x, p, 8) + [garis(x - 20, x - p - 6), condong(x - p, -206)]


def kaf_a(): return b(badan_kaf(0), garis(-180, -236), keluar=-236, tx=-90)
def kaf_m(): return b(garis(2, -30), badan_kaf(-16), garis(-196, -252), keluar=-252, tx=-106)
def kaf_t(): return b(badan_kaf(0), garis(-180, -226, kiri=28), tx=-90)
def kaf_h(): return b(garis(2, -30), badan_kaf(-16), garis(-196, -242, kiri=28), tx=-106)


def lam_a(): return b(batang(-19), garis(0, -92), keluar=-92, tx=-19)
def lam_m(): return b(garis(2, -112), batang(-38), keluar=-112, tx=-38)
def lam_t(): return b(batang(-19, bawah=98), kaki(-19, 98), tx=-30)
def lam_h(): return b(garis(2, -30), batang(-38, bawah=98), kaki(-38, 98), tx=-50)


# ---------- mim, ha
ekor_mim = lambda x: pita([(x, -20), (x - 40, -20), (x - 78, -8), (x - 126, 40)], [(x, H), (x - 40, 24), (x - 84, 36), (x - 126, 40)])


def mim_t(): return b(cakera(-56, -14, 56, 20), ekor_mim(-92), tx=-56)
def mim_a(): return b(cakera(-56, -14, 56, 20), garis(-94, -156), keluar=-156, tx=-56)
def mim_m(): return b(garis(2, -44), cakera(-80, -2, 56, 20), garis(-118, -164), keluar=-164, tx=-80)
def mim_h(): return b(garis(2, -44), cakera(-80, -2, 56, 20), ekor_mim(-116), tx=-80)


layar = lambda x, r=20: isi((x, -166), (x - 16, -128), (x - 52, -108), (x - 92, -80), (x - 118, -38), (x - 110, 4), (x - 76, 22), '/', (x, 22), '/', (x, -166), pusat=(x - 54, -40), r=r)


def belah(x):
    """ha di awal dan tengah: kubah tinggi berucu di kanan, matanya dibelah garis serong supaya tidak terbaca mim"""
    luar = np.array([(0, -214), (-12, -168), (-60, -146), (-110, -110), (-140, -52), (-128, 6), (-84, H), (0, H), (0, -214)], float)
    p, k = (-64, -56), .56
    dalam = (luar - p) * k + p
    dalam[0] = dalam[-1] = (-30, -112)
    jalan = lambda q: [*map(tuple, q[:7]), '/', tuple(q[7]), '/', tuple(q[8])]
    a, c = tepi(*jalan(luar)) + [x, 0], tepi(*jalan(dalam)) + [x, 0]
    return [St((a + c) / 2, (c - a) / 2), pita([(x - 26, -118), (x - 84, -6)], [(x - 48, -122), (x - 106, -10)])]


def he_a(): return b(belah(0), garis(-60, -196), keluar=-196, tx=-60)
def he_m(): return b(garis(2, -30), belah(-20), garis(-80, -216), keluar=-216, tx=-80)
def he_h(): return b(garis(2, -30), layar(-20), tx=-70)
def he_t(): return b(layar(0), tx=-50)


# ---------- lam-alif, hamzah
def la_t():
    return b(pita([(0, T), (0, -190), (-10, -120), (-48, -60), (-112, H)], [(-38, T + 30), (-38, -190), (-48, -130), (-84, -76), (-160, H)]),
             pita([(-122, T), (-122, -190), (-112, -130), (-76, -76), (0, H)], [(-160, T + 30), (-160, -190), (-150, -120), (-112, -60), (-48, H)]),
             garis(0, -160), tx=-80)


def la_h(): return b(garis(2, -30), [q.mv(-16, 0) for q in la_t().g], tx=-96)      # dua lengan yang bersilang, bukan dua batang tegak


def hamza_t(): return b(*[q.sc(.62) for q in (sabit(), garis(6, -150, kiri=20))], tx=-46)


def kehe_t(): return kaf_t()
def kehe_h(): return kaf_h()


class Kufi(GayaPena):
    pena = Pena(30, 72, 12, 1)
    EKOR = {'ra': 40, 'wau': 50, 'mim': 50, 'nun': 0, 'ya': 0}
    KEPALA = {'jim': 0}
    RAPAT, KATA, TEGAK = 34, 118, 50
    LEBIH = 0
    ATAS, BARIS, ALIF = -170, 760, (5.5, 7.5)
    TITIK, JAUH = 44, 120
    BAWAH = frozenset()
    GARIS = {'L': 100}
    BESAR = .84
    TANDA_K = .62

    def siap(s, strok):
        P = []
        for q in strok:
            a, c = q.c - q.h, q.c + q.h
            P.append(shapely.convex_hull(shapely.multipoints(np.stack([a[:-1], c[:-1], c[1:], a[1:]], 1))))
        u = shapely.union_all(shapely.buffer(np.concatenate(P), .6, quad_segs=1))
        return u.buffer(2, 5).buffer(-4.5, 5).buffer(2, 5)

    def sambung(s, x, y, L):
        return [garis(x + 1, x - L - 1, y)]

    def _sapu_bentuk(s, q):
        """angka dan tanda baca: garis sama tebal"""
        k = s.TINGGI_ANGKA
        G = []
        for a in q.g:
            a = a.sc(k)
            t = np.gradient(a.c, axis=0)
            t /= np.hypot(*t.T)[:, None] + 1e-9
            w = np.hypot(*a.h.T)
            G.append(St(a.c, np.stack([-t[:, 1], t[:, 0]], -1) * (np.clip(w / np.percentile(w, 85), .55, 1) * 15)[:, None]))
        return Bentuk(G, q.keluar, q.dasar, q.tx * k if q.tx else q.tx)

    def titik(s, x=0., y=0., k=1.):
        return Point(x, y).buffer(19 * k, 16)

    RUANG_TITIK = (1.42, 0)

    def rangka(s):
        return {
            'alif': (alif_t, None, None, alif_h), 'ba': (ba_t, gigi_a, gigi_m, ba_h), 'nun': (nun_t, gigi_a, gigi_m, nun_h),
            'ya': (ya_t, gigi_a, gigi_m, ya_h), 'jim': (ha_t, ha_a, ha_m, ha_h), 'dal': (dal_t, None, None, dal_h),
            'ra': (ra_t, None, None, ra_h), 'sin': (sin_t, sin_a, sin_m, sin_h), 'sad': (sad_t, sad_a, sad_m, sad_h),
            'to': (ta_t, ta_a, ta_m, ta_h), 'ain': (ain_t, ain_a, ain_m, ain_h), 'fa': (fa_t, fa_a, fa_m, fa_h),
            'qaf': (qaf_t, fa_a, fa_m, qaf_h), 'kaf': (kaf_t, kaf_a, kaf_m, kaf_h), 'lam': (lam_t, lam_a, lam_m, lam_h),
            'mim': (mim_t, mim_a, mim_m, mim_h), 'ha': (he_t, he_a, he_m, he_h), 'wau': (wau_t, None, None, wau_h),
            'kehe': (kehe_t, kaf_a, kaf_m, kehe_h), 'la': (la_t, None, None, la_h), 'hamza': (hamza_t, None, None, None)}


gaya = Kufi
