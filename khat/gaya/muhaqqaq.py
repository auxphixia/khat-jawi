"""Muhaqqaq dan Raihani: batang tinggi dan lurus, mangkuk lebar yang cetek, ekor rata dan tirus, semua mata huruf terbuka.

Bentuk dipelajari dari helaian al-Quran Muhaqqaq abad ke-15, Library of Congress, ascs.284 (lihat KREDIT.md). Raihani ialah
adik Muhaqqaq yang kecil: kerangkanya sama, tetapi ditulis dengan pena lebih halus, batang lebih rendah, garis atas lebih
rapat, dan ekornya (mursal) lebih panjang dan lebih rata.
Nod: garis tengah tarikan dasar di y = 0, sambungan kanan di x = 0, mata pena Muhaqqaq = 11.5.
"""
from ..bentuk import Bentuk
from .mata import GayaPena, Pena


def huruf(P, T=-106, mursal=False):
    """semua huruf dengan pena P; T = puncak batang, mursal = ekor panjang dan rata"""
    g, Z = P.g, P.skala

    def b(*strok, keluar=None, dasar=0, tx=0, dalam=None):
        return Bentuk(list(strok), keluar and (keluar[0] * Z, keluar[1] * Z), dasar * Z, tx * Z, dalam and (dalam[0] * Z, dalam[1] * Z))

    masuk = lambda x=-10: g((2, 0), (x, 0))
    pucuk = lambda t=-15: g((2, 0), (-6, -1), (-12, -5, .8), (-16, t, .28))      # garis sambung naik ke satu pucuk nipis

    def tegak(x=0, t=T, condong=9, bawah=0, hujung=1.):
        """batang lurus, sedikit condong, dengan tarwis runcing di kanan kepalanya"""
        return [g((x - condong - 1, t - 5, .12), (x - condong - .5, t + 10), (x - condong * .5, t * .5, .97), (x, bawah, hujung)),
                g((x - condong - 1, t - 3, .2), (x - condong + 4, t + 5, .48), (x - condong + 12, t + 19, .08))]

    # ekor ra dan wau dari (x, y): mendatar panjang dan tirus
    if mursal:
        ekor = lambda x, y: ((x - 1, y + 10), (x - 12, y + 21), (x - 34, y + 29), (x - 62, y + 32, .95), (x - 88, y + 32, .8), (x - 112, y + 29, .1))
    else:
        ekor = lambda x, y: ((x - 1, y + 9), (x - 12, y + 22), (x - 32, y + 31), (x - 54, y + 36), (x - 76, y + 37, .85), (x - 94, y + 34, .1))
    # mangkuk nun, sin, sad, qaf: turun landai ke kiri, naik cepat di hujung
    if mursal:
        mangkuk = lambda x=0, y=0: g((0, -15, .28), (3, -3), (0, 10), (-13, 20), (-36, 28), (-62, 31), (-82, 26), (-93, 13, .8), (-97, -4, .16), x=x, y=y)
    else:
        mangkuk = lambda x=0, y=0: g((0, -15, .28), (4, -2), (1, 12), (-12, 24), (-34, 33), (-57, 36), (-76, 30), (-85, 15, .9), (-82, -6, .18), x=x, y=y)
    hujung_ba = lambda x: ((x + 24, 6), (x + 8, 3), (x, -8, .9), (x + 2, -27, .18)) if not mursal else ((x + 24, 5), (x + 7, 1), (x - 2, -9, .8), (x - 3, -24, .16))

    # ---------- alif, ba, gigi
    def alif_t(): return b(*tegak(0, T, 9, 2, .25), tx=-6)

    def alif_h(): return b(g((2, 0), (-6, 0), (-13, -5), (-17, -18), (-21, T * .5, .97), (-26, T + 9, .9), (-28, T - 2, .28)), tx=-22)

    def gigi_a(): return b(g((-2, -31, .28), (1, -22), (0, -9), (-7, 0), (-26, 0)), keluar=(-26, 0), tx=-8)

    def gigi_m(): return b(pucuk(-19), g((-16, -20, .28), (-15, -9), (-22, 0), (-40, 0)), keluar=(-40, 0), tx=-17)

    def ba_t(): return b(g((-2, -33, .28), (1, -23), (-3, -9), (-18, 0), (-46, 5), *hujung_ba(-96)), tx=-48)

    def ba_h(): return b(pucuk(-17), g((-16, -18, .28), (-15, -8), (-26, 1), (-54, 6), *hujung_ba(-104)), tx=-58)

    # ---------- nun, ya
    def nun_t(): return b(g((-6, -38, .28), (0, -25), (1, -8), (-9, 6), (-30, 16), (-54, 20), (-74, 15), (-84, 1, .9), (-81, -20, .18)), tx=-40)

    def nun_h(): return b(pucuk(), mangkuk(-16, -2), tx=-54)

    ekor_ya = lambda x, y: ((x, y), (x - 16, y + 12), (x - 42, y + 22), (x - 68, y + 25), (x - 85, y + 16), (x - 91, y, .9), (x - 85, y - 21, .18))

    def ya_t(): return b(g((-4, -31, .4), (-15, -38), (-29, -32), (-34, -20), (-26, -10), (-10, -4), *ekor_ya(-1, 7)), tx=-44)

    def ya_h(): return b(g((2, 0), (-8, 0), (-20, 5, .9), (-22, 13, .9), (-11, 17), (0, 22), *ekor_ya(-1, 31)), tx=-44)

    # ---------- jim: kepala terbuka seperti baji
    kepala_jim = lambda x=0, y=0: g((-66, -20, .3), (-60, -28, .85), (-48, -27), (-27, -19), (3, -11, .92), x=x, y=y)
    mangkuk_jim = lambda x=0, y=0: g((2, -11, .92), (-20, -6, .7), (-39, 5, .85), (-54, 22), (-60, 43), (-53, 63), (-35, 75), (-8, 79), (24, 75), (54, 66, .16), x=x, y=y)
    LEHER = 36
    kepala_sambung = lambda x=0, y=0: g((-63, -27, .8), (-46, -24), (-24, -17), (3, -11, .92), x=x, y=y)

    def ha_a(): return b(kepala_jim(), g((2, -11, .92), (-20, -7), (-45, -1), (-68, 0)), keluar=(-68, 0), tx=-32)

    def _masuk_jim(l): return g((2, 0), (-9, 1), (-24, 3 + l * .3, .92), (-36, LEHER - 27 + l, .8))

    def ha_m(lebih=0):
        l = lebih / Z
        return b(_masuk_jim(l), kepala_sambung(27, LEHER + l), g((29, -11, .92), (7, -7), (-18, -1), (-42, 0), y=LEHER + l), keluar=(-42, LEHER + l), tx=-2)

    def ha_h(lebih=0):
        l = lebih / Z
        return b(_masuk_jim(l), kepala_sambung(27, LEHER + l), mangkuk_jim(27, LEHER + l), dasar=LEHER + l - 8, tx=-2, dalam=(8, LEHER + l + 34))

    def ha_t(): return b(kepala_jim(), mangkuk_jim(), tx=-28, dalam=(-20, 34))

    # ---------- dal, ra
    def dal_t(): return b(g((-22, -50, .28), (-14, -38), (-5, -18), (-3, -5), (-12, 2), (-32, 6), (-50, 6), (-58, 0, .85), (-57, -15, .18)), tx=-26)

    def dal_h(): return b(g((2, 0), (-7, 0), (-14, -6), (-19, T * .25), (-26, T * .56, .28)), g((-10, -2, .8), (-22, 3), (-38, 8), (-53, 7), (-60, 0, .85), (-58, -15, .18)), tx=-28)

    def ra_t(): return b(g((-5, -36, .28), (1, -22), (0, -7), *ekor(0, -6)[1:]), tx=-16)

    def ra_h(): return b(pucuk(-16), g((-16, -17, .28), (-12, -4), *ekor(-13, -2)), tx=-30)

    # ---------- sin, sad, ta
    def gigi_sin(x): return [g((x, -14, .28), (x, -5), (x - 7, 0), (x - 13, -4, .9), (x - 16, -14, .28)), g((x - 16, -15, .28), (x - 16, -5), (x - 23, 0), (x - 29, -4, .9), (x - 32, -14, .28))]

    SIN0 = lambda: g((-2, -26, .28), (1, -18), (0, -5), (-7, 0), (-13, -4, .9), (-16, -14, .28))

    def sin_a(): return b(SIN0(), gigi_sin(0)[1], g((-32, -15, .28), (-32, -5), (-40, 0), (-58, 0)), keluar=(-58, 0), tx=-22)

    def sin_m(): return b(pucuk(), *gigi_sin(-16), g((-48, -15, .28), (-48, -5), (-56, 0), (-74, 0)), keluar=(-74, 0), tx=-34)

    def sin_t(): return b(SIN0(), gigi_sin(0)[1], mangkuk(-32), tx=-22)

    def sin_h(): return b(pucuk(), *gigi_sin(-16), mangkuk(-48), tx=-34)

    gelung_sad = lambda x=0: g((-62, -4, .5), (-48, -19), (-31, -31), (-12, -34), (0, -25), (-6, -10), (-26, -1), (-48, 1), (-61, 0), (-67, -5, .9), (-70, -17, .28), x=x)

    def sad_a(): return b(gelung_sad(), g((-70, -18, .28), (-70, -6), (-78, 0), (-94, 0)), keluar=(-94, 0), tx=-32)

    def sad_m(): return b(masuk(-28), gelung_sad(-8), g((-78, -18, .28), (-78, -6), (-86, 0), (-102, 0)), keluar=(-102, 0), tx=-40)

    def sad_t(): return b(gelung_sad(), mangkuk(-70, -2), tx=-32)

    def sad_h(): return b(masuk(-28), gelung_sad(-8), mangkuk(-78, -2), tx=-40)

    gelung_ta = lambda x=0, hujung=(): g((-56, -6, .6), (-42, -20), (-25, -31), (-8, -32), (1, -23), (-6, -9), (-32, 0), (-60, 1), *hujung, x=x)
    tiang_ta = lambda x=0: tegak(x - 44, T, 7, -8)
    HUJUNG = ((-78, 1, .9), (-94, -5, .16))

    def ta_a(): return b(gelung_ta(), g((-58, 1), (-84, 0)), *tiang_ta(), keluar=(-84, 0), tx=-24)

    def ta_m(): return b(masuk(-28), gelung_ta(-8), g((-66, 1), (-92, 0)), *tiang_ta(-8), keluar=(-92, 0), tx=-32)

    def ta_t(): return b(gelung_ta(0, HUJUNG), *tiang_ta(), tx=-24)

    def ta_h(): return b(masuk(-28), gelung_ta(-8, HUJUNG), *tiang_ta(-8), tx=-32)

    # ---------- ain
    def ain_t(): return b(g((-20, -31, .3), (-31, -38), (-45, -31), (-52, -17), (-44, -4), (-28, -2), (-11, -9), (2, -20, .28)),
                          g((-26, -3, .7), (-41, 9, .9), (-51, 26), (-53, 45), (-46, 62), (-30, 73), (-7, 77), (20, 74), (48, 65, .16)), tx=-28)

    def ain_a(): return b(g((-9, -37, .3), (-20, -45), (-34, -39), (-41, -26), (-37, -14), (-24, -7)), g((3, -18, .28), (-14, -9), (-38, -1), (-62, 0)), keluar=(-62, 0), tx=-22)

    kepala_ain = lambda: [g((2, 0), (-9, 0), (-19, -6), (-34, -23, .8)), g((-35, -24, .8), (-23, -28), (-7, -25, .75))]

    def ain_m(): return b(*kepala_ain(), g((-7, -26, .6), (-17, -11), (-32, -1), (-56, 0)), keluar=(-56, 0), tx=-21)

    def ain_h(): return b(*kepala_ain(), g((-7, -26, .6), (-19, -9), (-35, 6), (-47, 25), (-51, 44), (-44, 61), (-28, 72), (-5, 76), (22, 73), (50, 64, .16)), tx=-21)

    # ---------- fa, qaf, wau: mata bulat terbuka
    MATA = ((-9, -17, .7), (-22, -17, .9), (-28, -28, .85), (-19, -41), (-6, -37), (1, -20))
    mata_m = lambda x=0: g((-9, -1, .8), (-2, -14, .9), (-10, -29), (-23, -27, .9), (-28, -12, .85), (-19, -1, .9), x=x)

    def fa_a(): return b(g(*MATA, (-3, -6), (-16, 0), (-34, 0)), keluar=(-34, 0), tx=-14)

    def fa_m(): return b(masuk(-36), mata_m(-2), keluar=(-36, 0), tx=-16)

    def fa_t(): return b(g(*[(p[0], p[1] - 3, *p[2:]) for p in MATA], (-6, -8), (-26, 1), (-56, 6), *hujung_ba(-108)), tx=-14)

    def fa_h(): return b(g((2, 0), (-22, 0), (-52, 5), *hujung_ba(-108)), mata_m(-2), tx=-16)

    ekor_qaf = lambda x, y: ((x, y), (x - 13, y + 14), (x - 36, y + 23), (x - 60, y + 25), (x - 77, y + 17), (x - 84, y + 1, .9), (x - 80, y - 20, .18))

    def qaf_t(): return b(g(*MATA, *ekor_qaf(-1, 2)), tx=-14)

    def qaf_h(): return b(g((2, 0), (-9, 0), (-22, -1, .85), (-31, -10, .85), (-27, -24, .9), (-15, -26), (-8, -13), *ekor_qaf(-10, 6)), tx=-19)

    def wau_t(): return b(g(*MATA, *ekor(0, -8)), tx=-14)

    def wau_h(): return b(g((2, 0), (-9, 0), (-22, -1, .85), (-31, -10, .85), (-27, -24, .9), (-15, -26), (-8, -13), *ekor(-9, -4)), tx=-19)

    # ---------- kaf, lam
    lengan = lambda x=0: g((44, T + 2, .28), (34, T + 5, .85), (12, T + 14), (-16, T + 27), (-32, T + 39), (-37, T + 49, .85), x=x)
    badan = lambda x, *akhir: g((-37, T + 48, .85), (-20, T * .43), (-6, T * .26), (0, -11), (-7, -1), *akhir, x=x)

    def kaf_a(): return b(lengan(), badan(0, (-30, 0)), keluar=(-30, 0), tx=-14)

    def kaf_m(): return b(masuk(-14), lengan(-8), badan(-8, (-30, 0)), keluar=(-38, 0), tx=-22)

    kaf_kecil = lambda x=0: g((-38, -62, .3), (-43, -50, .9), (-30, -45), (-31, -34, .9), (-48, -30, .28), x=x)

    def kaf_t(): return b(*tegak(0, T, 9, -12), g((0, -13), (-6, -2), (-26, 3), (-52, 5), (-72, 2), (-81, -8, .85), (-80, -24, .18)), kaf_kecil(), tx=-38)

    def kaf_h(): return b(masuk(-16), *tegak(-10, T, 9, -12), g((-10, -13), (-16, -2), (-36, 3), (-62, 5), (-82, 2), (-91, -8, .85), (-90, -24, .18)), kaf_kecil(-10), tx=-48)

    def lam_a(): return b(*tegak(0, T, 9, -12), g((0, -13), (-5, -2), (-14, 0), (-28, 0)), keluar=(-28, 0), tx=-6)

    def lam_m(): return b(masuk(-16), *tegak(-10, T, 9, -12), g((-10, -13), (-15, -2), (-24, 0), (-38, 0)), keluar=(-38, 0), tx=-16)

    bawah_lam = lambda x=0: g((0, -16), (0, -3), (-7, 9), (-23, 17), (-42, 18), (-56, 10), (-62, -4, .85), (-58, -22, .18), x=x)

    def lam_t(): return b(*tegak(0, T, 9, -14), bawah_lam(), tx=-8)

    def lam_h(): return b(masuk(-14), *tegak(-10, T, 9, -14), bawah_lam(-10), tx=-18)

    # ---------- mim, ha
    ekor_mim = ((-38, 10), (-56, 24, .95), (-78, 37, .75), (-104, 47, .1)) if mursal else ((-38, 11), (-52, 28, .95), (-68, 45, .7), (-86, 60, .1))

    def mim_t(): return b(g((-25, -5, .8), (-19, -18, .9), (-8, -25), (1, -14), (0, -3, .9), (-12, -4), (-25, -1), *ekor_mim), tx=-12)

    def mim_a(): return b(g((-18, -9, .7), (-15, -22, .9), (-5, -27), (3, -15), (0, -5, .9), (-11, -8), (-22, -4), (-46, 0)), keluar=(-46, 0), tx=-9)

    def mim_m(): return b(masuk(-8), g((-7, 0), (-18, -4), (-32, -1), (-50, 0)), g((-10, -1, .7), (-9, 12, .85), (-19, 21, .9), (-32, 17, .85), (-36, 2, .7)), keluar=(-50, 0), tx=-22)

    def mim_h(): return b(masuk(-11), g((-6, 1, .8), (-13, -14, .9), (-24, -15), (-31, -3), (-22, 8, .85), (-8, 4, .8)), g((-26, -3, .9), *[(x - 8, y + 1, *k) for x, y, *k in ekor_mim]), tx=-18)

    def he_a(): return b(g((-26, -50, .28), (-13, -37, .9), (-3, -19), (1, -5), (-8, 1), (-28, 1), (-43, -6, .9), (-43, -20, .85), (-31, -30, .8), (-19, -20, .75), (-17, -2, .6)), g((-6, 0), (-34, 0), (-60, 0)), keluar=(-60, 0), tx=-20)

    def he_m(): return b(masuk(-54), g((-12, -1, .8), (-13, -18, .8), (-23, -44, .28)), g((-23, -44, .28), (-28, -26, .55), (-27, -4, .85), (-24, 12, .9), (-12, 22), (-1, 17, .9), (-4, 4, .7), (-14, -1, .7)), keluar=(-54, 0), tx=-22)

    def he_h(): return b(g((2, 0), (-8, 0), (-15, -8), (-21, -32, .28)), g((-20, -31, .3), (-34, -20, .9), (-41, -6), (-31, 4), (-15, 2), (-12, -12, .9), (-20, -30, .3)), tx=-24)

    def he_t(): return b(g((-19, -43, .28), (-8, -31, .9), (1, -15), (-3, -2), (-17, 4), (-31, -1), (-35, -15, .9), (-26, -29, .85), (-14, -39, .3)), tx=-17)

    # ---------- lam-alif: gelung di bawah, dua lengan terbuka lebar
    def la_t():
        t, X = T + 6, lambda x: -41 + (x + 41) * T / -106
        return b(g((X(-102), t, .3), (X(-96), t + 8), (X(-72), t * .62), (X(-53), t * .33), (-41, -14), (-44, 0), (-56, 5), (-65, -3, .9), (-59, -19, .6), (X(-39), t * .5, .9), (X(-14), t * .84, .92), (X(2), t - 2, .24)), tx=-50)

    def la_h():
        t, X = T + 6, lambda x: -23 + (x + 23) * T / -106
        return b(masuk(-16), *tegak(-10, T, 9, -12), g((-10, -13), (-17, 0), (-30, 5), (-48, 7, .16)), g((X(-84), t, .3), (X(-78), t + 8), (X(-54), t * .55), (X(-33), t * .24), (-23, 0, .85)), tx=-46)

    def hamza_t(): return b(g((-9, -36, .3), (-20, -44), (-32, -38), (-36, -26), (-26, -17), (-8, -21, .4)), g((2, -23, .28), (-14, -13), (-34, -5), (-50, -1, .18)), tx=-24)

    def kehe_t(): return b(lengan(), badan(0, (-28, 4), (-56, 6), *hujung_ba(-104)), tx=-48)

    def kehe_h(): return b(masuk(-14), lengan(-8), badan(-8, (-28, 4), (-56, 6), *hujung_ba(-104)), tx=-56)

    return {
        'alif': (alif_t, None, None, alif_h), 'ba': (ba_t, gigi_a, gigi_m, ba_h), 'nun': (nun_t, gigi_a, gigi_m, nun_h),
        'ya': (ya_t, gigi_a, gigi_m, ya_h), 'jim': (ha_t, ha_a, ha_m, ha_h), 'dal': (dal_t, None, None, dal_h),
        'ra': (ra_t, None, None, ra_h), 'sin': (sin_t, sin_a, sin_m, sin_h), 'sad': (sad_t, sad_a, sad_m, sad_h),
        'to': (ta_t, ta_a, ta_m, ta_h), 'ain': (ain_t, ain_a, ain_m, ain_h), 'fa': (fa_t, fa_a, fa_m, fa_h),
        'qaf': (qaf_t, fa_a, fa_m, qaf_h), 'kaf': (kaf_t, kaf_a, kaf_m, kaf_h), 'lam': (lam_t, lam_a, lam_m, lam_h),
        'mim': (mim_t, mim_a, mim_m, mim_h), 'ha': (he_t, he_a, he_m, he_h), 'wau': (wau_t, None, None, wau_h),
        'kehe': (kehe_t, kaf_a, kaf_m, kehe_h), 'la': (la_t, None, None, la_h), 'hamza': (hamza_t, None, None, None)}


class Muhaqqaq(GayaPena):
    pena = Pena(46, 60, 3, 4)
    EKOR = {'ra': 190, 'wau': 190, 'mim': 190, 'nun': 40, 'sin': 40, 'sad': 40, 'qaf': 40, 'ya': 40, 'lam': 30, 'ba': 25, 'fa': 25, 'kaf': 20, 'kehe': 25, 'dal': 15}
    KEPALA = {'kaf': 150, 'kehe': 150, 'jim': 15}
    RAPAT, KATA, TEGAK = 24, 100, 62
    ATAS, BARIS, ALIF = -200, 900, (8, 10.5)
    BAWAH = {'ha', 'mim'}
    TITIK, JAUH, TITIK_K = 46, 90, .84
    TANDA_K = .3            # Muhaqqaq: baris ditulis dengan pena yang jauh lebih halus dari hurufnya
    GARIS = {'L': 150}
    BESAR = .8

    def rangka(s):
        return huruf(s.pena)

    def tanda_kecil(s, jenis, p, L):
        """fathah panjang dan lurus dengan kait kecil di hujung"""
        a = [(L / 2, -L * .2, .9), (0, 0, .9), (-L / 2, L * .2, .9), (-L / 2 - 1, L * .2 + 9, .6)]
        if jenis in ('fatha', 'kasra'):
            return [p.g(*a)]
        if jenis in ('fathatan', 'kasratan'):
            return [p.g(*a), p.g(*a, x=-5, y=30)]


class Raihani(Muhaqqaq):
    pena = Pena(31, 58, 2.5, 3.6)
    TITIK, TITIK_K, TANDA_K = 34, 1., .42
    ALIF = (8, 10.5)
    EKOR = {**Muhaqqaq.EKOR, 'ra': 230, 'wau': 230, 'mim': 230}
    RAPAT, KATA, TEGAK = 22, 84, 50
    ATAS, BARIS = -160, 760
    GARIS = {'L': 104}
    BESAR = .84

    def rangka(s):
        return huruf(s.pena, -80, True)


gaya = lambda nama='muhaqqaq': (Raihani if nama == 'raihani' else Muhaqqaq)(nama)
