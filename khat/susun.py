"""Daftar kumpulan huruf dan susunan satu baris, kanan ke kiri, ikut jarak sebenar antara bentuk."""
import numpy as np
from shapely import affinity as af
from shapely.ops import unary_union

from . import huruf as H
from .pena import St, bbox, mv, shape

PEN = 1.51      # penebalan pena; 1.3 nampak kurus berbanding contoh khattat
TITIK = 38.5 * PEN  # satu titik = lebar mata pena, lebih kurang 58 unit
TAMBAH = 104    # alif dan lam dipanjangkan sebanyak ini: alif jadi lebih kurang 8.6 titik
Y0 = 150        # pemanjangan bermula di atas paras ini

# nama: (fungsi(v), garis dasar dalam rangka asal, goresan yang dipanjangkan; () = tiada, None = semua)
_yar = {0: 500, 1: 475}
DAFTAR = {
    'majlis': (lambda v: H.majlis(), 455, (5,)),
    'majlisp': (H.majlisp, 455, ()),
    'tila': (lambda v: H.tila(), 548, None),
    'wau': (H.wau, 570, ()),
    'ha': (lambda v: H.ha(), 46, ()),
    'alif': (H.alif, 366, None),
    'alqur': (lambda v: H.alqur(), 578, None),
    'hamza': (lambda v: H.hamza(), 490, ()),
    'nun': (lambda v: H.nun(), 560, ()),
    'far': (lambda v: H.far(), 500, ()),
    'ngkat': (lambda v: H.pendek(H.ngkat(), 420, .8), 530, ()),
    'ngkatp': (lambda v: H.ngkatp(v or 1.), 530, ()),
    'dal': (H.dal, 0, ()),
    'yar': (H.yar, _yar, ()),
    'la': (lambda v: H.lamalifb(), 562, None),
    'hadal': (lambda v: H.hadal(), 528, ()),
    'tuw': (H.tuw, 548, ()),
}
# apa yang tertulis (tanpa titik), untuk manusia dan untuk `senarai`
MAKNA = {
    'majlis': 'مجليس (mim, jim, lam, ya, sin)', 'majlisp': 'majlis, sin ditarik panjang; v = tambahan panjang, cth. 60 hingga 370',
    'tila': 'تلا (ta, lam, alif)', 'wau': 'و tunggal; v = 0 mangkuk tertutup, 1 ekor biasa, 2 ekor pendek terbuka',
    'ha': 'ه / ة tunggal', 'alif': 'ا tunggal; v = 0, 1 atau 2 (2 condong sikit)', 'alqur': 'لقر (lam, qaf, ra)',
    'hamza': 'ء kecil', 'nun': 'ن tunggal', 'far': 'فر atau ڤر (kepala fa, ra)', 'ngkat': 'يڠکت (ya, nga, kaf, ta)',
    'ngkatp': 'ngkat, lengan kaf dipanjangkan; v = gandaan, cth. 1.36', 'dal': 'د tunggal; v = 0, 1 atau 2 (tiga tulisan tangan)',
    'yar': 'ير (gigi, ra); v = 0 atau 1', 'la': 'لا tunggal', 'hadal': 'هد (ha awal, dal)',
    'tuw': 'تو (gigi, waw); v = 0, 1 atau 2 seperti wau',
}


def tinggi(goresan, idx=None):
    """panjangkan huruf tegak di atas Y0; kepala yang dipotong kekal bentuknya"""
    S = [q for i, q in enumerate(goresan) if idx is None or i in idx]
    T = min((q.c[:, 1] - abs(q.h[:, 1])).min() for q in S)

    def f(q):
        y = q.c[:, 1]
        return St(np.c_[q.c[:, 0], y - TAMBAH * np.clip((-Y0 - y) / (-Y0 - (T + 112)), 0, 1)], q.h)
    return [f(q) if idx is None or i in idx else q for i, q in enumerate(goresan)]


def kumpulan(nama, v=0):
    """goresan satu kumpulan: garis dasar di y = 0, tepi kanan di x = 0"""
    if nama not in DAFTAR:
        raise SystemExit(f"Kumpulan huruf '{nama}' belum dilukis. Yang ada: {', '.join(DAFTAR)}.\n"
                         "Cara melukis huruf baharu: rujukan/huruf.md")
    f, dasar, tegak = DAFTAR[nama]
    dasar = dasar[v] if isinstance(dasar, dict) else dasar
    l = f(v)
    l = mv(l, -bbox(l)[2], -dasar)
    return l if tegak == () else tinggi(l, tegak)


def goresan(item):
    """goresan satu item tajuk, dengan skala tetapi sebelum diletak"""
    return [q.sc(item.get('k', 1.)) for q in kumpulan(item['huruf'], item.get('v', 0))]


def baris(items, gap=8):
    """susun kanan ke kiri: setiap kumpulan rapat sampai jarak gap, kemudian digeser dx dan y"""
    G = []
    x = 0
    for it in items:
        g = shape(mv(goresan(it), 0, it.get('y', 0)), PEN)
        dx = it.get('dx', 0)
        if G:
            U = unary_union(G[-4:])
            lalu = (G[-1].bounds[0] + G[-1].bounds[2]) / 2
            tengah = (g.bounds[0] + g.bounds[2]) / 2
            for X in np.arange(x + 400, x - 1800, -6):
                if X + tengah < lalu and af.translate(g, X, 0).distance(U) >= gap:
                    break
            x = X + dx
        else:
            x = dx
        G.append(af.translate(g, x, 0))
    kanan = max(g.bounds[2] for g in G)
    return [(it['huruf'], af.translate(g, -kanan, 0)) for it, g in zip(items, G)]
