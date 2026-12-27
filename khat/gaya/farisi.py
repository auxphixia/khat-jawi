"""Farisi (nasta'liq): kata menuruni garis dari kanan ke kiri, batang nipis condong, tarikan mendatar dan mangkuk tebal,
hujung tajam. Huruf terakhir duduk pada garis; huruf sebelumnya tergantung di atasnya.

Bentuk dipelajari dari panel Yesârîzâde Mustafa İzzet (m. 1849) dan helaian mufradat abad ke-19 di Library of Congress (KREDIT.md).
Nod dalam perseratus kecil: mata pena = 21, sambungan kanan di (0, 0). keluar membawa turunnya sekali.
"""
import numpy as np

from ..bentuk import Bentuk
from ..pena import St
from .mata import GayaPena, Pena

Z = 2.2
P = Pena(46, 58, 4, Z)
g = P.g


def b(*strok, keluar=None, dasar=0, tx=0, dalam=None):
    return Bentuk(list(strok), keluar and (keluar[0] * Z, keluar[1] * Z), dasar * Z, tx * Z, dalam and (dalam[0] * Z, dalam[1] * Z))


pucuk = lambda: g((2, -.5, .95), (-5, 0, .7), (-10, -9, .2))        # garis sambung yang naik jadi duri kecil


def alif_t():
    return b(g((18, -84, .2), (9, -64, .95), (4, -36), (-1, 0, .2)), tx=6)


def alif_h():
    return b(g((2, 0), (-8, 7), (-17, 5, .75), (-20, -12, .75), (-17, -48, .95), (-7, -82, .2)), dasar=8, tx=-14)


def ba_t():
    return b(g((0, -26, .22), (-8, -12, .75), (-32, -2), (-70, 2), (-106, -1), (-118, -4)), tx=-60)


def ba_h():
    return b(pucuk(), g((-10, -10, .2), (-15, 3, .8), (-38, 12), (-74, 15), (-108, 12), (-120, 9)), dasar=14, tx=-66)


def gigi_a():
    return b(g((5, -34, .2), (1, -18, .9), (-4, -4, .95), (-17, 4)), keluar=(-17, 4), tx=-3)


def gigi_m():
    return b(pucuk(), g((-10, -10, .2), (-12, 0, .8), (-18, 6), (-28, 8)), keluar=(-28, 8), tx=-13)


mangkuk = lambda x, y: g((x, y, .2), (x + 1, y + 16, .8), (x - 5, y + 46, .9), (x - 28, y + 73), (x - 57, y + 81), (x - 79, y + 67, .95),
                         (x - 87, y + 42, .8), (x - 79, y + 18, .5), (x - 67, y + 4, .2))


def nun_t():
    return b(mangkuk(0, -30), tx=-42)


def nun_h():
    return b(pucuk(), mangkuk(-10, -10), dasar=20, tx=-52)


def ya_t():
    return b(g((-2, -40, .5), (-13, -43, .85), (-22, -31), (-11, -17), (-5, -4, .9), (-13, 18), (-38, 36), (-66, 38), (-86, 22, .9), (-86, 0, .7), (-74, -20, .2)), tx=-46)


def ya_h():
    return b(g((2, 0), (-10, 4), (-17, 12, .9), (-10, 21, .85), (-14, 38, .9), (-37, 57), (-64, 60), (-85, 44, .9), (-87, 22, .7), (-77, 0, .2)), dasar=24, tx=-46)


kepala_jim = lambda x=0, y=0: g((-54, 1, .2), (-42, -12, .85), (-24, -13), (0, -2, .6), x=x, y=y)
mangkuk_jim = lambda x=0, y=0: g((0, -2, .5), (-20, 7, .45), (-41, 26, .6), (-52, 51, .85), (-45, 74), (-23, 85), (4, 78, .85), (28, 58, .25), x=x, y=y)
masuk_jim = lambda l: g((2, -.5, .95), (-13, 6, .55), (-33, 13 + l * .4, .5), (-50, 27 + l * .8, .4), (-57, 39 + l, .2))


def ha_a():
    return b(kepala_jim(), g((0, -2, .5), (-16, 7, .45), (-34, 18, .65), (-54, 25)), keluar=(-54, 25), tx=-24)


def ha_m(lebih=0):
    l = lebih / Z
    return b(masuk_jim(l), kepala_jim(-3, 38 + l), g((-3, 36, .5), (-19, 45, .45), (-37, 56, .65), (-57, 63), y=l), keluar=(-57, 63 + l), tx=-18)


def ha_h(lebih=0):
    l = lebih / Z
    return b(masuk_jim(l), kepala_jim(-3, 38 + l), mangkuk_jim(-3, 38 + l), dasar=54 + l, tx=-18, dalam=(-14, 80 + l))


def ha_t():
    return b(kepala_jim(), mangkuk_jim(), tx=-24, dalam=(-10, 42))


def dal_t():
    return b(g((-12, -44, .22), (-2, -31, .85), (-1, -17), (-13, -5, .9), (-34, 5, .3)), tx=-10)


def dal_h():
    return b(g((2, -.5, .95), (-10, 5, .9), (-20, 7, .8)), g((-12, -27, .2), (-17, -14, .6), (-20, 1, .9), (-28, 12, .9), (-45, 21, .75), (-66, 27, .15)), dasar=17, tx=-16)


def ra_t():
    return b(g((0, -38, .2), (-9, -21, .9), (-26, -6), (-42, 3, .75), (-62, 11, .15)), tx=-12)


def ra_h():
    return b(g((2, -.5, .95), (-8, 3, .95), (-16, 13, .8), (-23, 27, .8), (-38, 38, .85), (-64, 47, .15)), dasar=24, tx=-20)


# tiga gigi sin; setiap gigi lebih rendah daripada yang di kanannya
_sin = lambda x, y: [g((x, y, .2), (x - 3, y + 10, .85), (x - 11, y + 14, .95), (x - 14, y + 6, .2)),
                     g((x - 14, y + 5, .2), (x - 17, y + 16, .85), (x - 27, y + 21, .95), (x - 33, y + 12, .2))]


def sin_a():
    return b(g((1, -22, .2), (-3, -7, .85), (-11, 0, .95), (-15, -8, .2)), g((-15, -9, .2), (-18, 2, .85), (-28, 7, .95), (-34, -2, .2)),
             g((-34, -3, .2), (-38, 6, .8), (-49, 14, .95), (-60, 18)), keluar=(-60, 18), tx=-20)


def sin_m():
    return b(pucuk(), *_sin(-10, -10), g((-43, 1, .2), (-47, 10, .8), (-58, 18, .95), (-68, 21)), keluar=(-68, 21), tx=-28)


def sin_t():
    return b(g((1, -22, .2), (-3, -7, .85), (-11, 0, .95), (-15, -8, .2)), g((-15, -9, .2), (-18, 2, .85), (-28, 7, .95), (-34, -2, .2)), mangkuk(-34, -3), tx=-20)


def sin_h():
    return b(pucuk(), *_sin(-10, -10), mangkuk(-43, 1), dasar=28, tx=-28)


gelung = lambda x=0, y=0: g((-52, 3, .5), (-37, -14, .55), (-17, -28, .8), (-3, -25, .9), (-6, -10, .95), (-24, -1, .95), (-48, 3, .9), x=x, y=y)
masuk = lambda x, y: g((2, -.5, .95), (x, y))


def sad_a():
    return b(gelung(), g((-46, 3), (-53, 1, .8), (-57, -7, .2)), g((-57, -8, .2), (-60, 4, .85), (-74, 11)), keluar=(-74, 11), tx=-26)


def sad_m():
    return b(masuk(-30, 3), gelung(-4, 3), g((-50, 6), (-57, 4, .8), (-61, -4, .2)), g((-61, -5, .2), (-64, 7, .85), (-78, 14)), keluar=(-78, 14), tx=-30)


def sad_t():
    return b(gelung(), g((-46, 3), (-53, 1, .8), (-57, -7, .2)), mangkuk(-57, -8), tx=-26)


def sad_h():
    return b(masuk(-30, 3), gelung(-4, 3), g((-50, 6), (-57, 4, .8), (-61, -4, .2)), mangkuk(-61, -5), dasar=20, tx=-30)


tiang = lambda x=0, y=0: g((-25, -90, .2), (-34, -70, .95), (-39, -38), (-44, -3, .5), x=x, y=y)


def ta_a():
    return b(gelung(), tiang(), g((-46, 3), (-66, 7)), keluar=(-66, 7), tx=-14)


def ta_m():
    return b(masuk(-30, 3), gelung(-4, 3), tiang(-4, 3), g((-50, 6), (-70, 10)), keluar=(-70, 10), tx=-18)


def ta_t():
    return b(gelung(), tiang(), g((-46, 3), (-62, 3, .9), (-76, -1, .4)), tx=-14)


def ta_h():
    return b(masuk(-30, 3), gelung(-4, 3), tiang(-4, 3), g((-50, 6), (-66, 6, .9), (-80, 2, .4)), dasar=5, tx=-18)


mangkuk_ain = lambda x=0, y=0: g((-22, -13, .6), (-42, 5, .5), (-54, 31, .7), (-49, 56), (-27, 70), (0, 65, .85), (27, 45, .22), x=x, y=y)


def ain_t():
    return b(g((-10, -32, .4), (-21, -38, .8), (-32, -28, .9), (-24, -16, .9), (2, -26, .3)), mangkuk_ain(), tx=-18)


def ain_a():
    return b(g((-6, -28, .35), (-18, -35, .8), (-29, -26, .9), (-25, -11, .9)), g((2, -15, .25), (-16, -6, .85), (-34, 3, .95), (-48, 8)), keluar=(-48, 8), tx=-17)


def ain_m():
    return b(*tudung(), g((-6, -23, .85), (-15, -2, .85), (-36, 9)), keluar=(-36, 9), tx=-14)


def ain_h():
    return b(*tudung(), g((-6, -23, .85), (-14, -3, .7)), mangkuk_ain(8, 12), dasar=22, tx=-14)


KEPALA = ((-6, -13, .85), (-16, -13, .9), (-18, -25, .9), (-8, -33, .9), (0, -23, .9))
mata = lambda x=0, y=0: g((-7, -1, .7), (-4, -17, .8), (-15, -29, .8), (-27, -18, .8), (-23, 0, .7), (-14, 4, .6), x=x, y=y)      # fa, qaf: terbuka
tudung = lambda: [g((2, -.5, .95), (-9, -4, .85), (-17, -13, .8)), g((-29, -23, .45), (-17, -23, .95), (-3, -26, .85))]         # ain: penuh dan rata di atas


def fa_a():
    return b(g(*KEPALA, (-2, -8, .9), (-13, 2, .9), (-28, 7)), keluar=(-28, 7), tx=-8)


def fa_m():
    return b(g((2, -.5), (-30, 7)), mata(), keluar=(-30, 7), tx=-14)


def fa_t():
    return b(g(*KEPALA, (-2, -9, .85), (-16, 2, .95), (-46, 8), (-84, 9), (-112, 6), (-122, 3)), dasar=8, tx=-8)


def fa_h():
    return b(g((2, -.5), (-24, 6), (-54, 11), (-92, 12), (-118, 9), (-128, 6)), mata(), dasar=11, tx=-14)


ekor = lambda x, y: ((x, y, .85), (x - 7, y + 28, .9), (x - 30, y + 52), (x - 58, y + 58), (x - 79, y + 44, .95), (x - 85, y + 20, .8), (x - 77, y - 2, .5), (x - 66, y - 15, .2))


def qaf_t():
    return b(g(*KEPALA, *ekor(1, -4)), tx=-8)


KEPALA_H = ((2, -.5), (-8, 2, .9), (-20, 2, .9), (-26, -9, .9), (-17, -19, .9), (-8, -10, .9))


def qaf_h():
    return b(g(*KEPALA_H, *ekor(-6, 8)), dasar=20, tx=-15)


def wau_t():
    return b(g(*KEPALA, (-1, -8, .8), (-10, 6, .8), (-25, 15, .7), (-46, 21, .12)), tx=-8)


def wau_h():
    return b(g(*KEPALA_H, (-8, 7, .8), (-18, 21, .8), (-33, 30, .7), (-55, 36, .12)), dasar=16, tx=-15)


lengan = lambda x=0, y=0: g((70, -120, .2), (46, -103, .85), (18, -86, .95), (3, -77, .8), x=x, y=y)
badan = lambda x, y, *akhir: g((3, -78, .4), (-3, -60, .85), (-6, -32, .95), (-10, -11, .9), *akhir, x=x, y=y)
PERAHU = ((-22, 1, .95), (-52, 8), (-90, 9), (-116, 6), (-126, 3))


def kaf_a():
    return b(lengan(), badan(0, 0, (-22, 3)), keluar=(-22, 3), tx=0)


def kaf_m():
    return b(masuk(-22, 6), lengan(-4, 3), badan(-4, 3, (-22, 3)), keluar=(-26, 6), tx=-4)


def kaf_t():
    return b(lengan(), badan(0, 0, *PERAHU), dasar=8, tx=-60)


def kaf_h():
    return b(masuk(-22, 6), lengan(-4, 3), badan(-4, 3, *PERAHU), dasar=11, tx=-64)


def lam_a():
    return b(g((14, -90, .2), (4, -68, .92), (0, -34), (-4, -11, .85), (-18, 4)), keluar=(-18, 4), tx=0)


def lam_m():
    return b(masuk(-20, 6), g((8, -88, .2), (-2, -66, .92), (-6, -32), (-9, -9, .85), (-24, 7)), keluar=(-24, 7), tx=-6)


batang_lam = lambda x, y: g((13, -96, .2), (4, -74, .92), (1, -42), (-1, -6, .85), (-9, 26, .9), (-34, 51), (-63, 55), (-83, 38, .95), (-88, 14, .8), (-79, -9, .5), (-68, -22, .2), x=x, y=y)


def lam_t():
    return b(batang_lam(0, 0), tx=0)


def lam_h():
    return b(masuk(-9, 2), batang_lam(-6, 6), dasar=14, tx=-6)


def mim_t():
    return b(g((-14, -7, .9), (-13, -19, .9), (-3, -19, .9), (-2, -7, .95), (-16, 3, .95), (-32, 13, .75), (-40, 31, .45), (-42, 56, .35), (-43, 84, .14)), tx=-9)


def mim_a():
    return b(g((-13, -9, .9), (-13, -21, .9), (-3, -21, .9), (-2, -9, .95), (-13, 0, .9), (-27, 5)), keluar=(-27, 5), tx=-8)


def mim_m():
    return b(g((2, -.5, .95), (-7, 3, .85), (-3, 9, .95), (-9, 16, .95), (-17, 9, .9), (-30, 9)), g((-6, 2), (-30, 9)), keluar=(-30, 9), tx=-10)


def mim_h():
    return b(g((2, -.5, .95), (-8, 1, .85), (-2, 9, .95), (-12, 18, .95), (-30, 23, .9), (-45, 35, .6), (-51, 56, .42), (-53, 92, .14)), g((-8, 4), (-14, 14)), dasar=18, tx=-10)


def he_a():
    """dua mata yang terbuka, tarikan nipis"""
    return b(g((-22, -54, .2), (-11, -40, .7), (-1, -20, .85), (-6, -4, .9), (-22, 1, .8), (-37, -4, .5), (-40, -16, .45), (-29, -28, .5), (-18, -22, .5), (-16, -4, .45)), g((-8, -2, .9), (-28, 3, .9), (-50, 11)), keluar=(-50, 11), tx=-19)


def he_m():
    """garis turun ke satu hujung, naik semula jadi lengkung, lalu terus ke kiri"""
    return b(g((2, -.5, .95), (-6, 8, .6), (-11, 25, .2)), g((-11, 25, .2), (-8, 8, .7), (-14, -3, .9), (-26, 1, .95), (-44, 13)), keluar=(-44, 13), tx=-18)


def he_h():
    return b(g((2, -.5, .95), (-10, 8, .95), (-22, 9), (-32, 0, .9), (-44, 2, .8), (-60, 18, .15)), dasar=12, tx=-22)


def he_t():
    return b(g((-18, -48, .3), (-5, -35, .8), (-1, -17, .9), (-12, -4, .9), (-27, -7, .75), (-26, -23, .5), (-15, -42, .35)), tx=-14)


def la_t():
    return b(g((0, -98, .2), (-9, -72, .92), (-13, -38, .92), (-22, -13, .9), (-36, -2), (-46, -4, .5)), g((-24, -92, .2), (-34, -68, .92), (-39, -34, .92), (-45, -5, .4)), tx=-20)


def la_h():
    return b(masuk(-16, 4), g((6, -90, .2), (-3, -64, .92), (-7, -30, .92), (-15, -4, .9), (-29, 8), (-39, 6, .5)), g((-17, -84, .2), (-27, -60, .92), (-32, -26, .92), (-38, 5, .4)), dasar=8, tx=-14)


def hamza_t():
    return b(g((-6, -38, .25), (-16, -44, .7), (-25, -34, .75), (-17, -25, .7), (0, -30, .3)), g((-14, -26, .5), (-24, -14, .7), (-42, -6, .2)), tx=-14)


def _turunkan(q, k):
    """condongkan garis sambung ke bawah kiri: y bertambah mengikut jarak dari sambungan kanan"""
    st = [St(np.c_[a.c[:, 0], a.c[:, 1] - k * a.c[:, 0]], a.h) for a in q.g]
    return Bentuk(st, (q.keluar[0], q.keluar[1] - k * q.keluar[0]), q.dasar, q.tx, q.dalam)


class Farisi(GayaPena):
    pena = P
    EKOR = {'ra': 90, 'wau': 75, 'mim': 40, 'dal': 45, 'nun': 40, 'sin': 40, 'sad': 40, 'qaf': 40, 'ya': 40, 'lam': 40, 'ba': 30, 'fa': 30, 'kaf': 30, 'kehe': 30, 'ha': 40}
    KEPALA = {'kaf': 140, 'kehe': 140, 'jim': 40, 'alif': 20, 'lam': 20}
    RAPAT, KATA, TEGAK, LEBIH = 22, 70, 40, 50
    ATAS, BARIS, ALIF, TITIK, JAUH = -110, 640, (3, 5), 46, 80
    BAWAH = {'ha', 'mim'}
    BESAR = 1.35
    GARIS = {'L': 90}
    TITIK_K, TANDA_K = .84, .34
    RUANG_TITIK = (1.42, .16)
    TINGGI_ANGKA, TANDA_BESAR = .6, .85

    TURUN = .17         # setiap huruf yang bersambung ke kiri diturunkan sebanyak ini lagi; batang tetap tegak

    def rangka(s):
        turun = lambda f: f and (lambda *a: _turunkan(f(*a), s.TURUN))
        return {r: (a, turun(c), turun(d), e) for r, (a, c, d, e) in s._huruf().items()}

    def _huruf(s):
        return {
            'alif': (alif_t, None, None, alif_h), 'ba': (ba_t, gigi_a, gigi_m, ba_h), 'nun': (nun_t, gigi_a, gigi_m, nun_h),
            'ya': (ya_t, gigi_a, gigi_m, ya_h), 'jim': (ha_t, ha_a, ha_m, ha_h), 'dal': (dal_t, None, None, dal_h),
            'ra': (ra_t, None, None, ra_h), 'sin': (sin_t, sin_a, sin_m, sin_h), 'sad': (sad_t, sad_a, sad_m, sad_h),
            'to': (ta_t, ta_a, ta_m, ta_h), 'ain': (ain_t, ain_a, ain_m, ain_h), 'fa': (fa_t, fa_a, fa_m, fa_h),
            'qaf': (qaf_t, fa_a, fa_m, qaf_h), 'kaf': (kaf_t, kaf_a, kaf_m, kaf_h), 'lam': (lam_t, lam_a, lam_m, lam_h),
            'mim': (mim_t, mim_a, mim_m, mim_h), 'ha': (he_t, he_a, he_m, he_h), 'wau': (wau_t, None, None, wau_h),
            'kehe': (kaf_t, kaf_a, kaf_m, kaf_h), 'la': (la_t, None, None, la_h), 'hamza': (hamza_t, None, None, None)}


gaya = Farisi
