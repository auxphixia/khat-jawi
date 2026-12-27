"""Nasakh: huruf kecil dan jelas, garis dasar rata, mangkuk bulat di bawah garis.

Bentuk dipelajari dari buku latihan Mehmed Şefik, 1269H (1852-53), Beinecke Library, Arabic MSS 347 (lihat KREDIT.md).
Nod dalam perseratus kecil: mata pena = 11.5, garis tengah tarikan dasar di y = 0, sambungan kanan di x = 0.
"""
from ..bentuk import Bentuk
from .mata import GayaPena, Pena

P = Pena(42, 62, 3, 4)
g = P.g


def b(*strok, keluar=None, dasar=0, tx=0, dalam=None):
    return Bentuk(list(strok), keluar and (keluar[0] * 4, keluar[1] * 4), dasar * 4, tx * 4, dalam and (dalam[0] * 4, dalam[1] * 4))


masuk = lambda x=-8: g((2, 0), (x, 0))
pucuk = lambda x=0, t=-10: g((x + 2, 0), (x - 8, 0), (x - 13, -3, .9), (x - 16, t, .3))


def tegak(x=0, t=-78, condong=9, bawah=-1):
    """batang dari atas ke bawah, dengan tarwis kecil di kepalanya"""
    return [g((x - condong - 1, t - 4, .35), (x - condong, t + 6), (x - condong * .55, t * .5), (x, bawah)),
            g((x - condong - 1, t - 4, .3), (x - condong + 4, t + 3, .85), (x - condong + 3, t + 9, .3))]


# ---------- alif, ba, gigi
def alif_t():
    return b(g((-13, -80, .4), (-12, -72), (-6, -38), (-1, -7, .9), (0, 3, .3)), tx=-8)


def alif_h():
    return b(g((2, 0), (-7, 0), (-14, -4), (-17, -14), (-20, -44), (-23, -72, .95), (-24, -81, .35)), tx=-20)


def gigi_a():
    return b(g((-4, -27, .3), (0, -20), (0, -7), '/', (-7, 0), (-24, 0)), keluar=(-24, 0), tx=-8)


def gigi_m():
    return b(pucuk(0, -18), g((-16, -19, .3), (-16, -8, .95), (-22, 0), (-36, 0)), keluar=(-36, 0), tx=-17)


def ba_t():
    return b(g((-6, -30, .35), (-1, -21), (0, -9), '/', (-28, -1), (-62, 3), (-86, -1), (-97, -11, .9), (-96, -25, .3)), tx=-48)


def ba_h():
    return b(pucuk(), g((-16, -11, .3), (-19, -4, .95), (-42, 3), (-70, 5), (-88, 0), (-97, -11, .9), (-95, -24, .3)), tx=-55)


# ---------- nun, ya
def nun_t():
    return b(g((-15, -32, .35), (-6, -20), (-1, -3), (-5, 16), (-17, 26), (-31, 27), (-45, 19), (-50, 7, .9), (-46, -8, .3)), tx=-26)


def nun_h():
    return b(pucuk(), g((-16, -11, .3), (-13, -1), (-15, 15), (-27, 26), (-42, 28), (-56, 20), (-61, 8, .9), (-57, -8, .3)), tx=-37)


def ya_t():
    return b(g((-3, -31, .5), (-13, -36), (-26, -31), (-33, -18), (-28, -7), (-14, -2), (-3, 0), '/', (-4, 8), (-20, 19), (-44, 26), (-62, 22), (-70, 9, .9), (-64, -10, .3)), tx=-38)


def ya_h():
    return b(g((2, 0), (-8, 0), (-20, 4), (-22, 11, .9), (-11, 14), (-3, 17), '/', (-6, 24), (-24, 33), (-46, 37), (-63, 31), (-71, 17, .9), (-65, -1, .3)), tx=-40)


# ---------- jim
kepala_jim = lambda x=0, y=0: g((-56, -14, .3), (-49, -21), (-39, -21), (-26, -14), (-13, -10), (2, -9, .75), x=x, y=y)
mangkuk_jim = lambda x=0, y=0: g((-18, -7, .6), (-34, 2, .9), (-47, 17), (-53, 38), (-48, 58), (-33, 70), (-10, 73), (16, 70), (42, 64, .3), x=x, y=y)
LEHER = 30          # turun dari garis huruf sebelumnya ke garis kepala jim


def ha_a():
    return b(kepala_jim(), g((-10, -9), (-26, -7), (-44, -1), (-66, 0)), keluar=(-66, 0), tx=-32)


def _masuk_jim(l):
    return g((2, 0), (-9, 1), (-21, 6, .9), (-28, 14 + l * .7, .7), (-30, LEHER - 13 + l, .5))


def ha_m(lebih=0):
    l = lebih / 4
    return b(_masuk_jim(l), kepala_jim(26, LEHER + l), g((16, -9), (0, -7), (-18, -1), (-40, 0), y=LEHER + l), keluar=(-40, LEHER + l), tx=0)


def ha_h(lebih=0):
    l = lebih / 4
    return b(_masuk_jim(l), kepala_jim(26, LEHER + l), mangkuk_jim(26, LEHER + l), dasar=LEHER + l - 8, tx=0, dalam=(8, LEHER + l + 32))


def ha_t():
    return b(kepala_jim(), mangkuk_jim(), tx=-26, dalam=(-18, 32))


# ---------- dal, ra
def dal_t():
    return b(g((-24, -37, .4), (-14, -30), (-6, -17), (-1, -4), '/', (-13, 0), (-28, 2), (-38, 0, .9), (-40, -11, .3)), tx=-22)


def dal_h():
    return b(g((2, 0), (-7, 0), (-12, -5), (-17, -18), (-24, -32, .35)), g((-7, 0), (-16, 2), (-32, 4), (-44, 2, .9), (-48, -9, .3)), tx=-26)


def ra_t():
    return b(g((-14, -26, .35), (-5, -17), (-1, -3), (-6, 11), (-20, 21), (-36, 26, .8), (-48, 27, .25)), tx=-14)


def ra_h():
    return b(pucuk(), g((-16, -11, .3), (-13, 0), (-17, 11), (-30, 21), (-46, 27, .8), (-59, 28, .25)), tx=-28)


# ---------- sin, sad, ta
def gigi_sin(x=0):
    return [g((x, -12, .3), (x - 1, -4), (x - 8, 0), (x - 14, -3), (x - 17, -12, .3)), g((x - 17, -13, .3), (x - 18, -4), (x - 25, 0), (x - 32, -3), (x - 35, -12, .3))]


SIN0 = lambda: g((-3, -22, .3), (0, -15), (-1, -4), (-8, 0), (-14, -3), (-17, -12, .3))
mangkuk = lambda x=0: g((x, -14, .3), (x + 4, 0), (x + 5, 13), (x - 2, 27), (x - 18, 36), (x - 37, 36), (x - 52, 26), (x - 58, 11, .9), (x - 53, -5, .3))


def sin_a():
    return b(SIN0(), gigi_sin()[1], g((-35, -13, .3), (-36, -4), (-43, 0), (-58, 0)), keluar=(-58, 0), tx=-22)


def sin_m():
    return b(pucuk(0, -13), *gigi_sin(-16), g((-51, -13, .3), (-52, -4), (-59, 0), (-74, 0)), keluar=(-74, 0), tx=-34)


def sin_t():
    return b(SIN0(), gigi_sin()[1], mangkuk(-35), tx=-20)


def sin_h():
    return b(pucuk(0, -13), *gigi_sin(-16), mangkuk(-51), tx=-34)


gelung_sad = lambda x=0: g((-66, -3, .6), (-50, -14), (-30, -26), (-12, -28), (-2, -19), (-9, -7), (-28, 0), (-50, 1), (-65, 0), (-71, -4), (-74, -13, .3), x=x)


def sad_a():
    return b(gelung_sad(), g((-74, -14, .3), (-75, -4), (-82, 0), (-96, 0)), keluar=(-96, 0), tx=-34)


def sad_m():
    return b(masuk(-24), gelung_sad(-6), g((-80, -14, .3), (-81, -4), (-88, 0), (-102, 0)), keluar=(-102, 0), tx=-40)


def sad_t():
    return b(gelung_sad(), mangkuk(-74), tx=-34)


def sad_h():
    return b(masuk(-24), gelung_sad(-6), mangkuk(-80), tx=-40)


gelung_ta = lambda x=0, hujung=(): g((-58, -5, .7), (-40, -18), (-22, -27), (-6, -27), (0, -18), (-8, -7), (-34, 0), (-62, 1), *hujung, x=x)
tiang_ta = lambda x=0: tegak(x - 45, -80, 5, -9)


def ta_a():
    return b(gelung_ta(), g((-60, 1), (-84, 0)), *tiang_ta(), keluar=(-84, 0), tx=-24)


def ta_m():
    return b(masuk(-24), gelung_ta(-6), g((-66, 1), (-90, 0)), *tiang_ta(-6), keluar=(-90, 0), tx=-30)


HUJUNG = ((-76, 0, .95), (-86, -5, .4))


def ta_t():
    return b(gelung_ta(0, HUJUNG), *tiang_ta(), tx=-24)


def ta_h():
    return b(masuk(-24), gelung_ta(-6, HUJUNG), *tiang_ta(-6), tx=-30)


# ---------- ain
mangkuk_ain = lambda x=0, y=0: g((-24, -3, .8), (-37, 8, .95), (-46, 24), (-48, 42), (-42, 58), (-28, 69), (-7, 73), (15, 70), (36, 64, .3), x=x, y=y)


def ain_t():
    return b(g((-20, -26, .4), (-30, -31), (-42, -25), (-49, -13), (-42, -1), (-27, 1), (-12, -6), (0, -16, .4)), mangkuk_ain(), tx=-28)


def ain_a():
    return b(g((-9, -31, .4), (-19, -38), (-31, -34), (-38, -22), (-34, -11), (-22, -5)), g((2, -14, .4), (-16, -6), (-38, 0), (-60, 0)), keluar=(-60, 0), tx=-22)


kepala_ain = lambda: [g((2, 0), (-9, 0), (-18, -5), (-31, -17, .9)), g((-32, -18, .9), (-22, -23), (-8, -21, .8))]


def ain_m():
    return b(*kepala_ain(), g((-8, -22, .7), (-17, -9), (-31, 0), (-52, 0)), keluar=(-52, 0), tx=-20)


def ain_h():
    return b(*kepala_ain(), g((-8, -22, .7), (-18, -8), (-32, 5), (-43, 23), (-46, 41), (-40, 57), (-26, 68), (-5, 72), (17, 69), (38, 63, .3)), tx=-20)


# ---------- fa, qaf, wau
bulat = lambda x=0, y=0: g((-9, -15, .75), (-20, -15), (-25, -26), (-17, -37), (-6, -32), (0, -17), x=x, y=y)
bulat_m = lambda x=0: g((-9, -1, .8), (-3, -13), (-10, -26), (-21, -24), (-25, -11), (-17, -1), x=x)


def fa_a():
    return b(g((-9, -15, .75), (-20, -15), (-25, -26), (-17, -37), (-6, -32), (0, -17), (-3, -5), (-16, 0), (-32, 0)), keluar=(-32, 0), tx=-14)


def fa_m():
    return b(masuk(-34), bulat_m(-2), keluar=(-34, 0), tx=-15)


def fa_t():
    return b(g((-9, -19, .75), (-20, -19), (-25, -30), (-17, -41), (-6, -36), (0, -21), (-4, -10), (-24, -2), (-54, 3), (-82, 2), (-96, -7, .9), (-97, -21, .3)), tx=-14)


def fa_h():
    return b(g((2, 0), (-24, 0), (-52, 4), (-80, 4), (-97, -4), (-103, -14, .9), (-102, -27, .3)), bulat_m(-2), tx=-15)


ekor_qaf = ((-1, 9), (-14, 22), (-32, 28), (-49, 22), (-56, 8, .9), (-52, -7, .3))


def qaf_t():
    return b(g((-9, -16, .75), (-20, -16), (-25, -27), (-17, -38), (-6, -32), (1, -14), *ekor_qaf), tx=-14)


def qaf_h():
    return b(g((2, 0), (-9, 0), (-20, -1, .8), (-28, -8), (-25, -20), (-15, -22), (-9, -11), (-8, 5), (-20, 20), (-39, 27), (-57, 21), (-64, 7, .9), (-60, -8, .3)), tx=-18)


ekor_wau = ((-4, 6), (-15, 17), (-31, 24), (-46, 26, .85), (-58, 23, .3))


def wau_t():
    return b(g((-9, -11, .75), (-20, -11), (-25, -22), (-17, -33), (-6, -28), (0, -13), *ekor_wau), tx=-14)


def wau_h():
    return b(g((2, 0), (-9, 0), (-20, -1, .8), (-28, -8), (-25, -20), (-15, -22), (-9, -11), (-10, 3), (-22, 16), (-38, 23), (-52, 25, .85), (-64, 22, .3)), tx=-18)


# ---------- kaf, lam
lengan = lambda x=0: g((36, -87, .35), (28, -84), (10, -77), (-14, -66), (-29, -56), (-34, -48, .8), x=x)
badan = lambda x=0, *akhir: g((-34, -49, .8), (-17, -38), (-5, -23), (0, -8), '/', (-9, 0), *akhir, x=x)


def kaf_a():
    return b(lengan(), badan(0, (-28, 0)), keluar=(-28, 0), tx=-14)


def kaf_m():
    return b(masuk(-12), lengan(-6), badan(-6, (-28, 0)), keluar=(-34, 0), tx=-20)


kaf_kecil = lambda x=0, y=0: g((-34, -56, .4), (-38, -46), (-27, -42, .95), (-28, -33), (-42, -30, .4), x=x, y=y)


def kaf_t():
    return b(*tegak(-2, -80, 9, -3), g((1, -3), (-24, 0), (-52, 2), (-68, -2, .95), (-74, -13, .3)), kaf_kecil(), tx=-36)


def kaf_h():
    return b(masuk(), *tegak(-8, -80, 9, -3), g((-5, -1), (-28, 1), (-56, 3), (-72, -1, .95), (-78, -12, .3)), kaf_kecil(-6), tx=-42)


def lam_a():
    return b(*tegak(0, -78, 8, -7), g((0, -8), (-8, 0), (-24, 0)), keluar=(-24, 0), tx=-6)


def lam_m():
    return b(masuk(-12), *tegak(-8, -78, 8, -7), g((-8, -8), (-16, 0), (-32, 0)), keluar=(-32, 0), tx=-14)


bawah_lam = lambda x=0: g((-1, -13), (0, -3), (-2, 10), (-14, 22), (-29, 24), (-42, 16), (-47, 3, .9), (-43, -11, .3), x=x)


def lam_t():
    return b(*tegak(-1, -80, 12, -12), bawah_lam(), tx=-8)


def lam_h():
    return b(masuk(), *tegak(-9, -80, 12, -12), bawah_lam(-8), tx=-16)


# ---------- mim, ha
def mim_t():
    return b(g((-24, -4, .8), (-18, -15), (-9, -21), (-1, -11), (0, -1), '/', (-12, -4), (-24, -3), (-37, 7), (-52, 20), (-70, 33, .3)), tx=-12)


def mim_a():
    return b(g((-17, -8, .7), (-14, -19), (-5, -23), (1, -12), (1, -3), '/', (-9, -7), (-18, -5), (-26, 0), (-42, 0)), keluar=(-42, 0), tx=-10)


def mim_m():
    return b(masuk(-7), g((-6, 0), (-14, -5), (-24, -5), (-33, 0), (-48, 0)), g((-9, 0, .7), (-9, 11, .8), (-19, 18, .9), (-31, 14, .85), (-34, 1, .7)), keluar=(-48, 0), tx=-21)


def mim_h():
    return b(masuk(-10), g((-5, 1, .8), (-12, -11), (-22, -12), (-28, -2), (-20, 7), (-7, 4, .8)), g((-24, -4, .9), (-32, 5), (-45, 18), (-62, 32, .3)), tx=-16)


def he_a():
    return b(g((-22, -42, .4), (-11, -31, .95), (-3, -16), (1, -3), '/', (-13, 0), (-28, -1), (-39, -6, .95), (-38, -18, .85), (-27, -26, .8), (-17, -17, .7), (-15, -2, .6)), g((-6, -1), (-30, 0), (-54, 0)), keluar=(-54, 0), tx=-19)


def he_m():
    return b(masuk(-56), g((-10, 0, .8), (-22, -9), (-25, -21, .9), (-16, -27), (-10, -17), (-17, -2), (-26, 12), (-37, 14), (-39, 4), (-29, -1), (-18, 0, .8)), keluar=(-56, 0), tx=-18)


def he_h():
    return b(g((2, 0), (-8, -1), (-14, -8), (-18, -26, .35)), g((-18, -27, .35), (-30, -17), (-36, -5), (-27, 3), (-14, 1), (-12, -11), (-17, -25, .35)), tx=-22)


def he_t():
    return b(g((-17, -36, .3), (-8, -26), (0, -13), (-3, -1), (-15, 4), (-27, 0), (-30, -12), (-23, -24), (-13, -33, .4)), tx=-15)


# ---------- lam-alif, hamzah
def la_t():
    return b(g((-58, -88, .4), (-52, -76), (-36, -46), (-21, -22), (-14, -5, .8)), g((-3, -88, .35), (-3, -78), (-4, -58), (-10, -32), (-22, -11), (-36, 0, .9)), g((-37, 1, .9), (-22, 0), (-6, -5, .7)), tx=-32)


def la_h():
    return b(masuk(-10), *tegak(-9, -80, 9, -6), g((-9, -7), (-14, 0), (-24, 0), (-32, -4, .9)), g((-66, -84, .4), (-60, -72), (-44, -38), (-31, -4, .9)), tx=-38)


def hamza_t():
    return b(g((-9, -33, .4), (-19, -40), (-30, -34), (-33, -23), (-24, -15), (-8, -19, .5)), g((0, -20, .3), (-14, -11), (-32, -4), (-44, -1, .3)), tx=-22)


def kehe_t():
    return b(lengan(), badan(0, (-30, 1), (-60, 3), (-82, -1), (-92, -11, .9), (-91, -24, .3)), tx=-44)


def kehe_h():
    return b(masuk(-12), lengan(-6), badan(-6, (-30, 1), (-60, 3), (-82, -1), (-92, -11, .9), (-91, -24, .3)), tx=-50)


class Nasakh(GayaPena):
    pena = P
    EKOR = {'ra': 130, 'wau': 130, 'mim': 150, 'nun': 30, 'sin': 30, 'sad': 30, 'qaf': 30, 'ya': 30, 'lam': 25, 'ba': 20, 'fa': 20, 'kaf': 20, 'kehe': 20, 'dal': 15}
    KEPALA = {'kaf': 120, 'kehe': 120, 'jim': 15}
    RAPAT, KATA, TEGAK = 26, 92, 58
    ATAS, BARIS, ALIF = -170, 760, (5, 7.5)
    BAWAH = {'ha', 'mim'}
    GARIS = {'L': 116}
    BESAR = .88
    TITIK, JAUH = 46, 80

    def rangka(s):
        return {
            'alif': (alif_t, None, None, alif_h), 'ba': (ba_t, gigi_a, gigi_m, ba_h), 'nun': (nun_t, gigi_a, gigi_m, nun_h),
            'ya': (ya_t, gigi_a, gigi_m, ya_h), 'jim': (ha_t, ha_a, ha_m, ha_h), 'dal': (dal_t, None, None, dal_h),
            'ra': (ra_t, None, None, ra_h), 'sin': (sin_t, sin_a, sin_m, sin_h), 'sad': (sad_t, sad_a, sad_m, sad_h),
            'to': (ta_t, ta_a, ta_m, ta_h), 'ain': (ain_t, ain_a, ain_m, ain_h), 'fa': (fa_t, fa_a, fa_m, fa_h),
            'qaf': (qaf_t, fa_a, fa_m, qaf_h), 'kaf': (kaf_t, kaf_a, kaf_m, kaf_h), 'lam': (lam_t, lam_a, lam_m, lam_h),
            'mim': (mim_t, mim_a, mim_m, mim_h), 'ha': (he_t, he_a, he_m, he_h), 'wau': (wau_t, None, None, wau_h),
            'kehe': (kehe_t, kaf_a, kaf_m, kehe_h), 'la': (la_t, None, None, la_h), 'hamza': (hamza_t, None, None, None)}


gaya = Nasakh
