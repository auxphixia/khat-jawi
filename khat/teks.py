"""Teks Jawi atau Arab -> khat. Kenal huruf, pilih bentuk, sambung, susun kanan ke kiri, letak titik dan baris.

Istilah: suku = kumpulan huruf yang bersambung; kata = suku-suku tanpa ruang di antaranya.
"""
import math
import unicodedata

import numpy as np
from shapely import affinity as af
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
from shapely.strtree import STRtree

from . import bentuk as B
from .pena import mv, shape
from .susun import PEN
from .tanda import KELAS_BAGI, rupa

# huruf: (rangka, titik, sisi titik)
_a, _b = 'atas', 'bawah'
HURUF = {
    'ا': ('alif', None, None), 'أ': ('alif', 'hamzah', _a), 'إ': ('alif', 'hamzah', _b), 'آ': ('alif', 'maddah', _a), 'ٱ': ('alif', 'wasla', _a),
    'ب': ('ba', 'titik1', _b), 'ت': ('ba', 'titik2', _a), 'ث': ('ba', 'titik3', _a), 'پ': ('ba', 'titik3b', _b), 'ٮ': ('ba', None, None),
    'ج': ('jim', 'titik1', _b), 'چ': ('jim', 'titik3b', _b), 'ح': ('jim', None, None), 'خ': ('jim', 'titik1', _a),
    'د': ('dal', None, None), 'ذ': ('dal', 'titik1', _a), 'ر': ('ra', None, None), 'ز': ('ra', 'titik1', _a), 'ژ': ('ra', 'titik3', _a),
    'س': ('sin', None, None), 'ش': ('sin', 'titik3', _a), 'ص': ('sad', None, None), 'ض': ('sad', 'titik1', _a),
    'ط': ('to', None, None), 'ظ': ('to', 'titik1', _a), 'ع': ('ain', None, None), 'غ': ('ain', 'titik1', _a), 'ڠ': ('ain', 'titik3', _a),
    'ف': ('fa', 'titik1', _a), 'ڤ': ('fa', 'titik3', _a), 'ڨ': ('qaf', 'titik3', _a), 'ق': ('qaf', 'titik2', _a),
    'ك': ('kaf', None, None), 'ڭ': ('kaf', 'titik3', _a), 'ک': ('kehe', None, None), 'ݢ': ('kehe', 'titik1', _a), 'ڬ': ('kaf', 'titik1', _a), 'گ': ('kehe', 'titik1', _a),
    'ل': ('lam', None, None), 'م': ('mim', None, None), 'ن': ('nun', 'titik1', _a), 'ڽ': ('nun', 'titik3', _a),
    'ه': ('ha', None, None), 'ة': ('ha', 'titik2', _a), 'و': ('wau', None, None), 'ۏ': ('wau', 'titik1', _a), 'ؤ': ('wau', 'hamzah', _a),
    'ي': ('ya', 'titik2', _b), 'ۑ': ('ya', 'titik3b', _b), 'ى': ('ya', None, None), 'ی': ('ya', None, None), 'ئ': ('ya', 'hamzah', _a), 'ء': ('hamza', None, None),
}
SAMA = {'ہ': 'ه', 'ھ': 'ه', 'ە': 'ه', 'ۃ': 'ة', 'ے': 'ي', 'ڪ': 'ك', 'ۀ': 'ه', '٪': '%', '…': '.', '–': '-', '—': '-', '"': '', '“': '«', '”': '»',
        "'": '', '’': '', '‘': '', ',': '،', ';': '؛', '?': '؟', '۔': '.', '[': '(', ']': ')', '\u00a0': ' '}
ANGKA = {**{str(i): '٠١٢٣٤٥٦٧٨٩'[i] for i in range(10)}, **{'۰۱۲۳۴۵۶۷۸۹'[i]: '٠١٢٣٤٥٦٧٨٩'[i] for i in range(10)}}
BARIS = {'\u064b': ('fathatan', _a), '\u064c': ('dammatan', _a), '\u064d': ('kasratan', _b), '\u064e': ('fatha', _a), '\u064f': ('dammah', _a),
         '\u0650': ('kasra', _b), '\u0651': ('syaddah', _a), '\u0652': ('sukun', _a), '\u06e1': ('sukun', _a), '\u0653': ('maddah', _a),
         '\u0654': ('hamzah', _a), '\u0655': ('hamzah', _b), '\u0670': ('tegak', _a), '\u0656': ('tegakbawah', _b), '\u0657': ('dammah', _a),
         '\u06e5': ('waukecil', _a), '\u06e6': ('yakecil', _a), '\u06e7': ('yakecil', _a), '\u06e4': ('maddah', _a),
         '\u06e2': ('mimkecil', _a), '\u06ed': ('mimkecil', _b), '\u08f0': ('fathatan', _a), '\u08f1': ('dammatan', _a), '\u08f2': ('kasratan', _b)}
BUANG = '\u06d6\u06d7\u06d8\u06d9\u06da\u06db\u06dc\u06dd\u06de\u06df\u06e0\u06e9\u06ea\u06eb\u06ec'     # tanda waqaf dan tanda baca mushaf: bukan huruf
AWAL_TENGAH = {'ى': None, 'ی': ('titik2', _b), 'ڽ': ('titik3b', _b)}      # titik lain di awal dan tengah
MENEGAK = {'alif', 'lam', 'kaf', 'to', 'la', 'kehe'}
EKOR = {'ra': 175, 'wau': 175, 'mim': 210, 'nun': 60, 'sin': 60, 'sad': 60, 'qaf': 60, 'ya': 55, 'lam': 45, 'ba': 45, 'fa': 45, 'kaf': 45, 'kehe': 45, 'dal': 25}
KEPALA = {'kaf': 150, 'kehe': 150, 'jim': 20}

RAPAT, KATA, TEGAK = 13, 96, 62        # jarak antara suku dalam satu kata, antara kata, dan antara batang tegak (kira-kira satu titik)
TINGGI = -470


class Huruf:
    def __init__(s, c):
        s.c, s.tanda, s.tatwil, s.sebelum, s.selepas = c, [], 0, False, False
        s.rangka = 'la' if c[0] == 'ل' and len(c) == 2 else HURUF[c][0] if c in HURUF else c

    @property
    def bentuk(s):
        return (3 if not s.selepas else 2) if s.sebelum else (1 if s.selepas else 0)

    def titik(s):
        c = s.c[-1]
        if s.selepas and c in AWAL_TENGAH:
            return AWAL_TENGAH[c]
        return HURUF[c][1:] if c in HURUF and HURUF[c][1] else None


def baca(teks):
    """pulangkan (senarai kata, amaran). Kata = senarai suku; suku = senarai Huruf atau ('angka'/'baca', teks)"""
    amaran = []
    t = ''.join(unicodedata.normalize('NFKC', c) if 0xFB50 <= ord(c) <= 0xFDFF or 0xFE70 <= ord(c) <= 0xFEFC else c for c in teks)
    t = unicodedata.normalize('NFC', t)
    kata, suku, sambung, tidak = [[]], None, False, []
    if any(c in '0123456789' for c in t):
        amaran.append('angka 0-9 ditukar kepada angka Arab')

    for c in t:
        c = SAMA.get(c, c)
        if c == '':
            continue
        if c.isspace():
            suku, sambung = None, False
            if kata[-1]:
                kata.append([])
            continue
        if c in ANGKA or c in B.ANGKA:
            c = ANGKA.get(c, c)
            if isinstance(suku, tuple) and suku[0] == 'angka':
                suku = ('angka', suku[1] + c)
                kata[-1][-1] = suku
            else:
                suku = ('angka', c)
                kata[-1].append(suku)
            sambung = False
            continue
        if c in B.BACA:
            suku = ('baca', c)
            kata[-1].append(suku)
            sambung = False
            continue
        if c in BARIS:
            if isinstance(suku, list):
                suku[-1].tanda.append(c)
            else:
                amaran.append(f'baris {unicodedata.name(c).lower()} tanpa huruf, dibuang')
            continue
        if c in BUANG:
            amaran.append(f'tanda mushaf {unicodedata.name(c).lower()} dibuang')
            continue
        if c == '\u0640':
            if isinstance(suku, list) and sambung:
                suku[-1].tatwil += 1
            continue
        if c == '\u200c':
            sambung = False
            suku = None
            continue
        if c in '\u200d\u200e\u200f\u2066\u2067\u2068\u2069\ufeff':
            continue
        if c not in HURUF:
            tidak.append(c)
            continue
        h = Huruf(c)
        if isinstance(suku, list) and sambung:
            a = suku[-1]
            if a.c == 'ل' and HURUF[c][0] == 'alif' and not a.tatwil:
                h = Huruf('ل' + c)
                h.sebelum, h.tanda_lam = a.sebelum, a.tanda
                suku[-1] = h
            else:
                a.selepas = h.sebelum = c != 'ء'
                if c == 'ء':
                    suku = [h]
                    kata[-1].append(suku)
                else:
                    suku.append(h)
        else:
            suku = [h]
            kata[-1].append(suku)
        sambung = B.RANGKA[h.rangka][1] is not None and c != 'ة'
    if tidak:
        n = ', '.join(f'{c} (U+{ord(c):04X} {unicodedata.name(c, "?").lower()})' for c in dict.fromkeys(tidak))
        raise SystemExit(f'Tiada bentuk untuk: {n}. Tiada apa-apa dilukis. Buang atau ganti huruf itu, atau lukis ikut rujukan/huruf.md')
    kata = [k for k in kata if k]
    if not kata:
        raise SystemExit('Teks kosong')
    return kata, amaran


def _allah(suku):
    """lam-lam-ha di hujung suku: lafaz Allah (الله، لله، بالله)"""
    return isinstance(suku, list) and [h.c for h in suku][-3:] == ['ل', 'ل', 'ه'] and (len(suku) == 3 or [h.c for h in suku[:-3]] == ['ف'])


class Glif:
    """satu huruf yang sudah dilukis"""

    def __init__(s, h, g, tx, suku, n, dalam=None):
        s.h, s.g, s.tx, s.suku, s.n, s.dalam = h, g, tx, suku, n, dalam
        s.poli = shape(g, PEN) if g else None


def bina_suku(suku, no, regang):
    """lukis satu suku; garis dasar huruf terakhir di y = 0. regang[(no, i)] = tambahan sambungan selepas huruf i"""
    if isinstance(suku, tuple):
        jenis, t = suku
        G, x = [], 0
        for i, c in enumerate(reversed(t)):         # angka dibaca kiri ke kanan
            b = (B.ANGKA if jenis == 'angka' else B.BACA)[c]()
            g = mv(b.g, x, 0)
            G.append(Glif(None, g, x + (b.tx or 0), no, i))
            x = min(q.poli.bounds[0] for q in G) - 26
        return G
    # aras: huruf sebelum jim duduk lebih tinggi
    aras, turun = [0] * len(suku), 0
    lebih = {}
    for i in range(len(suku) - 1, -1, -1):
        aras[i] = turun
        if suku[i].rangka == 'jim' and suku[i].sebelum:
            a = suku[i - 1]
            t = a.titik()
            bawah = (t and t[1] == _b) or any(BARIS[c][1] == _b for c in a.tanda)
            lebih[i] = 62 if bawah else 0
            b = B.RANGKA['jim'][suku[i].bentuk](lebih[i])
            turun += b.keluar[1] if b.keluar else b.dasar
    G, x, y = [], 0., 0.
    ada = []
    sambungan = []
    for i, h in enumerate(suku):
        f = B.RANGKA[h.rangka][h.bentuk]
        B.PUNCAK = min(TINGGI + aras[i], -250)
        if i == len(suku) - 2 and _allah(suku):
            B.PUNCAK = min(TINGGI * .82 + aras[i], -250)
        b = f(lebih[i]) if i in lebih else f()
        B.PUNCAK = TINGGI
        beri = regang.get((no, i - 1), 0) + (suku[i - 1].tatwil * 70 if i else 0)
        tambah = 0
        while True:
            g = mv(b.g, x - beri - tambah, y)
            if i < 2:
                break
            p = shape(g, PEN)
            lama = unary_union(ada[:-1])
            if p.distance(lama) > 9 or tambah > 330 or h.rangka == 'jim' and tambah > 60:
                break
            tambah += 15
        if i and {'kaf', 'kehe'} & {h.rangka, suku[i - 1].rangka} and {h.rangka, suku[i - 1].rangka} & (MENEGAK - {'to'}):
            # lengan kaf dan batang tegak di sebelahnya jangan bertembung
            p, dekat = shape(g, PEN).intersection(box(-1e6, -1e4, 1e6, y - 90)), ada[-1].intersection(box(-1e6, -1e4, 1e6, y - 90))
            t0 = tambah
            while tambah < 330 and af.translate(p, t0 - tambah, 0).distance(dekat) < 14:
                tambah += 8
            g = mv(b.g, x - beri - tambah, y)
        if beri + tambah:
            L = beri + tambah
            g = g + [B.chain(B.J(x, y), B.N([(x - L * t, y + 9 * math.sin(math.pi * t) * min(1, L / 90), 31) for t in (.25, .5, .75)]), B.J(x - L, y), r=10)] if L > 24 else g + [B.J(x, y), B.J(x - L, y)] if L < 14 else g + [B.chain(B.J(x, y), B.J(x - L, y), r=6)]
            x -= L
        G.append(Glif(h, g, x + (b.tx if b.tx is not None else 0), no, i, b.dalam and (x + b.dalam[0], y + b.dalam[1])))
        ada.append(G[-1].poli)
        if b.keluar:
            x += b.keluar[0]
            y += b.keluar[1]
        else:
            y += b.dasar if h.sebelum else 0
    for q in G:
        q.g = mv(q.g, 0, -y)
        q.poli = af.translate(q.poli, 0, -y)
        q.dalam = q.dalam and (q.dalam[0], q.dalam[1] - y)
    return G


def _pindah(G, dx, dy=0):
    for q in G:
        q.g = mv(q.g, dx, dy)
        q.poli = af.translate(q.poli, dx, dy)
        q.tx += dx
        q.dalam = q.dalam and (q.dalam[0] + dx, q.dalam[1] + dy)


def susun_baris(kata, regang, geser, no0=0):
    """rapatkan suku kanan ke kiri"""
    semua, no = [], no0
    for w, k in enumerate(kata):
        for s, suku in enumerate(k):
            G = bina_suku(suku, no, regang)
            dx, dy = geser.get(no, (0, 0))
            baharu = unary_union([q.poli for q in G]).simplify(1.2)
            if semua:
                gap = KATA if s == 0 else RAPAT + 9 * (isinstance(suku, list) and suku[0].rangka == 'jim')
                lama = unary_union([q.poli for p in semua[-5:] for q in p]).simplify(1.2)
                akhir = semua[-1]
                a, b = akhir[-1].h, G[0].h
                L = min(q.poli.bounds[0] for q in akhir)
                boleh = (EKOR.get(a.rangka, 10) if a else 0) + (KEPALA.get(b.rangka, 0) if b and (b.selepas or b.rangka == 'jim') else 0)
                if s and a and b and a.rangka == 'ra' and not a.sebelum and b.rangka in MENEGAK:
                    gap += 20                       # kepala ra jangan melekat pada batang huruf seterusnya
                if s == 0:
                    boleh = boleh * .55 - 24
                if a and b and a.rangka in ('ra', 'wau', 'mim') and b.rangka in ('ra', 'wau', 'mim', 'jim', 'ain', 'hamza'):
                    boleh *= .45
                if b is None or a is None:
                    boleh = -85 if a is None and b is None and s == 0 else -26 if s == 0 else -10
                x = L + boleh - baharu.bounds[2]
                atas_l, atas_b = lama.intersection(box(-1e6, -1e4, 1e6, -230)), baharu.intersection(box(-1e6, -1e4, 1e6, -230))
                while af.translate(baharu, x, 0).distance(lama) < gap or s and af.translate(atas_b, x, 0).distance(atas_l) < TEGAK:
                    x -= 5
            else:
                x = -baharu.bounds[2]
            _pindah(G, x + dx, dy)
            semua.append(G)
            no += 1
    return semua


class Letak:
    """cari tempat untuk titik dan baris: dekat hurufnya sendiri, tidak menyentuh dakwat lain"""

    def __init__(s, glif):
        s.ink = [q.poli for q in glif]
        s.tuan = list(range(len(glif)))
        s.T = STRtree(s.ink)
        s.titik = []

    def tambah(s, g, tuan, titik=False):
        if titik:
            s.titik.append((g, tuan))
        s.ink.append(g)
        s.tuan.append(tuan)
        s.T = STRtree(s.ink)

    def cari(s, g, tuan, milik, x, y, dx, dy, gap, atas, longgar=0., jarak_titik=0):
        """milik = bentuk huruf (dan titiknya); pulangkan bentuk atau None"""
        calon = []
        for ax in dx:
            for ay in dy:
                calon.append((abs(ax) * 1.25 + (ay if ay >= 0 else -2.2 * ay), ax, -ay if atas else ay))
        calon.sort()
        for biaya, ax, ay in calon:
            q = af.translate(g, x + ax, y + ay)
            kena = s.T.query(q, predicate='dwithin', distance=gap)
            if len(kena):
                continue
            if jarak_titik and any(t != tuan and p.distance(q) < jarak_titik for p, t in s.titik):
                continue
            c = q.centroid
            sendiri = milik.distance(c)
            lain = [i for i in s.T.query(c, predicate='dwithin', distance=max(1., sendiri * .82 - longgar)) if s.tuan[i] != tuan]
            if lain:
                continue
            return q
        return None


def _puncak_di(p, x, atas, lebar=34):
    b = p.bounds
    q = p.intersection(box(x - lebar, b[1] - 5, x + lebar, b[3] + 5))
    if q.is_empty:
        q = p
    return q.bounds[1] if atas else q.bounds[3]


def letak_tanda(semua, geser, akhir=False, no0=0):
    glif = [q for G in semua for q in G]
    L = Letak(glif)
    hasil, gagal, no, syaddah = [], [], no0, {}
    badan = {i: q.poli for i, q in enumerate(glif)}

    def letak(i, jenis, sisi, k=1., opsyen=None):
        nonlocal no
        q, g = glif[i], rupa(jenis, k=k, **(opsyen or {}))
        n = no
        no += 1
        atas = sisi == _a
        b = g.bounds
        g = af.translate(g, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)
        t = (b[3] - b[1]) / 2
        x = q.tx
        titik = KELAS_BAGI[jenis] == 'titik'
        r = q.h.rangka
        kelas_gap = 9 if titik else 8
        if r in ('kaf', 'kehe') and atas and titik:
            tepi = _puncak_di(badan[i], x, True)
        else:
            tepi = _puncak_di(badan[i], x, atas)
        ruang = 16 if titik else 13
        y = tepi - ruang - t if atas else tepi + ruang + t
        dx, dy = np.arange(-72, 73, 8), np.arange(-60, 150, 8)
        if atas and r in MENEGAK and not (jenis in ('hamzah', 'maddah', 'wasla') and r in ('alif', 'la')):
            # huruf tegak: tanda duduk di sisi batang, bukan melepasi baris
            top = badan[i].bounds[1]
            cx = badan[i].intersection(box(-1e6, top - 1, 1e6, top + 150)).centroid.x
            x, y = cx, top + 70
            dx = np.r_[np.arange(-130, -20, 8), np.arange(24, 140, 8)] if r != 'to' else np.arange(-100, 160, 8)
            dy = np.arange(-40, 130, 8) if r != 'to' else np.arange(-190, 60, 8)
            if q.h.c[-1] in 'أآٱ' and r == 'alif' and not titik:
                pol = badan[i]
                x, y = pol.intersection(box(-1e6, pol.bounds[1] - 1, 1e6, pol.bounds[1] + 30)).centroid.x, pol.bounds[1] - 11 - t
                dx, dy = np.arange(-40, 41, 8), np.arange(-8, 60, 8)
            if r == 'kaf' and titik:            # ڬ: titik di kiri batang, di atas kaf kecil
                x, dx = cx - 74, np.arange(-60, 25, 8)
            if r == 'to':
                x, y = q.tx, _puncak_di(badan[i], q.tx + 20, True, 14) - ruang - t
                dx, dy = np.arange(-80, 100, 8), np.arange(-30, 150, 8)
        elif jenis in ('hamzah', 'maddah', 'wasla') and r in ('alif', 'la'):
            pol = badan[i]
            if atas:
                top = pol.bounds[1] if r == 'alif' else pol.intersection(box(-1e6, -1e6, pol.bounds[0] + 60, 1e6)).bounds[1]
                xx = pol.intersection(box(-1e6 if r == 'alif' else pol.bounds[0] - 5, top - 1, pol.bounds[2] if r == 'alif' else pol.bounds[0] + 70, top + 30)).centroid.x
                x, y = xx, top - 12 - t
            else:
                x, y = pol.intersection(box(-1e6, pol.bounds[3] - 25, 1e6, 1e6)).centroid.x, pol.bounds[3] + 12 + t
        x, y = x + geser.get(('t', n), (0, 0))[0], y + geser.get(('t', n), (0, 0))[1]
        if atas and i in syaddah and jenis not in ('hamzah', 'maddah'):         # baris duduk di atas syaddah
            c = syaddah[i].bounds
            x, y = (c[0] + c[2]) / 2, c[1] - 9 - t
            dx, dy = np.arange(-48, 49, 8), np.arange(-24, 60, 8)
        if q.dalam and titik and not atas:
            x, y = q.dalam
            dx, dy = np.arange(-40, 41, 8), np.arange(-40, 41, 8)
        for longgar, gap, jt in ((0, kelas_gap, 26), (12, 7, 20), (40, 5, 11))[:3 if akhir else 1 if titik else 3]:
            p = L.cari(g, i, badan[i], x, y, dx, dy, gap, atas, longgar, jt if titik else 0)
            if p is not None:
                break
        if p is None:
            gagal.append((q, jenis, n))
            return
        L.tambah(p, i, titik)
        badan[i] = badan[i].union(p)
        hasil.append((n, jenis, p, i))
        if jenis == 'syaddah':
            syaddah[i] = p

    for i, q in enumerate(glif):                    # semua titik dahulu
        if q.h:
            t = q.h.titik()
            if t:
                letak(i, t[0], t[1])
    for i, q in enumerate(glif):
        if not q.h:
            continue
        tnd = list(q.h.tanda)
        if len(q.h.c) == 2:                         # lam-alif: baris lam di kanan, baris alif di kiri
            tnd = list(getattr(q.h, 'tanda_lam', [])) + tnd
        tnd.sort(key=lambda c: (c not in '\u0654\u0655\u0653', c != '\u0651', c == '\u0670'))
        for c in tnd:
            jenis, sisi = BARIS[c]
            if c == '\u0650' and '\u0651' in tnd:
                sisi = _b
            letak(i, jenis, sisi, opsyen={'L': 104, 'w': 14} if jenis in ('fatha', 'kasra', 'fathatan', 'kasratan') else None)
    return hasil, gagal


def hias(semua, tanda, banyak):
    """pengisi kecil di ruang kosong terbesar sahaja"""
    ink = [q.poli for G in semua for q in G] + [t[2] for t in tanda]
    U = unary_union([q.poli for G in semua for q in G]).bounds
    T = STRtree(ink)
    calon = []
    for x in np.arange(U[0] + 40, U[2] - 40, 14):
        for y in np.r_[np.arange(-430, -190, 14), np.arange(40, 90, 14)]:
            d = ink[T.nearest(Point(x, y))].distance(Point(x, y))
            sekitar = T.query(Point(x, y), predicate='dwithin', distance=170)
            if 58 < d and len(sekitar) >= 3:
                calon.append((min(d, 85), x, y))
    # satu pengisi bagi setiap bahagian baris, supaya tidak bertompok di sebelah sahaja
    r, L = [], (U[2] - U[0]) / max(1, banyak)
    for n in range(banyak):
        zon = [c for c in calon if U[2] - L * (n + 1) <= c[1] <= U[2] - L * n and all(math.hypot(c[1] - a, c[2] - b) > 260 for _, a, b in r)]
        if zon:
            _, x, y = max(zon, key=lambda c: (c[0], -abs(c[1] - (U[2] - L * (n + .5)))))
            r.append((('tirnak', 'v')[n % 2], x, y))
    out = []
    for j, x, y in r:
        g = rupa(j, k=1.15)
        b = g.bounds
        q = af.translate(g, x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2)
        if min(q.distance(i) for i in ink) > 12:
            out.append((None, j, q, None))
            ink.append(q)
    return out


def nama_suku(s):
    return s[1] if isinstance(s, tuple) else ''.join(h.c for h in s)


class Khat:
    """satu tajuk automatik; antara mukanya sama dengan tajuk.Tajuk"""

    def __init__(s, d):
        s.data, s.nama = d, d.get('nama', 'khat')
        kata, s.amaran = baca(d['teks'])
        regang = {(x['suku'], x['huruf']): x['regang'] for x in d.get('laras', []) if 'regang' in x}
        geser = {x['suku']: (x.get('dx', 0), x.get('dy', 0)) for x in d.get('laras', []) if 'suku' in x and 'regang' not in x}
        geser.update({('t', x['tanda']): (x.get('dx', 0), x.get('dy', 0)) for x in d.get('laras', []) if 'tanda' in x})
        s.kata = kata
        s.suku = [(nama_suku(x)) for k in kata for x in k]
        for x in kata:
            for y in x:
                if _allah(y) and not any(h.tanda for h in y):
                    y[-2].tanda = ['\u0651', '\u0670']
                    s.amaran.append('lafaz Allah: syaddah dan alif tegak ditambah ikut kebiasaan')
        s.glif, s.letak = [], []
        nb, y0, bil_tanda = max(1, int(d.get('baris', 1))), 0, 0
        hias_baki = d.get('hias') or 0
        for bahagian in _bahagi(kata, nb):
            asal, no0 = dict(regang), sum(len(G) > 0 for G in s.glif)
            for pusing in range(7):
                semua = susun_baris(bahagian, regang, geser, no0)
                hasil, gagal = letak_tanda(semua, geser, pusing == 6, bil_tanda)
                if not gagal or pusing == 6:
                    break
                for q, jenis, _ in gagal:           # beri ruang: panjangkan sambungan atau jauhkan suku
                    if q.h.selepas:
                        regang[(q.suku, q.n)] = regang.get((q.suku, q.n), 0) + 28
                    elif q.h.sebelum and q.n:
                        regang[(q.suku, q.n - 1)] = regang.get((q.suku, q.n - 1), 0) + 28
                    for k in (q.suku, q.suku + 1):
                        a = geser.get(k, (0, 0))
                        geser[k] = (a[0] - 14, a[1])
            for q, jenis, n in gagal:
                s.amaran.append(f'TIADA RUANG: tanda {n} {jenis} pada {q.h.c} dalam suku {q.suku} ({s.suku[q.suku]})')
            bil_tanda += len(hasil) + len(gagal)
            hs = hias(semua, hasil, math.ceil(int(hias_baki) * len(semua) / max(1, len(s.suku) - sum(map(len, [s.glif]))))) if hias_baki else []
            hias_baki -= len(hs)
            x = [q.poli.bounds for G in semua for q in G]
            if nb > 1:
                tengah = -(min(b[0] for b in x) + max(b[2] for b in x)) / 2
            else:
                tengah = 0
            for G in semua:
                _pindah(G, tengah, y0)
            geser_t = lambda r: [(a, b, af.translate(g, tengah, y0), e) for a, b, g, e in r]
            i0 = sum(len(G) for G in s.glif)
            s.letak += [(a, b, g, None if e is None else e + i0) for a, b, g, e in geser_t(hasil + hs)]
            s.glif += semua
            y0 += d.get('jarak_baris', 830)

    @property
    def rata(s):
        return [q for G in s.glif for q in G]

    @property
    def nombor(s):
        """nombor suku bagi setiap huruf dalam s.rata"""
        return [i for i, G in enumerate(s.glif) for _ in G]

    @property
    def huruf(s):
        """setiap suku sebagai satu bentuk"""
        return [(n, shape([t for q in G for t in q.g], PEN)) for n, G in zip(s.suku, s.glif)]

    @property
    def tanda(s):
        return [(n, j, g) for n, j, g, _ in s.letak]

    @property
    def bentuk(s):
        if not hasattr(s, '_b'):
            s._b = [g for _, g in s.huruf] + [g for _, _, g, _ in s.letak]
        return s._b

    def tuan(s, i):
        """suku yang memiliki tanda ke-i"""
        q = next((e for n, _, _, e in s.letak if n == i), None)
        return None if q is None else s.nombor[q]

    def tarikan(s):
        return [t for q in s.rata for t in q.g]


def _bahagi(kata, n):
    """pecah kata kepada n baris yang lebih kurang sama panjang"""
    if n == 1:
        return [kata]
    berat = [sum(len(x[1]) if isinstance(x, tuple) else len(x) for x in k) + 1 for k in kata]
    had, r, jum = sum(berat) / n, [[]], 0
    for k, b in zip(kata, berat):
        if jum + b / 2 > had * len(r) and len(r) < n and r[-1]:
            r.append([])
        r[-1].append(k)
        jum += b
    return r
