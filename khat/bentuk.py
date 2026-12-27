"""Semua huruf Jawi dan Arab dalam empat bentuk: tunggal (t), awal (a), tengah (m), akhir (h).

Setiap bentuk dilukis dalam rangka sendiri: titik sambung kanan di (0, 0) untuk m dan h, sambungan kiri di
(keluar). Garis sambung mendatar di y = 0 dan y ke bawah, jadi mana-mana dua huruf boleh bertemu.
Goresan F(...) datang dari lembaran 1866; N(...) lukisan sendiri (lihat rujukan/kaedah.md).
"""
from . import huruf as H
from .pena import F, N, St, bbox, chain, mv, np, rev
from .tanda import hamzah

PENA0 = (-3.5, 15.5)        # separuh mata pena pada titik sambung


class Bentuk:
    def __init__(s, g, keluar=None, dasar=0, tx=None, dalam=None):
        s.g, s.keluar, s.dasar, s.tx, s.dalam = g, keluar, dasar, tx, dalam


def J(x, y=0, n=9):
    """potongan sambungan di garis dasar"""
    c = np.c_[np.linspace(x + 8, x - 8, n), np.full(n, float(y))]
    return St(c, np.tile(np.array(PENA0, float), (n, 1)))


def K(q, x, y):
    """alih goresan supaya titik lembaran (x, y) jatuh di (0, 0)"""
    return q.mv(-x, -y)


def runcing(q, a=0, b=0, m=.1):
    return q.taper(a, b, m)


def naik(gs, puncak, y0=-110, kepala=100):
    """panjangkan huruf tegak sampai puncak; kepala yang dipotong kekal bentuknya"""
    T = min((q.c[:, 1] - abs(q.h[:, 1])).min() for q in gs)

    def f(q):
        y = q.c[:, 1]
        return St(np.c_[q.c[:, 0], y + (puncak - T) * np.clip((y0 - y) / (y0 - (T + kepala)), 0, 1)], q.h)
    return [f(q) for q in gs]


PUNCAK = -470


def pucuk(x=0, t=-46):
    """hujung sambungan yang naik menjadi pucuk sebelum gigi, mangkuk atau ekor"""
    return chain(J(x), N([(x - 24, 3, 29), (x - 41, -6, 19), (x - 51, t * .5, 9), (x - 56, t, 2)]), r=6)


def turun(x, t=-46, w=29):
    """dari pucuk (x - 56, t) turun ke garis dasar"""
    return N([(x - 55, t - 2, 3), (x - 54, t * .55, 17), (x - 62, -8, w - 3), (x - 84, 5, w + 1)])


# ---------------------------------------------------------------- gigi: ba ta tha nun ya (awal, tengah)
def gigi_a():
    return Bentuk([chain(H.gigi(-14, -6), J(-105), r=12)], (-105, 0), tx=-30)


def gigi_m():
    a = pucuk(0, -84)
    b = N([(-54, -88, 3), (-49, -68, 18), (-51, -36, 26), (-63, -8, 28), (-88, 5, 31)])
    return Bentuk([a, chain(b, J(-135), r=10)], (-135, 0), tx=-60)


def ba_h():
    b = chain(N([(415, 452, 6), (410, 468, 20)]), F('kafba', 3).cut((392, 466), (59, 440)), r=8).taper(0, 40, .12)
    return Bentuk([pucuk(), b.mv(-56 - 414, -46 - 452)], tx=-235)


def ba_t():
    b = chain(N([(424, 396, 3), (430, 418, 20), (427, 446, 27), (408, 470, 25)]), F('kafba', 3).cut((385, 470), (59, 440)), r=8).taper(0, 40, .12)
    return Bentuk([b.mv(-430, -512)], tx=-185)


def nun_h():
    b = runcing(F('nunfin', 0), 0, 45)
    b = St(b.c[40:], b.h[40:])
    return Bentuk([pucuk(0, -60), b.mv(-48 - 2330, -46 - 462)], dasar=30, tx=-190)


def nun_t():
    g = H.nun()
    x = bbox(g)[2]
    return Bentuk(mv(g, -x, -560), tx=-150)


def ya_h():
    a = chain(J(0), N([(-24, 14, 29), (-52, 32, 30), (-78, 40, 32)]), r=9)
    b = F('yafin', 1).cut((3372, 648), (3190, 668)).taper(0, 40, .12)
    return Bentuk([a, K(b, 3448, 606)], dasar=55, tx=-120)


def ya_t():
    a = N([(3492, 528, 3), (3497, 548, 20), (3485, 578, 30), (3445, 612, 33), (3400, 636, 31), (3374, 648, 29)])
    b = F('yafin', 1).cut((3372, 648), (3190, 668)).taper(0, 40, .12)
    return Bentuk(mv([a, b], -3497, -700), tx=-170)


# ---------------------------------------------------------------- jim ha kha
def _palang():
    return F('jim', 1)


def ha_a():
    g = [_palang(), N([(1164, 366, 22), (1148, 376, 28), (1124, 388, 30), (1062, 426, 33), (990, 462, 34), (930, 480, 32)])]
    g[1] = chain(g[1], J(880, 486), r=12)
    return Bentuk(mv(g, -1190, -486), (880 - 1190, 0), tx=-130)


RUANG_JIM = 78              # turun dari garis huruf sebelumnya ke palang jim


def _masuk_jim(lebih):
    """dari garis huruf sebelumnya, melengkung turun ke hujung kiri palang"""
    y = 356 - RUANG_JIM - lebih
    return chain(J(1012, y), N([(984, y + 6, 30), (958, y + 24, 26), (942, y + 48, 21)] + ([(934, y + 48 + lebih * .6, 20)] if lebih else []) + [(932, 344, 25), (938, 358, 29)]), r=8), y


def ha_m(lebih=0):
    a, y = _masuk_jim(lebih)
    b = chain(N([(1164, 366, 22), (1148, 376, 28), (1124, 388, 30), (1062, 426, 33), (990, 462, 34), (940, 478, 32)]), J(890, 486), r=12)
    return Bentuk(mv([a, _palang(), b], -1012, -y), (890 - 1012, 486 - y), tx=20)


def ha_h(lebih=0):
    a, y = _masuk_jim(lebih)
    return Bentuk(mv([a, _palang(), F('jim', 2)], -1012, -y), dasar=490 - y, tx=60, dalam=(1068 - 1012, 540 - y))


def ha_t():
    return Bentuk(mv([_palang(), F('jim', 2)], -1190, -470), tx=-90, dalam=(1068 - 1190, 540 - 470))


# ---------------------------------------------------------------- sin syin
def _gigi_sin(mula):
    s1 = runcing(F('sin', 1), 0, 16)
    s2 = runcing(F('sin', 2), 0, 16)
    return [mula, s1, s2]


def _sin_mula_a():
    return N([(1836, 352, 3), (1842, 372, 18), (1838, 398, 26), (1826, 420, 26), (1808, 432, 26)])


def _sin_mula_m():
    return runcing(chain(J(1912, 436), F('sin', 0).cut((1886, 436), None), r=8), 0, 14)


def _sin_keluar(x):
    return chain(N([(1672, 398, 3), (1676, 416, 17), (1670, 434, 26), (1646, 444, 30)]), J(x, 440), r=10)


def sin_a():
    return Bentuk(mv(_gigi_sin(_sin_mula_a()) + [_sin_keluar(1590)], -1846, -440), (1590 - 1846, 0), tx=-95)


def sin_m():
    return Bentuk(mv(_gigi_sin(_sin_mula_m()) + [_sin_keluar(1590)], -1912, -440 + 4), (1590 - 1912, 4), tx=-160)


def _sin_mangkuk():
    return F('sin', 3).cut((1676, 412), (1401, 494)).taper(0, 45, .12)


def sin_h():
    return Bentuk(mv(_gigi_sin(_sin_mula_m()) + [_sin_mangkuk()], -1912, -436), dasar=30, tx=-160)


def sin_t():
    return Bentuk(mv(_gigi_sin(_sin_mula_a()) + [_sin_mangkuk()], -1846, -470), tx=-95)


# ---------------------------------------------------------------- sad dad
def _sad_gelung():
    return chain(N([(880, 430, 7), (890, 415, 9)]), F('sad', 0).cut((900, 404), (1058, 372)), r=6)


def _sad(mula):
    if mula is None:            # awal: gelung dan dasar satu tarikan
        return [chain(_sad_gelung(), N([(1055, 396, 28), (1036, 422, 31)]), F('sad', 1).cut((1000, 434), (930, 440)), _sad_kaki(), r=9)]
    return [chain(_sad_gelung(), N([(1057, 392, 22), (1046, 416, 22)]), r=7), mula]


def _sad_kaki():
    return N([(900, 440, 30), (872, 436, 24), (862, 430, 14)])


def _sad_dasar_m():
    return chain(J(1100, 428), F('sad', 1).cut((1050, 429), (930, 440)), _sad_kaki(), r=10)


def _sad_dasar_a():
    return None


def _sad_keluar():
    return chain(N([(842, 384, 3), (848, 402, 17), (843, 422, 26), (820, 434, 30)]), J(765, 430), r=10)


def sad_a():
    return Bentuk(mv(_sad(_sad_dasar_a()) + [_sad_keluar()], -1076, -430), (765 - 1076, 0), tx=-110)


def sad_m():
    return Bentuk(mv(_sad(_sad_dasar_m()) + [_sad_keluar()], -1100, -428), (765 - 1100, 2), tx=-130)


def _sad_ekor():
    return F('sad', 2).cut((846, 398), (582, 478)).taper(10, 45, .12)


def sad_h():
    return Bentuk(mv(_sad(_sad_dasar_m()) + [_sad_ekor()], -1100, -428), dasar=30, tx=-130)


def sad_t():
    return Bentuk(mv(_sad(_sad_dasar_a()) + [_sad_ekor()], -1076, -460), tx=-110)


# ---------------------------------------------------------------- ta za
def _ta(mula, akhir):
    gelung = F('ta', 0).cut((526, 412), (691, 368))
    b = chain(F('alif', 0).cut(None, (406, 330)), N([(409, 372, 19), (406, 408, 18), (396, 436, 14)]), r=8)
    batang = naik(mv([b, F('alif', 1)], 120, 2 - 450), -430)
    if mula is None:            # awal: gelung dan dasar satu tarikan
        g = [chain(gelung, N([(688, 392, 28), (668, 420, 31)]), F('ta', 1).cut((630, 432), (545, 447)), akhir, r=9)]
    else:
        g = [chain(gelung, N([(690, 390, 22), (676, 416, 24)]), r=7), chain(mula, akhir, r=10)]
    return mv(g, 0, -450) + batang


def _ta_mula_a():
    return None


def _ta_mula_m():
    return chain(J(735, 446), F('ta', 1).cut((640, 430), (545, 447)), r=14)


def ta_a():
    return Bentuk(mv(_ta(_ta_mula_a(), chain(N([(510, 454, 31), (470, 455, 32)]), J(425, 450), r=8)), -700, 0), (425 - 700, 0), tx=-90)


def ta_m():
    return Bentuk(mv(_ta(_ta_mula_m(), chain(N([(510, 454, 31), (470, 455, 32)]), J(425, 450), r=8)), -735, 4), (425 - 735, 4), tx=-125)


def _ta_hujung():
    return N([(515, 453, 32), (490, 456, 32), (455, 455, 31), (418, 449, 27), (396, 440, 16), (384, 432, 4)])


def ta_h():
    return Bentuk(mv(_ta(_ta_mula_m(), _ta_hujung()), -735, 4), tx=-125)


def ta_t():
    return Bentuk(mv(_ta(_ta_mula_a(), _ta_hujung()), -700, 0), tx=-90)


# ---------------------------------------------------------------- ain ghain
def ain_a():
    g = [F('ain', 0), chain(F('ain', 1).cut(None, (425, 520)), J(345, 524), r=12)]
    return Bentuk(mv(g, -608, -524), (345 - 608, 0), tx=-130)


def _ain_m():
    a = chain(J(228, 428), F('ainmed', 0).cut((178, 434), (9, 345)), r=10)
    b = chain(F('ainmed', 1).cut((26, 332), (112, 320)), N([(138, 324, 32), (160, 331, 34), (172, 336, 36)], a1=82), r=10).w(.74)
    return [a, b]


def ain_m():
    k = chain(F('ainmed', 2).cut((160, 346), (92, 384)), N([(66, 404, 26), (30, 426, 30), (-8, 434, 32)]), r=8).taper(20, 0, .35)
    return Bentuk(mv(_ain_m() + [chain(k, J(-62, 430), r=12)], -228, -428), (-62 - 228, 2), tx=-140)


def ain_h():
    return Bentuk(mv(_ain_m() + [F('ainmed', 2).taper(20, 0, .35)], -228, -428), dasar=80, tx=-140)


def ain_t():
    m = F('ainmed', 2).cut((90, 385), None)
    leher = F('ain', 1).cut(None, (505, 496))
    g = [F('ain', 0), chain(leher, m.mv(455 - 90, 520 - 385), r=14)]
    return Bentuk(mv(g, -608, -640), tx=-130)


# ---------------------------------------------------------------- fa qaf waw
def _kepala_fa():
    return N([(x - 178, y - 121, w) for x, y, w in H.KW[:-1]] + [(562, 392, 24)], n=300)


def fa_a():
    g = [chain(_kepala_fa(), N([(550, 416, 28), (522, 436, 31)]), J(455, 440), r=9)]
    return Bentuk(mv(g, -566, -440), (455 - 566, 0), tx=-45)


def _mata():
    """kepala fa dan qaf tengah: bujur tegak di atas garis"""
    return N([(-64, -4, 14), (-88, -22, 20), (-97, -52, 21), (-88, -84, 23), (-68, -98, 25), (-48, -82, 27), (-39, -52, 27), (-46, -24, 24), (-66, -4, 18)], n=240)


def fa_m():
    return Bentuk([chain(J(0), N([(-40, 3, 31), (-90, 3, 31)]), J(-140), r=12), _mata()], (-140, 0), tx=-68)


def _perahu():
    return F('fafin', 2).cut((3600, 522), (3324, 484)).taper(0, 40, .12)


def fa_h():
    return Bentuk([chain(J(0), J(-66), _perahu().mv(-3706, -506), r=14), _mata()], tx=-68)


def fa_t():
    g = [chain(_kepala_fa(), N([(552, 414, 28), (528, 434, 31)]), _perahu().mv(480 - 3600, 446 - 522), r=10)]
    return Bentuk(mv(g, -566, -470), tx=-45)


def _qaf_mangkuk():
    return chain(N([(728, 496, 16), (741, 518, 17)]), F('nunfin', 0).cut((2358, 545), None).mv(738 - 2358, 556 - 545), r=10).taper(0, 45, .12)


def qaf_t():
    return Bentuk(mv([*H.kepw(), _qaf_mangkuk()], -742, -580), tx=-45)


def _leher_waw():
    """garis sambung dari kanan masuk ke bawah kepala waw atau qaf"""
    return chain(J(790, 506), N([(765, 508, 30), (735, 513, 28), (705, 513, 22)]), r=8).taper(0, 14, .5)


def qaf_h():
    return Bentuk(mv([_leher_waw(), *H.kepw(), _qaf_mangkuk()], -790, -506), dasar=40, tx=-93)


def wau_t(v=1):
    return Bentuk(mv(H.wau(v), -742, -570), tx=-45)


def wau_h(v=2):
    return Bentuk(mv([_leher_waw()] + H.wau(v), -790, -506), dasar=20, tx=-93)


# ---------------------------------------------------------------- kaf lam
def _lengan(k=1.):
    """lengan kaf: cangkuk, lengan, badan"""
    f = lambda P: [(300 + (x - 300) * (k if x > 300 else 1), y, w) for x, y, w in P]
    return [N(f([(662, 48, 12), (659, 72, 10), (640, 106, 7), (606, 154, 2)])),
            N(f([(668, 38, 31), (600, 51, 30), (500, 86, 30), (400, 126, 30), (337, 158, 28), (300, 186, 21), (285, 206, 13), (281, 224, 7)]), a0=70)]


def _badan():
    return N([(285, 200, 10), (285, 216, 21), (299, 244, 29), (330, 289, 32), (371, 335, 32), (420, 379, 31), (463, 419, 29), (491, 456, 21), (491, 482, 22), (468, 502, 29), (432, 510, 32)])


def _rendah(g, y0, k):
    return H.pendek(g, y0, k)


def kaf_a():
    g = _lengan() + [chain(_badan(), J(372, 508), r=10)]
    return Bentuk(_rendah(mv(g, -494, -508), -90, .92), (372 - 494, 0), tx=-60)


def kaf_m():
    g = _lengan(.78) + [chain(_badan(), J(372, 508), r=10), chain(J(540, 508), N([(505, 510, 30), (470, 508, 28)]), r=8)]
    return Bentuk(_rendah(mv(g, -540, -508), -90, .92), (372 - 540, 0), tx=-110)


def _kaf_kecil():
    return [N([(2820, 268, 4), (2802, 300, 14), (2792, 338, 11)]), N([(2792, 338, 10), (2826, 340, 17), (2834, 362, 15), (2804, 384, 13), (2752, 394, 5)])]


def _kaf_perahu():
    return F('kaffin', 1).taper(0, 40, .12)


def kaf_h():
    batang = naik([K(F('kaffin', 0).cut((3022, 520), None).taper(0, 60, .1), 3040, 518)], PUNCAK)[0]
    return Bentuk([chain(J(0), batang, r=10), K(_kaf_perahu(), 3040, 518)] + mv(_kaf_kecil(), -3040, -524), tx=-215)


def _lam_batang():
    """batang lam atau kaf dari atas ke bawah, tanpa sambungan kanan"""
    return [rev(F('la', 0).cut((1130, 400), (1100, 160))), N([(1101, 176, 5), (1110, 200, 14), (1120, 226, 9), (1126, 250, 2)], n=40)]


def kaf_t():
    b = _lam_batang()
    b = naik([chain(b[0], N([(1134, 430, 24), (1122, 462, 24)]), _kaf_perahu().cut((2920, 500), None).mv(1096 - 2920, 494 - 500), r=12), b[1]], PUNCAK + 470 + 100)
    g = mv(b, -1140, -470) + mv(_kaf_kecil(), 1060 - 2815 - 1140, 330 - 350 - 470)
    return Bentuk(naik(g[:2], PUNCAK) + g[2:], tx=-190)


def lam_a():
    b = _lam_batang()
    g = mv([chain(b[0], N([(1135, 428, 25), (1122, 452, 29)]), J(1050, 462), r=12), b[1]], -1140, -462)
    return Bentuk(naik(g, PUNCAK), (1050 - 1140, 0), tx=-25)


def lam_m():
    b = _lam_batang()
    g = mv([chain(b[0], N([(1135, 428, 25), (1122, 452, 29)]), J(1050, 462), r=12), b[1]], -1190, -462)
    return Bentuk(naik(g, PUNCAK) + [chain(J(0), N([(-40, 2, 30), (-72, -4, 27)]), r=8)], (1050 - 1190, 0), tx=-70)


def _lam_mangkuk():
    return F('lamfin', 1).cut((2480, 470), (2216, 520)).taper(0, 45, .12)


def lam_h():
    batang = naik([K(F('lamfin', 0).cut((2550, 560), None).taper(0, 60, .1), 2585, 555)], PUNCAK)[0]
    return Bentuk([chain(J(0), batang, r=12), K(F('lamfin', 1).cut((2486, 440), (2216, 520)).taper(0, 45, .12), 2585, 555)], dasar=20, tx=-95)


def lam_t():
    b = _lam_batang()
    m = _lam_mangkuk().mv(1128 - 2480, 452 - 470)
    g = mv([chain(b[0], N([(1134, 424, 23)]), m, r=12) if False else chain(b[0], m, r=12), b[1]], -1140, -520)
    return Bentuk(naik(g, PUNCAK), tx=-25)


# ---------------------------------------------------------------- mim
def mim_a():
    a = N([(2256, 228, 4), (2241, 213, 12), (2226, 190, 16), (2225, 165, 18), (2247, 147, 25), (2285, 153, 31), (2334, 181, 28)], a1=62)
    b = N([(2328, 194, 26), (2290, 213, 30), (2246, 233, 29), (2206, 246, 29)], a0=62)
    g = [a, chain(b, J(2140, 252), r=10)]
    return Bentuk(mv(g, -2336, -252), (2140 - 2336, 0), tx=-55)


def mim_m():
    """gelung condong yang duduk pada garis: puncak kecil di kiri atas, bucu titisan kurang dua titik di bawah"""
    a = chain(J(0), N([(-22, -4, 30), (-44, -18, 28), (-64, -29, 20), (-78, -40, 8)]), r=8)
    b = N([(-26, 2, 22), (-26, 27, 27), (-39, 53, 23), (-54, 58, 17), (-71, 43, 20), (-87, 17, 22), (-93, -6, 21), (-88, -26, 16), (-79, -42, 6)], n=260)
    c = chain(N([(-88, 4, 24), (-106, 2, 30)]), J(-146), r=8)
    return Bentuk([a, b, c], (-146, 0), tx=-62)


def _mim_ekor():
    q = F('mimfin', 2).cut((1405, 470), None)
    x = q.c[:, 0]
    return St(np.c_[np.where(x < 1370, 1370 + (x - 1370) * .72, x), 447 + (q.c[:, 1] - 447) * .92], q.h)


def _mim_mata():
    return N([(1486, 446, 14), (1496, 474, 24), (1493, 508, 29), (1470, 528, 27), (1444, 512, 20), (1428, 484, 18), (1424, 456, 14)], n=200)


def mim_h():
    g = [chain(J(1520, 443), N([(1480, 445, 30), (1442, 447, 28)]), _mim_ekor(), r=12), _mim_mata()]
    return Bentuk(mv(g, -1520, -443), dasar=30, tx=-60)


def mim_t():
    g = [chain(N([(1494, 452, 10), (1476, 444, 24), (1444, 447, 28)]), _mim_ekor(), r=12), _mim_mata()]
    return Bentuk(mv(g, -1508, -500), tx=-45)


# ---------------------------------------------------------------- ha (ه)
def _he(keluar):
    X = lambda p: (842 + (p[0] - 560) * .633, 510 + (p[1] - 1405) * .633)
    P = lambda q, **k: N([(*X(p), p[2]) for p in q], **k)
    b1 = P([(648, 1126, 18), (688, 1172, 30), (752, 1217, 33), (804, 1268, 32), (818, 1326, 26), (792, 1376, 28), (738, 1384, 34), (676, 1370, 33), (612, 1364, 27), (556, 1392, 24)], a0=70)
    b2 = P([(654, 1160, 18), (610, 1196, 22), (578, 1242, 26), (572, 1294, 28), (590, 1338, 28), (634, 1360, 24), (676, 1366, 16)])
    b3 = P([(646, 1176, 10), (676, 1222, 17), (688, 1276, 18), (684, 1328, 20), (664, 1360, 20)])
    d = chain(N([(*X((612, 1366)), 26), (*X((556, 1392)), 25)]), J(keluar, 506), r=10)
    return [b1, b2, b3, d]


def he_a():
    return Bentuk(mv(_he(780), -1008, -506), (780 - 1008, 0), tx=-90)


def he_m():
    g = _he(780) + [chain(J(1046, 506), N([(1010, 505, 30), (975, 500, 28)]), r=8)]
    return Bentuk(mv(g, -1046, -506), (780 - 1046, 0), tx=-128)


def he_h():
    a = chain(J(0), N([(-28, 3, 30), (-52, 6, 28), (-72, 8, 24)]), r=8)
    q = [(-84, -112, 3), (-70, -88, 20), (-47, -56, 28), (-38, -24, 25), (-52, 0, 21), (-80, 10, 25), (-106, -2, 28), (-116, -32, 22), (-108, -70, 13), (-94, -98, 7), (-85, -113, 3)]
    return Bentuk([a, N(q, n=240)], tx=-80)


def he_t():
    g = H.ha()
    return Bentuk(mv(g, -36, -46), tx=-36)


# ---------------------------------------------------------------- dal ra alif lam-alif hamza
def dal_t(v=0):
    g = H.dal(v)
    x = bbox(g)[2]
    return Bentuk(mv(g, -x, 0), tx=-150)


def dal_h():
    d = chain(J(838, 510), F('fadal', 0).cut((790, 513), None), r=10)
    d = St(np.c_[d.c[:, 0], np.where(d.c[:, 1] < 430, 430 + (d.c[:, 1] - 430) * .9, d.c[:, 1])], d.h)
    e = F('fadal', 1).cut(None, (521, 488)).taper(0, 40, .12)
    e = St((e.c - [712, 440]) * .95 + [712, 440], e.h)
    return Bentuk(mv([d, e], -838, -510), tx=-150)


def _ra_ekor():
    return F('fara', 0).cut((480, 449), (263, 468)).taper(0, 40, .12)


def ra_h():
    return Bentuk(mv([chain(J(560, 440), _ra_ekor(), r=12)], -560, -440), dasar=20, tx=-150)


def ra_t():
    """kepala tirus dan ekor lurus ke hujung yang tajam, tanpa cangkuk; ikut lengkung `raj` dalam lembaran 1866"""
    g = [N([(150, 440, 3), (161, 462, 20), (169, 492, 29), (166, 525, 31), (147, 560, 31), (108, 592, 30), (58, 620, 26), (0, 646, 18), (-56, 664, 9), (-92, 672, 2)])]
    return Bentuk(mv(g, -184, -580), tx=-30)


def alif_t(v=0):
    g = H.alif(v)
    return Bentuk(naik(mv(g, -bbox(g)[2], -366), PUNCAK), tx=-22)


def alif_h():
    b = F('faalif', 0).cut((3706, 456), None)
    k = 1 + .42 * np.clip((430 - b.c[:, 1]) / 120, 0, 1)            # batang setebal alif dan lam lain
    b = St(b.c, b.h * k[:, None]).taper(0, 70, .1)
    g = [chain(J(3752, 460), b, r=10)]
    return Bentuk(naik(mv(g, -3752, -460), PUNCAK), tx=-105)


def la_t():
    g = H.lamalifb()
    return Bentuk(naik(mv(g, -1190, -562), PUNCAK), tx=-120)


def la_h():
    t = chain(J(1330, 536), F('la', 0).cut((1288, 535), (1100, 160)), r=12)
    g = [t, *H.bilah(), chain(N([(1132, 415, 8), (1127, 446, 9)]), F('la', 2).cut((1121, 482), None), r=10)]
    return Bentuk(naik(mv(g, -1330, -536), PUNCAK), tx=-250)


def kehe_t():
    """kaf Jawi (ک) di hujung: lengan dan perahu, tanpa kaf kecil"""
    b = chain(_badan().cut(None, (468, 502)), N([(440, 512, 32), (380, 528, 34), (300, 540, 35), (220, 542, 35), (150, 536, 33), (102, 516, 28), (76, 486, 17), (68, 452, 8), (72, 420, 2)]), r=10)
    return Bentuk(_rendah(mv(_lengan(.9) + [b], -494, -512), -90, .92), tx=-190)


def kehe_h():
    b = kehe_t().g
    return Bentuk(mv(b, -46, 0) + [chain(J(0), N([(-35, 2, 30), (-70, 0, 28)]), r=8)], tx=-236)


def hamza_t():
    g = [q.sc(1.95).w(.82) for q in hamzah()]
    b = bbox(g)
    return Bentuk(mv(g, -b[2], -b[3] - 60), tx=-50)


RANGKA = {
    'alif': (alif_t, None, None, alif_h), 'ba': (ba_t, gigi_a, gigi_m, ba_h), 'nun': (nun_t, gigi_a, gigi_m, nun_h),
    'ya': (ya_t, gigi_a, gigi_m, ya_h), 'jim': (ha_t, ha_a, ha_m, ha_h), 'dal': (dal_t, None, None, dal_h),
    'ra': (ra_t, None, None, ra_h), 'sin': (sin_t, sin_a, sin_m, sin_h), 'sad': (sad_t, sad_a, sad_m, sad_h),
    'to': (ta_t, ta_a, ta_m, ta_h), 'ain': (ain_t, ain_a, ain_m, ain_h), 'fa': (fa_t, fa_a, fa_m, fa_h),
    'qaf': (qaf_t, fa_a, fa_m, qaf_h), 'kaf': (kaf_t, kaf_a, kaf_m, kaf_h), 'lam': (lam_t, lam_a, lam_m, lam_h),
    'mim': (mim_t, mim_a, mim_m, mim_h), 'ha': (he_t, he_a, he_m, he_h), 'wau': (wau_t, None, None, wau_h),
    'kehe': (kehe_t, kaf_a, kaf_m, kehe_h), 'la': (la_t, None, None, la_h), 'hamza': (hamza_t, None, None, None),
}


# ---------------------------------------------------------------- angka dan tanda baca
def _angka(g):
    x0, y0, x1, y1 = bbox(g)
    return Bentuk(mv(g, -x1, -y1 + 12), tx=(x0 - x1) / 2)


ANGKA = {
    '٠': lambda: _naik_sifar([N([(-13, -72, 4), (4, -56, 20), (28, -24, 30), (36, 8, 25), (20, 32, 20), (-8, 42, 24), (-32, 28, 28), (-40, -2, 21), (-30, -36, 11), (-16, -62, 7), (-13, -73, 5)]).sc(.7)]),
    '١': lambda: _angka([N([(0, -300, 3), (8, -278, 20), (14, -210, 28), (26, -130, 26), (40, -60, 17), (50, 0, 3)])]),
    '٢': lambda: _angka([N([(0, -300, 3), (8, -278, 20), (14, -210, 27), (26, -130, 25), (40, -60, 16), (50, 0, 3)]),
                         N([(6, -262, 18), (30, -238, 25), (66, -236, 27), (98, -258, 22), (112, -296, 6)])]),
    '٣': lambda: _angka([N([(0, -300, 3), (8, -278, 20), (14, -210, 27), (26, -130, 25), (40, -60, 16), (50, 0, 3)]),
                         N([(6, -262, 18), (24, -240, 24), (48, -242, 20), (62, -278, 4)]), N([(62, -278, 4), (72, -244, 20), (98, -236, 25), (124, -258, 20), (134, -298, 5)])]),
    '٤': lambda: _angka([N([(104, -300, 4), (92, -278, 22), (54, -262, 29), (24, -236, 25), (28, -206, 21), (66, -186, 26), (80, -172, 22)]),
                         N([(84, -180, 14), (48, -166, 27), (16, -128, 29), (8, -78, 28), (34, -38, 29), (82, -16, 27), (124, -22, 12), (138, -30, 3)])]),
    '٥': lambda: _angka([N([(64, -262, 5), (88, -220, 20), (118, -150, 30), (120, -80, 32), (86, -30, 26), (48, -22, 22), (12, -44, 26), (-2, -96, 28), (14, -160, 19), (42, -222, 10), (64, -264, 5)])]),
    '٦': lambda: _angka([N([(-4, -258, 8), (20, -276, 24), (58, -270, 29), (92, -266, 27), (108, -270, 16)]), N([(98, -270, 14), (102, -220, 27), (110, -140, 28), (122, -66, 20), (132, 0, 3)])]),
    '٧': lambda: _angka([N([(0, -300, 4), (8, -276, 22), (30, -200, 30), (56, -110, 26), (78, -30, 14), (84, 0, 3)]), N([(82, -4, 3), (92, -70, 14), (112, -170, 22), (134, -250, 17), (148, -300, 4)])]),
    '٨': lambda: _angka([N([(66, -300, 3), (58, -240, 14), (40, -150, 24), (18, -60, 26), (0, 0, 4)]), N([(62, -298, 4), (74, -270, 20), (98, -190, 30), (126, -90, 27), (148, -14, 13), (154, 6, 3)])]),
    '٩': lambda: _angka([N([(70, -196, 18), (38, -188, 22), (12, -206, 24), (8, -244, 24), (34, -278, 23), (66, -276, 27), (82, -244, 28), (86, -200, 27), (94, -120, 26), (108, -54, 18), (118, 0, 3)])]),
}


def _naik_sifar(g):
    b = _angka(g)
    return Bentuk(mv(b.g, 0, -105), tx=b.tx)


BACA = {
    '،': lambda: Bentuk([N([(4, -40, 4), (-10, -46, 20), (-28, -26, 26), (-26, 6, 28), (-4, 14, 24), (6, -4, 18), (-10, -14, 14)])], tx=-10),
    '؛': lambda: Bentuk([N([(4, -118, 4), (-10, -124, 18), (-28, -104, 24), (-26, -74, 26), (-4, -66, 22), (6, -84, 16), (-10, -92, 12)]), N([(-28, 6, 30), (12, -4, 34)], a0=70, a1=70)], tx=-10),
    '؟': lambda: Bentuk([N([(-6, -240, 4), (-26, -262, 18), (-62, -262, 26), (-86, -230, 28), (-74, -190, 27), (-46, -156, 24), (-40, -112, 16), (-46, -84, 4)]), N([(-60, 0, 30), (-24, -8, 34)], a0=70, a1=70)], tx=-45),
    '!': lambda: Bentuk([N([(-20, -300, 4), (-22, -276, 24), (-20, -200, 26), (-14, -120, 16), (-10, -84, 3)]), N([(-30, 0, 30), (4, -8, 34)], a0=70, a1=70)], tx=-15),
    '.': lambda: Bentuk([N([(-36, 2, 30), (0, -6, 34)], a0=70, a1=70)], tx=-18),
    ':': lambda: Bentuk([N([(-36, 2, 30), (0, -6, 34)], a0=70, a1=70), N([(-40, -108, 30), (-4, -116, 34)], a0=70, a1=70)], tx=-18),
    '-': lambda: Bentuk([N([(0, -96, 22), (-50, -86, 30), (-120, -78, 24)], a0=70, a1=70)], tx=-60),
    '(': lambda: Bentuk([N([(-24, -330, 4), (-6, -250, 18), (2, -150, 24), (-6, -50, 18), (-24, 30, 4)])], tx=-10),
    ')': lambda: Bentuk([N([(0, -330, 4), (-18, -250, 18), (-26, -150, 24), (-18, -50, 18), (0, 30, 4)])], tx=-10),
    '/': lambda: Bentuk([N([(0, -320, 6), (-50, -150, 22), (-100, 20, 6)])], tx=-50),
}
BACA['«'] = lambda: Bentuk([N([(-70, -170, 6), (-30, -120, 20), (0, -110, 8)]), N([(0, -110, 8), (-30, -98, 20), (-70, -50, 6)]), N([(-130, -170, 6), (-90, -120, 20), (-60, -110, 8)]), N([(-60, -110, 8), (-90, -98, 20), (-130, -50, 6)])], tx=-65)
BACA['»'] = lambda: Bentuk([q.aff([[-1, 0], [0, 1]]).mv(-130, 0) for q in BACA['«']().g], tx=-65)
