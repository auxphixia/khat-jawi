"""Riq'ah: tulisan harian. Huruf pendek dan tebal, sin hampir tanpa gigi, dua titik jadi sengkang, tiga titik jadi topi,
dan setiap kata turun sedikit ke kiri.

Bentuk dipelajari dari helaian pelajaran Mehmed İzzet (1841-1904), "Izzet 26" dan "Izzet 27" di Wikimedia Commons (KREDIT.md).
Nod dalam perseratus kecil: mata pena = 15, sambungan kanan di (0, 0); garis sambung turun .15 ke kiri.
"""
from ..bentuk import Bentuk
from .mata import GayaPena, Pena

Z, M = 3.07, .15
P = Pena(46, 62, 5, Z)
g = P.g


def b(*strok, keluar=None, dasar=0, tx=0, dalam=None):
    k = (keluar, -keluar * M) if isinstance(keluar, (int, float)) else keluar
    return Bentuk(list(strok), k and (k[0] * Z, k[1] * Z), dasar * Z, tx * Z, dalam and (dalam[0] * Z, dalam[1] * Z))


def garis(x0, x1):
    """sebahagian garis sambung yang condong"""
    return g((x0, -x0 * M), (x1, -x1 * M))


def alif_t():
    return b(g((2, -43, .3), (-2, -33, .9), (-1, -18), (1, -6, .9), (1, 3, .3)), tx=0)


def alif_h():
    return b(garis(2, -17), g((-18, -55, .3), (-22, -43), (-20, -20), (-17, 2)), tx=-20)


def ba_t():
    return b(g((0, -12, .45), (-3, -6), (-16, -1), (-32, 2), (-42, -1), (-42, -13, .3)), tx=-22)


def ba_h():
    return b(g((2, 0), (-14, 2), (-34, 4), (-45, 1), (-45, -11, .3)), tx=-26)


def gigi_a():
    return b(g((1, -14, .35), (0, -7), (-6, -1), (-16, 2.4)), keluar=-16, tx=-7)


def gigi_m():
    return b(garis(2, -22), g((-9, -13, .3), (-9, -4, .9), (-13, 2)), keluar=-22, tx=-10)


def nun_t():
    return b(g((-2, -20, .35), (1, -8), (-4, 3), (-16, 8), (-29, 4), (-34, -6, .9), (-30, -17, .3)), tx=-16)


def nun_h():
    return b(garis(2, -6), g((-6, -10, .3), (-4, 0), (-8, 9), (-19, 14), (-32, 10), (-37, 0, .9), (-33, -11, .3)), tx=-20)


def ya_t():
    return b(g((-3, -23, .4), (-11, -28), (-20, -22), (-14, -13), (-3, -8), (-8, 1), (-23, 7), (-39, 5), (-46, -4, .9), (-41, -15, .3)), tx=-24)


def ya_h():
    return b(g((2, 0), (-8, 2), (-14, 6, .9), (-6, 10), (-10, 17), (-25, 22), (-41, 18), (-47, 8, .9), (-42, -4, .3)), tx=-24)


kepala_jim = lambda x=0, y=0: g((-28, -15, .35), (-22, -21), (-12, -18), (0, -11, .85), x=x, y=y)
mangkuk_jim = lambda x=0, y=0: g((-1, -11, .8), (-14, -6), (-26, 3), (-32, 15), (-27, 27), (-13, 33), (6, 31, .3), x=x, y=y)
TURUN = 27


def ha_a():
    return b(kepala_jim(), g((0, -11, .85), (-12, -5), (-26, 1), (-38, 5.7)), keluar=-38, tx=-16)


def ha_m(lebih=0):
    y = TURUN + lebih / Z
    return b(g((2, 0), (-8, 2), (-18, 5 + (y - TURUN) * .6, .85), (-23, y - 14, .45)), kepala_jim(5, y), g((5, -11, .85), (-8, -5), (-22, 1), (-34, 5.7), y=y), keluar=(-34, y + 5.7), tx=0)


def ha_h(lebih=0):
    y = TURUN + lebih / Z
    return b(g((2, 0), (-8, 2), (-18, 5 + (y - TURUN) * .6, .85), (-23, y - 14, .45)), kepala_jim(5, y), mangkuk_jim(5, y), dasar=y - 4, tx=0, dalam=(-3, y + 12))


def ha_t():
    return b(kepala_jim(), mangkuk_jim(), tx=-14, dalam=(-8, 13))


def dal_t():
    return b(g((-5, -30, .3), (0, -19), (-4, -9), (-15, -3), (-26, 2, .7)), tx=-12)


def dal_h():
    return b(garis(2, -6), g((-13, -25, .3), (-7, -14), (-7, -3), (-16, 2), (-28, 8, .7)), tx=-16)


def ra_t():
    return b(g((0, -16, .3), (-2, -7), (-11, 1), (-24, 8, .85), (-40, 13, .2)), tx=-10)


def ra_h():
    return b(g((2, 0), (-6, 1), (-14, 6), (-26, 12, .85), (-42, 17, .2)), tx=-12)


gigi_kecil = lambda x: g((x, -11 - x * M, .3), (x - 1, -4 - x * M, .8), (x - 5, 0 - x * M, .9))


def sin_a():
    return b(g((1, -14, .35), (-1, -6), (-9, 0), (-24, 3.4), (-48, 7.2)), gigi_kecil(-13), gigi_kecil(-25), keluar=-48, tx=-20)


def sin_m():
    return b(garis(2, -50), gigi_kecil(-6), gigi_kecil(-17), gigi_kecil(-28), keluar=-50, tx=-22)


mangkuk = lambda x, y=0: g((x, -9, .3), (x + 2, 1), (x - 1, 11), (x - 13, 17), (x - 27, 13), (x - 33, 3, .9), (x - 29, -9, .3), y=y)


def sin_t():
    return b(g((1, -14, .35), (-1, -6), (-9, 0), (-22, 3), (-33, 5)), gigi_kecil(-13), gigi_kecil(-24), mangkuk(-35, 3), tx=-20)


def sin_h():
    return b(garis(2, -36), gigi_kecil(-6), gigi_kecil(-17), gigi_kecil(-28), mangkuk(-40, 4), tx=-22)


gelung = lambda x=0, y=0: g((-34, 2, .7), (-25, -11), (-12, -22), (-1, -21), (-2, -10), (-13, -2), (-32, 3), x=x, y=y)


def sad_a():
    return b(gelung(), g((-32, 3), (-54, 8.1)), g((-38, -7, .3), (-39, 1, .9), (-44, 6)), keluar=-54, tx=-17)


def sad_m():
    return b(garis(2, -58), gelung(-3, 1), g((-42, -6, .3), (-43, 2, .9), (-48, 6)), keluar=-58, tx=-20)


def sad_t():
    return b(gelung(), g((-32, 3), (-38, 4.5)), mangkuk(-40, 3), tx=-17)


def sad_h():
    return b(garis(2, -42), gelung(-3, 1), mangkuk(-44, 4), tx=-20)


tiang = lambda x=0, y=0: g((-19, -58, .3), (-23, -46), (-21, -22), (-19, -6), x=x, y=y)


def ta_a():
    return b(gelung(), tiang(), g((-32, 3), (-50, 7.5)), keluar=-50, tx=-8)


def ta_m():
    return b(garis(2, -54), gelung(-3, 1), tiang(-3, 1), keluar=-54, tx=-11)


def ta_t():
    return b(gelung(), tiang(), g((-32, 3), (-46, 3), (-53, -1, .4)), tx=-8)


def ta_h():
    return b(garis(2, -36), gelung(-3, 1), tiang(-3, 1), g((-35, 5), (-49, 5), (-56, 1, .4)), tx=-11)


mangkuk_ain = lambda x=0, y=0: g((-6, -12, .8), (-19, -6), (-30, 4), (-35, 16), (-30, 28), (-15, 34), (4, 32, .3), x=x, y=y)


def ain_t():
    return b(g((-5, -26, .35), (-13, -31), (-22, -25), (-20, -15), (-4, -13, .7)), mangkuk_ain(), tx=-13)


def ain_a():
    return b(g((-4, -20, .35), (-11, -25), (-18, -19), (-15, -9), (-9, -5)), g((2, -11, .35), (-8, -5), (-21, 1), (-34, 5.1)), keluar=-34, tx=-11)


kepala_ain = lambda: g((-1, 0), (-8, -6), (-14, -13), (-8, -16), (-4, -10), (-14, -1))


def ain_m():
    return b(garis(2, -28), *tudung(), keluar=-28, tx=-11)


def ain_h():
    return b(garis(2, -10), *tudung(), mangkuk_ain(-4, 14), dasar=5, tx=-11)


KEPALA = ((-6, -15, .7), (-13, -16), (-14, -24), (-7, -29), (-1, -23))
mata = lambda x=0, y=0: g((-5, -2, .8), (-2, -14, .9), (-11, -24, .9), (-20, -15, .9), (-17, -3, .9), (-8, 0, .8), x=x, y=y)       # fa, qaf: terbuka
tudung = lambda x=0, y=0: [g((-21, -15, .9), (-4, -17, .95), x=x, y=y), g((-13, -14), (-11, -2), x=x, y=y), g((-9, -14), (-7, -2), x=x, y=y)]      # ain: penuh dan rata di atas


def fa_a():
    return b(g(*KEPALA, (-1, -12), (-8, -4), (-22, 3.3)), keluar=-22, tx=-7)


def fa_m():
    return b(garis(2, -26), mata(), keluar=-26, tx=-10)


def fa_t():
    return b(g(*KEPALA, (-1, -13), (-9, -5), (-26, 1), (-44, 2), (-54, -2), (-53, -14, .3)), tx=-7)


def fa_h():
    return b(g((2, 0), (-20, 3), (-42, 5), (-55, 1), (-55, -11, .3)), mata(), tx=-10)


def qaf_t():
    return b(g(*KEPALA, (1, -12), (-2, 0), (-13, 9), (-27, 8), (-35, -1, .9), (-31, -12, .3)), tx=-7)


kepala_sambung = ((2, 0), (-5, 0), (-13, -1, .9), (-17, -8), (-12, -15), (-5, -11))


def qaf_h():
    return b(g(*kepala_sambung, (-4, -1), (-9, 9), (-21, 14), (-34, 10), (-39, 0, .9), (-35, -11, .3)), tx=-11)


def wau_t():
    return b(g((-6, -12, .7), (-13, -13), (-14, -21), (-7, -26), (-1, -20), (-1, -9), (-7, 1), (-18, 8), (-30, 12, .8), (-43, 14, .2)), tx=-7)


def wau_h():
    return b(g(*kepala_sambung, (-5, -2), (-10, 6), (-21, 13), (-33, 17, .8), (-46, 19, .2)), tx=-11)


lengan = lambda x=0, y=0: g((26, -56, .3), (19, -50), (6, -38), (-6, -27, .9), (-9, -23, .5), x=x, y=y)
badan = lambda x=0, y=0, *akhir: g((-9, -25, .6), (-1, -17), (0, -8), (-9, -1), *akhir, x=x, y=y)


def kaf_a():
    return b(lengan(), badan(0, 0, (-26, 3.9)), keluar=-26, tx=-10)


def kaf_m():
    return b(garis(2, -10), lengan(-7), badan(-7, 0, (-26, 5)), keluar=-33, tx=-17)


kaf_kecil = lambda x=0, y=0: g((-22, -34, .2), (-27, -27, .45), (-19, -23, .45), (-24, -16, .45), (-33, -15, .2), x=x, y=y)


def kaf_t():
    return b(g((-3, -56, .3), (-7, -44), (-5, -20), (-3, -2)), g((-2, -2), (-20, 1), (-40, 2), (-49, -2, .9), (-49, -13, .3)), kaf_kecil(), tx=-26)


def kaf_h():
    return b(garis(2, -10), g((-8, -55, .3), (-12, -43), (-10, -19), (-8, -1)), g((-7, 1), (-25, 3), (-45, 4), (-54, 0, .9), (-54, -11, .3)), kaf_kecil(-5, 2), tx=-31)


def lam_a():
    return b(g((-3, -57, .3), (-6, -45), (-4, -22), (-1, -8), '/', (-9, -1), (-20, 3)), keluar=-20, tx=-3)


def lam_m():
    return b(garis(2, -24), g((-9, -56, .3), (-12, -44), (-10, -21), (-7, -2)), keluar=-24, tx=-10)


def lam_t():
    return b(g((-3, -57, .3), (-7, -45), (-4, -22), (0, -4), (-4, 8), (-16, 14), (-29, 10), (-35, 0, .9), (-31, -12, .3)), tx=-5)


def lam_h():
    return b(garis(2, -8), g((-10, -56, .3), (-14, -44), (-11, -21), (-7, -2), (-11, 9), (-23, 15), (-36, 11), (-42, 1, .9), (-38, -11, .3)), tx=-12)


def mim_t():
    return b(g((-12, -4, .8), (-10, -14), (-3, -15), (-1, -6), (-10, -1), (-18, 6), (-22, 18, .9), (-23, 34, .25)), tx=-7)


def mim_a():
    return b(g((-10, -8, .7), (-9, -17), (-2, -17), (-1, -8), (-10, -1), (-24, 3.6)), keluar=-24, tx=-6)


def mim_m():
    return b(garis(2, -26), g((-4, 0, .9), (-6, 9), (-13, 11), (-17, 4, .9)), keluar=-26, tx=-10)


def mim_h():
    return b(g((2, 0), (-5, -1), (-10, -8), (-15, -3), (-8, 4), (-3, 2, .7)), g((-10, 1), (-17, 6), (-22, 18, .9), (-23, 34, .25)), tx=-9)


def he_a():
    return b(g((-22, -28, .35), (-13, -39, .95), (-3, -28, .95), (0, -13), (-9, -3), (-27, 3), (-48, 7.2)), g((-30, 2, .7), (-27, -9, .8), (-19, -15, .8), (-15, -6, .8), (-22, 1)), keluar=-48, tx=-14)


def he_m():
    # cangkuk turun sahaja, tiada gigi di atas garis; mim tengah pula bulat
    return b(garis(2, -38), g((-9, 2), (-12, 13, .95), (-19, 26, .75), (-30, 36, .15)), keluar=-38, tx=-12)


def he_h():
    return b(g((2, 0), (-9, 1.5), (-16, 5, .9), (-20, 15, .25)), tx=-9)


def he_t():
    return b(g((-9, -31, .4), (-2, -25), (-1, -14), (-9, -3), (-17, -4), (-16, -16), (-7, -28, .6)), tx=-9)


def la_t():
    return b(g((-34, -50, .3), (-32, -39), (-21, -20), (-10, -4, .8)), g((-1, -58, .3), (-4, -46), (-8, -24), (-16, -8), (-26, 1, .9)), g((-26, 1), (-8, -2, .8)), tx=-17)


def la_h():
    return b(garis(2, -10), g((-9, -57, .3), (-12, -45), (-10, -21), (-8, -3), '/', (-16, 2), (-26, 0)), g((-46, -52, .3), (-44, -41), (-34, -21), (-24, -1)), tx=-24)


def kehe_t():
    return b(lengan(), badan(0, 0, (-28, 2), (-47, 2), (-57, -2, .9), (-57, -14, .3)), tx=-24)


def kehe_h():
    return b(garis(2, -10), lengan(-7), badan(-7, 1, (-28, 2), (-47, 2), (-57, -2, .9), (-57, -14, .3)), tx=-31)


def hamza_t():
    return b(g((-6, -28, .25), (-13, -32, .7), (-19, -25, .7), (-13, -19, .7), (-4, -21, .4)), g((1, -21, .25), (-10, -14, .8), (-25, -8, .25)), tx=-12)


class Riqah(GayaPena):
    pena = P
    EKOR = {'ra': 85, 'wau': 85, 'mim': 40, 'nun': 15, 'sin': 15, 'sad': 15, 'qaf': 15, 'ya': 15, 'lam': 15, 'ba': 12, 'fa': 12, 'kaf': 12, 'kehe': 12, 'dal': 30, 'ha': 20}
    KEPALA = {'kaf': 70, 'kehe': 70, 'jim': 15, 'alif': 0}
    RAPAT, KATA, TEGAK, LEBIH = 22, 74, 46, 50
    ATAS, BARIS, ALIF, TITIK, JAUH = -95, 480, (2.4, 4.5), 46, 60
    BESAR = 1.75
    BAWAH = {'ha', 'mim'}
    GARIS = {'L': 84}
    TITIK_K, TANDA_K = .78, .34
    DUA, TIGA = 'sengkang', 'topi'
    TINGGI_ANGKA, TANDA_BESAR = .46, .8

    def rangka(s):
        return {
            'alif': (alif_t, None, None, alif_h), 'ba': (ba_t, gigi_a, gigi_m, ba_h), 'nun': (nun_t, gigi_a, gigi_m, nun_h),
            'ya': (ya_t, gigi_a, gigi_m, ya_h), 'jim': (ha_t, ha_a, ha_m, ha_h), 'dal': (dal_t, None, None, dal_h),
            'ra': (ra_t, None, None, ra_h), 'sin': (sin_t, sin_a, sin_m, sin_h), 'sad': (sad_t, sad_a, sad_m, sad_h),
            'to': (ta_t, ta_a, ta_m, ta_h), 'ain': (ain_t, ain_a, ain_m, ain_h), 'fa': (fa_t, fa_a, fa_m, fa_h),
            'qaf': (qaf_t, fa_a, fa_m, qaf_h), 'kaf': (kaf_t, kaf_a, kaf_m, kaf_h), 'lam': (lam_t, lam_a, lam_m, lam_h),
            'mim': (mim_t, mim_a, mim_m, mim_h), 'ha': (he_t, he_a, he_m, he_h), 'wau': (wau_t, None, None, wau_h),
            'kehe': (kehe_t, kaf_a, kaf_m, kehe_h), 'la': (la_t, None, None, la_h), 'hamza': (hamza_t, None, None, None)}


gaya = Riqah
