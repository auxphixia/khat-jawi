"""Diwani: semua huruf melengkung, batang tinggi berbentuk S, kata menuruni garis, ekor panjang ke kiri.

Garis sambung ialah dasar lendut: setiap huruf masuk mendatar di (0, 0) dan keluar mendatar sedikit lebih rendah. Hanya gigi
(ba, sin, nun, ya) dan ra naik dulu ke satu pucuk nipis.

Bentuk dipelajari dari helaian Mehmed İzzet (1841-1904), "Izzet 44" dan "Diwani Izzet al Karkuki" di Wikimedia Commons (KREDIT.md).
Diwani Jali memakai huruf yang sama; ruang kosongnya dipenuhi hiasan halus antara dua garis lurus (lihat penuh()).
Nod dalam perseratus kecil: mata pena = 17.
"""
import numpy as np
from scipy.ndimage import distance_transform_edt
from shapely import affinity as af
from shapely.geometry import Point

from ..bentuk import Bentuk
from .mata import GayaPena, Pena

Z = 2.7
P = Pena(46, 60, 4, Z)
g = P.g


def b(*strok, keluar=None, dasar=0, tx=0, dalam=None):
    return Bentuk(list(strok), keluar and (keluar[0] * Z, keluar[1] * Z), dasar * Z, tx * Z, dalam and (dalam[0] * Z, dalam[1] * Z))


naik = lambda: g((2, -.6, .92), (-5, -3, .75), (-11, -14, .28))        # garis sambung naik jadi pucuk
jambul = lambda x, y: g((x, y, .25), (x - 6, y + 11, .36), (x - 8, y + 26, .12))       # rambut halus di kepala batang


def alif_t():
    return b(g((-16, -102, .22), (-10, -90, .85), (-1, -64, .95), (2, -36, .95), (-5, -10, .85), (-21, 6, .5), (-42, 13, .12)), jambul(-16, -102), tx=-4)


def alif_h():
    return b(g((2, -.6, .92), (-9, 4, .92), (-19, -1, .85), (-23, -20, .75), (-25, -50, .9), (-32, -80, .92), (-42, -104, .22)), jambul(-42, -104), dasar=4, tx=-26)


def ba_t():
    return b(g((0, -34, .3), (-2, -16, .9), (-16, -1), (-44, 6), (-72, 2), (-86, -12, .7), (-84, -28, .22)), tx=-44)


def ba_h():
    return b(naik(), g((-11, -15, .28), (-17, 0, .88), (-40, 11), (-68, 11), (-90, -1, .9), (-97, -17, .45), (-92, -30, .2)), dasar=10, tx=-56)


def gigi_a():
    return b(g((3, -38, .3), (3, -19, .9), (-4, -5), (-20, 1, .92)), keluar=(-20, 1), tx=-6)


def gigi_m():
    return b(naik(), g((-11, -15, .28), (-13, -3, .85), (-20, 5), (-34, 7, .92)), keluar=(-34, 7), tx=-16)


def nun_t():
    return b(g((-36, -34, .28), (-30, -54, .88), (-16, -60), (-3, -44), (-3, -16, .9), (-20, 3), (-42, 4), (-58, -12, .88), (-58, -38, .6), (-46, -62, .2)), tx=-30, dalam=(-30, -24))


bowl = lambda x, y: g((x, y, .3), (x - 1, y + 18, .85), (x - 6, y + 40, .9), (x - 25, y + 55), (x - 47, y + 51), (x - 58, y + 32, .88), (x - 56, y + 7, .55), (x - 45, y - 14, .2))


def nun_h():
    return b(naik(), bowl(-11, -15), dasar=20, tx=-41, dalam=(-40, 3))


def ya_t():
    return b(g((0, -58, .4), (-12, -65, .88), (-26, -56, .9), (-28, -40, .9), (-11, -31), (0, -23, .9), (-4, -4, .9), (-22, 8), (-46, 5), (-59, -14, .85), (-54, -40, .5), (-42, -57, .2)), tx=-32)


def ya_h():
    return b(g((2, -.6, .92), (-10, 2, .9), (-20, 11, .9), (-20, 24, .9), (-6, 30), (1, 38, .9), (-3, 56, .9), (-21, 69), (-44, 65), (-57, 44, .85), (-52, 18, .5), (-40, 1, .2)), dasar=42, tx=-31)


kepala_jim = lambda x=0, y=0: g((-46, -6, .25), (-38, -19, .9), (-21, -19), (0, -13, .9), x=x, y=y)
mangkuk_jim = lambda x=0, y=0: g((0, -13, .9), (-20, -2, .8), (-43, 18, .75), (-55, 42, .85), (-49, 64), (-26, 74), (3, 67, .85), (26, 50, .2), x=x, y=y)
masuk_jim = lambda l: g((2, -.6, .92), (-12, 4, .85), (-30, 16 + l * .5, .7), (-41, 28 + l, .5), (-44, 38 + l, .25))


def ha_a():
    return b(kepala_jim(), g((0, -13, .9), (-16, -3, .85), (-34, 7, .92), (-52, 11, .92)), keluar=(-52, 11), tx=-24)


def ha_m(lebih=0):
    l = lebih / Z
    return b(masuk_jim(l), kepala_jim(2, 44 + l), g((2, -13, .9), (-14, -3, .85), (-32, 7, .92), (-50, 11, .92), y=44 + l), keluar=(-50, 55 + l), tx=-10)


def ha_h(lebih=0):
    l = lebih / Z
    return b(masuk_jim(l), kepala_jim(2, 44 + l), mangkuk_jim(2, 44 + l), dasar=58 + l, tx=-10, dalam=(-12, 78 + l))


def ha_t():
    return b(kepala_jim(), mangkuk_jim(), tx=-24, dalam=(-14, 34))


def dal_t():
    return b(g((-36, -40, .28), (-29, -57, .88), (-16, -63), (-4, -50), (-4, -28, .9), (-15, -7, .88), (-34, 3), (-56, 6, .75), (-80, 7, .1)), tx=-20)


def dal_h():
    return b(g((2, -.6, .92), (-7, 3), (-15, 0, .85), (-22, -13, .8), (-27, -34, .22)), g((-15, -1, .85), (-26, 11, .92), (-44, 17, .85), (-68, 18, .1)), dasar=14, tx=-17)


def ra_t():
    return b(g((-2, -55, .5), (-5, -48, .92), (-14, -28, .9), (-26, -8, .9), (-44, 3), (-76, 6, .1)), tx=-12)


def ra_h():
    # tiada pucuk: terus jatuh serong dari garis sambung, kaki pendek di bawah; dal pula tegak dan duduk di atas garis
    return b(g((2, -.6, .92), (-9, 1, .92), (-18, 11, .8), (-29, 31, .62), (-42, 50, .62), (-56, 60, .75), (-80, 61, .1)), dasar=40, tx=-26)


kecil = lambda x, y: g((x, y, .28), (x - 2, y + 11, .85), (x - 9, y + 16), (x - 16, y + 12, .75), (x - 20, y + 3, .28))


def sin_a():
    return b(g((3, -36, .3), (2, -18, .9), (-5, -4), (-13, -7, .78), (-18, -17, .28)), kecil(-18, -18), g((-38, -16, .28), (-40, -5, .85), (-47, 3), (-60, 6, .92)), keluar=(-60, 6), tx=-24)


def sin_m():
    return b(naik(), kecil(-11, -15), kecil(-31, -13), g((-51, -11, .28), (-53, 0, .85), (-60, 8), (-73, 11, .92)), keluar=(-73, 11), tx=-36)


def sin_t():
    return b(g((3, -36, .3), (2, -18, .9), (-5, -4), (-13, -7, .78), (-18, -17, .28)), kecil(-18, -18), bowl(-38, -16), tx=-24)


def sin_h():
    return b(naik(), kecil(-11, -15), kecil(-31, -13), bowl(-51, -11), dasar=24, tx=-36)


gelung = lambda x=0, y=0: g((-48, 0, .55), (-43, -22, .7), (-27, -43, .9), (-8, -48), (-1, -34), (-13, -13, .92), (-34, 0), (-50, 1, .9), (-60, -11, .3), x=x, y=y)
masuk = lambda x, y: g((2, -.6, .92), (x, y, .92))


def sad_a():
    return b(gelung(), g((-60, -12, .28), (-62, -1, .85), (-69, 7), (-84, 10, .92)), keluar=(-84, 10), tx=-24)


def sad_m():
    return b(masuk(-28, 6), gelung(-6, 5), g((-66, -7, .28), (-68, 4, .85), (-75, 12), (-90, 15, .92)), keluar=(-90, 15), tx=-30)


def sad_t():
    return b(gelung(), bowl(-60, -11), tx=-24)


def sad_h():
    return b(masuk(-28, 6), gelung(-6, 5), bowl(-66, -6), dasar=24, tx=-30)


tiang = lambda x=0, y=0: [g((-40, -106, .22), (-34, -93, .88), (-26, -62, .95), (-28, -28, .9), (-38, -2, .5), x=x, y=y), jambul(-40 + x, -106 + y)]
gelung_ta = lambda x, y, *akhir: g((-48, 0, .55), (-43, -22, .7), (-27, -43, .9), (-8, -48), (-1, -34), (-13, -13, .92), (-34, 0), (-56, 5), *akhir, x=x, y=y)


def ta_a():
    return b(gelung_ta(0, 0, (-74, 7, .92)), *tiang(), keluar=(-74, 7), tx=-12)


def ta_m():
    return b(masuk(-28, 6), gelung_ta(-6, 5, (-74, 7, .92)), *tiang(-6, 5), keluar=(-80, 12), tx=-18)


def ta_t():
    return b(gelung_ta(0, 0, (-74, 2, .85), (-86, -8, .2)), *tiang(), tx=-12)


def ta_h():
    return b(masuk(-28, 6), gelung_ta(-6, 5, (-74, 2, .85), (-86, -8, .2)), *tiang(-6, 5), dasar=8, tx=-18)


mangkuk_ain = lambda x=0, y=0: g((-24, -21, .8), (-46, 0, .7), (-58, 27, .8), (-51, 51), (-27, 61), (4, 53, .85), (27, 36, .2), x=x, y=y)


def ain_t():
    return b(g((-6, -37, .3), (-18, -47, .88), (-32, -39, .9), (-27, -24, .9), (0, -33, .35)), mangkuk_ain(), tx=-18)


def ain_a():
    return b(g((-7, -38, .3), (-19, -48, .88), (-33, -39, .9), (-30, -22, .9), (-20, -15, .7)), g((3, -24, .25), (-14, -11, .9), (-34, -1), (-52, 3, .92)), keluar=(-52, 3), tx=-20)


def ain_m():
    return b(*tudung(), g((-6, -21, .9), (-15, -3, .92), (-40, 8, .92)), keluar=(-40, 8), tx=-16)


def ain_h():
    return b(*tudung(), g((-6, -21, .9), (-14, -4, .85)), mangkuk_ain(9, 15), dasar=26, tx=-16)


KEPALA = ((-10, -43, .85), (-22, -45, .9), (-27, -58, .9), (-16, -71, .9), (-4, -61), (0, -42))
MATA = ((2, -.6, .92), (-15, 3, .85), (-30, -8, .8), (-28, -27, .8), (-14, -32, .8), (-5, -15, .88))         # fa, qaf, wau: terbuka
tudung = lambda: [g((2, -.6, .92), (-8, -1, .85), (-20, -12, .85)), g((-30, -18, .4), (-18, -20, .95), (-4, -23, .85))]     # ain: penuh dan rata di atas


def fa_a():
    return b(g(*KEPALA, (-7, -18, .92), (-22, -4), (-42, 1, .92)), keluar=(-42, 1), tx=-14)


def fa_m():
    return b(g(*MATA, (-12, -1), (-24, 5), (-38, 7, .92)), keluar=(-38, 7), tx=-15)


def fa_t():
    return b(g(*KEPALA, (-7, -18, .92), (-31, 1), (-62, 7), (-92, 1), (-105, -14, .65), (-102, -30, .2)), tx=-14)


def fa_h():
    return b(g(*MATA, (-14, 1), (-40, 12), (-70, 11), (-93, -1, .9), (-100, -17, .45), (-95, -30, .2)), dasar=10, tx=-15)


def qaf_t():
    return b(g(*KEPALA, (-2, -14, .9), (-18, 6), (-41, 9), (-57, -8, .88), (-58, -34, .5), (-47, -53, .2)), tx=-14)


def qaf_h():
    return b(g(*MATA, (-4, 10, .9), (-20, 31), (-43, 34), (-58, 17, .88), (-58, -8, .5), (-47, -27, .2)), dasar=22, tx=-15)


def wau_t():
    return b(g(*KEPALA, (-7, -19, .9), (-24, -1), (-48, 7, .85), (-82, 10, .1)), tx=-14)


def wau_h():
    return b(g(*MATA, (-7, 6, .9), (-21, 24), (-43, 34, .85), (-79, 39, .1)), dasar=26, tx=-15)


# lengan kaf: rambut panjang yang terapung di atas badan
lengan = lambda x=0, y=0: [g((66, -146, .16), (57, -122, .5), (37, -92, .42), (12, -71, .42), (-18, -60, .3), x=x, y=y), g((66, -146, .16), (66, -128, .34), (63, -112, .12), x=x, y=y)]


def kaf_a():
    return b(*lengan(), g((-18, -61, .35), (-5, -45, .9), (0, -24), (-7, -6, .92), (-26, 2, .92)), keluar=(-26, 2), tx=0)


def kaf_m():
    return b(*lengan(-8, 6), masuk(-20, 6), g((-26, -55, .35), (-13, -39, .9), (-8, -18), (-15, 1, .92), (-36, 8, .92)), keluar=(-36, 8), tx=-10)


def kaf_t():
    return b(*lengan(), g((-18, -61, .35), (-5, -45, .9), (0, -24), (-9, -5, .92), (-36, 5), (-68, 5), (-90, -8, .8), (-90, -26, .2)), tx=-40)


def kaf_h():
    return b(*lengan(-8, 6), masuk(-20, 6), g((-26, -55, .35), (-13, -39, .9), (-8, -18), (-17, 1, .92), (-44, 11), (-76, 11), (-98, -2, .8), (-98, -20, .2)), dasar=9, tx=-48)


def lam_a():
    return b(g((-17, -110, .22), (-11, -96, .88), (-2, -64, .95), (0, -32, .92), (-7, -8, .9), (-26, 2, .92)), jambul(-17, -110), keluar=(-26, 2), tx=-2)


def lam_m():
    return b(masuk(-20, 5), g((-29, -106, .22), (-23, -92, .88), (-14, -60, .95), (-12, -26, .92), (-18, -3, .9), (-38, 7, .92)), jambul(-29, -106), keluar=(-38, 7), tx=-13)


batang_lam = lambda x, y: [g((-15, -114, .22), (-9, -100, .88), (0, -68, .95), (2, -34, .92), (-2, -5, .9), (-18, 14), (-41, 16), (-56, 0, .88), (-56, -25, .5), (-45, -44, .2), x=x, y=y), jambul(-15 + x, -114 + y)]


def lam_t():
    return b(*batang_lam(0, 0), tx=0)


def lam_h():
    return b(masuk(-19, 5), *batang_lam(-12, 3), dasar=12, tx=-12)


def mim_t():
    return b(g((-20, -20, .9), (-19, -34, .9), (-5, -35), (-2, -19), (-17, -7), (-33, 4, .9), (-43, 24, .75), (-50, 52, .55), (-64, 74, .12)), tx=-12)


def mim_a():
    return b(g((-18, -17, .9), (-18, -32, .9), (-5, -33), (-2, -16), (-14, -4, .92), (-33, 2, .92)), keluar=(-33, 2), tx=-10)


def mim_m():
    return b(g((2, -.6, .92), (-5, 6, .9), (-4, 16), (-13, 23), (-21, 14, .9), (-40, 9, .92)), masuk(-30, 8), keluar=(-40, 9), tx=-14)


def mim_h():
    return b(g((2, -.6, .92), (-6, 4, .9), (-3, 14), (-13, 21), (-21, 11, .9)), g((-10, 14), (-27, 18), (-40, 30, .88), (-48, 52, .7), (-54, 76, .5), (-68, 96, .12)), dasar=24, tx=-14)


def he_a():
    return b(g((-26, -66, .25), (-12, -52, .88), (0, -28), (-9, -7, .9), (-28, 1, .9), (-45, -6, .8), (-45, -23, .75), (-29, -31, .75), (-19, -20, .75), (-26, -2, .8)), g((-14, -3, .9), (-34, 3), (-56, 6, .92)), keluar=(-56, 6), tx=-22)


def he_m():
    return b(g((2, -.6, .92), (-16, 3, .9), (-30, -8, .85), (-28, -23, .85), (-17, -24, .85), (-14, -9, .85), (-19, 12, .9), (-31, 22, .85), (-40, 15, .8), (-34, 4, .8)), masuk(-50, 9), keluar=(-50, 9), tx=-20)


def he_h():
    return b(g((2, -.6, .92), (-9, 5), (-22, 1, .9), (-36, -3), (-46, 7, .7), (-52, 24, .18)), dasar=5, tx=-22)


def he_t():
    return b(g((-34, -56, .35), (-38, -32, .85), (-33, -7, .9), (-18, 2), (-4, -12, .9), (0, -34), (-10, -51), (-26, -44, .9), (-35, -24, .6)), tx=-18)


def la_t():
    return b(g((2, -110, .22), (7, -96, .88), (3, -62, .95), (-11, -29, .92), (-28, -7, .9), (-42, 0, .9), (-50, -9, .5)), jambul(2, -110),
             g((-56, -104, .22), (-50, -90, .88), (-40, -58, .92), (-39, -26, .9), (-48, -5, .5)), jambul(-56, -104), tx=-24)


def la_h():
    return b(masuk(-18, 4), g((-24, -108, .22), (-18, -94, .88), (-10, -62, .95), (-10, -26, .92), (-19, -1, .9), (-34, 6), (-48, 0, .75)), jambul(-24, -108),
             g((-84, -96, .22), (-77, -83, .88), (-60, -54, .92), (-45, -24, .9), (-36, 4, .8)), jambul(-84, -96), dasar=5, tx=-28)


def hamza_t():
    return b(g((-6, -44, .25), (-18, -52, .75), (-28, -41, .8), (-19, -30, .75), (0, -36, .3)), g((-16, -31, .5), (-27, -17, .75), (-50, -8, .15)), tx=-15)


class Diwani(GayaPena):
    pena = P
    EKOR = {'ra': 130, 'wau': 130, 'dal': 110, 'mim': 90, 'alif': 60, 'nun': 20, 'sin': 20, 'sad': 20, 'qaf': 20, 'ya': 20, 'lam': 20, 'ba': 20, 'fa': 20, 'kaf': 20, 'kehe': 20, 'ha': 60}
    KEPALA = {'kaf': 170, 'kehe': 170, 'jim': 30, 'alif': 10, 'lam': 10}
    RAPAT, KATA, TEGAK, LEBIH = 18, 62, 40, 50
    ATAS, BARIS, ALIF, TITIK, JAUH = -190, 760, (5, 8), 46, 90
    BAWAH = {'ha', 'mim'}
    BESAR = 1.05
    GARIS = {'L': 100}
    TITIK_K, TANDA_K = .8, .32
    DUA, TIGA = 'sengkang', 'titik'
    TINGGI_ANGKA, TANDA_BESAR = .68, .95
    PENUH = False

    def __init__(s, nama=''):
        super().__init__(nama)
        if nama == 'diwani-jali':
            s.PENUH, s.DUA, s.BARIS, s.BESAR = True, 'titik', 860, .98

    def sambung(s, x, y, L):
        """sambungan yang dipanjangkan melendut dalam"""
        d = min(L * .1, 26)
        return [P.g((x / Z, y / Z, .92), ((x - L * .5) / Z, (y + d) / Z), ((x - L) / Z, y / Z, .92))]

    # ---------- Jali: ruang di antara huruf dipenuhi hiasan halus ----------
    def penuh(s, semua, tanda):
        ink = [q.poli for G in semua for q in G] + [t[2] for t in tanda]
        x0, y0 = min(p.bounds[0] for p in ink) - 10, min(p.bounds[1] for p in ink) - 6
        x1, y1 = max(p.bounds[2] for p in ink) + 10, max(p.bounds[3] for p in ink) + 6
        from ..eksport import Kanvas
        k = Kanvas(ink, 0, 0, 10)
        z = .25
        k.x0, k.y0, k.vw, k.vh, k.z, k.W, k.H = x0, y0, x1 - x0, y1 - y0, z, int((x1 - x0) * z) + 1, int((y1 - y0) * z) + 1
        jauh = distance_transform_edt(k.topeng(ss=2) < .05) / z
        acak, hasil = np.random.default_rng(11), []
        # tanda ihmal sahaja (v, cangkuk, sin, ha, ra kecil): bukan bentuk baris, supaya bacaan tidak keliru
        # lebih halus dan lebih nipis daripada baris biasa, supaya huruf kekal paling gelap
        r = lambda jenis, k, p=0: af.rotate(s.rupa(jenis, k=k, tekan=.5), p)
        # hanya v, cangkuk dan ra kecil: sin, ha dan kaf kecil boleh disalah baca sebagai fathah, sukun dan hamzah
        besar = [('v', r('v', .85)), ('tirnak', r('tirnak', .9)), ('ra', r('ra', .85)), ('v', r('v', .7, 16)), ('ra', r('ra', .75, -20)), ('tirnak', r('tirnak', .75, -14)), ('cangkuk', r('tirnakb', .8)), ('cangkuk', r('tirnakb', .7, 14))]
        sedang = [('v', r('v', .5)), ('tirnak', r('tirnak', .55)), ('ra', r('ra', .55)), ('cangkuk', r('tirnakb', .5))]
        titik = [('titik', Point(0, 0).buffer(4.4, 5))]
        letak = []
        for jari, bentuk, ruang in ((33, besar, 17), (21, sedang, 13), (4.4, titik, 12)):
            calon = np.argwhere(jauh > jari + ruang)
            acak.shuffle(calon)
            m = int((2 * jari + ruang) * z) + 2         # hanya kawasan sekeliling hiasan baharu yang berubah
            for j, i in calon:
                if jauh[j, i] <= jari + ruang:
                    continue
                x, y = x0 + i / z, y0 + j / z
                if bentuk is titik:
                    jenis, q = titik[0]
                else:           # jangan ulang tanda yang sama bersebelahan
                    dekat = {t for t, u, v in letak if (u - x) ** 2 + (v - y) ** 2 < 150 ** 2}
                    pilih = [b for b in bentuk if b[0] not in dekat] or bentuk
                    jenis, q = pilih[int(acak.integers(len(pilih)))]
                    letak.append((jenis, x, y))
                hasil.append((None, 'titikhalus' if bentuk is titik else 'halus', af.translate(q, x, y), None))
                a, c = max(0, j - m), max(0, i - m)
                kawasan = jauh[a:j + m + 1, c:i + m + 1]
                yy, xx = np.ogrid[a:a + kawasan.shape[0], c:c + kawasan.shape[1]]
                np.minimum(kawasan, np.hypot((xx - i) / z, (yy - j) / z) - jari, out=kawasan)
        return hasil

    def rangka(s):
        return {
            'alif': (alif_t, None, None, alif_h), 'ba': (ba_t, gigi_a, gigi_m, ba_h), 'nun': (nun_t, gigi_a, gigi_m, nun_h),
            'ya': (ya_t, gigi_a, gigi_m, ya_h), 'jim': (ha_t, ha_a, ha_m, ha_h), 'dal': (dal_t, None, None, dal_h),
            'ra': (ra_t, None, None, ra_h), 'sin': (sin_t, sin_a, sin_m, sin_h), 'sad': (sad_t, sad_a, sad_m, sad_h),
            'to': (ta_t, ta_a, ta_m, ta_h), 'ain': (ain_t, ain_a, ain_m, ain_h), 'fa': (fa_t, fa_a, fa_m, fa_h),
            'qaf': (qaf_t, fa_a, fa_m, qaf_h), 'kaf': (kaf_t, kaf_a, kaf_m, kaf_h), 'lam': (lam_t, lam_a, lam_m, lam_h),
            'mim': (mim_t, mim_a, mim_m, mim_h), 'ha': (he_t, he_a, he_m, he_h), 'wau': (wau_t, None, None, wau_h),
            'kehe': (kaf_t, kaf_a, kaf_m, kaf_h), 'la': (la_t, None, None, la_h), 'hamza': (hamza_t, None, None, None)}


gaya = Diwani
