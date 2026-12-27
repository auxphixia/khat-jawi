"""Carta semua huruf dalam semua bentuk, angka, tanda baca dan baris: apa yang ada, untuk mata menilai."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from shapely import affinity as af

from .eksport import Kanvas
from .gaya import DAFTAR, ambil
from .tanda import KELAS
from .teks import HURUF, Huruf, Khat, bina_suku, letak_tanda

NAMA = dict(zip('اأإآٱبتثپجچحخدذرزژسشصضطظعغڠفڤڨقكڭکݢڬلمنڽهةوؤۏيۑىئء',
                'alif alif-hamzah-atas alif-hamzah-bawah alif-madd alif-wasla ba ta tha pe jim ca ha kha dal dzal ra zai zhe sin syin sad dad to zo ain ghain nga fa pa qaf-3 qaf kaf kaf-3 kaf-Jawi ga ga-kaf '
                'lam mim nun nya ha-besar ta-marbutah wau wau-hamzah va ya ya-3 alif-maqsurah ya-hamzah hamzah'.split()))
NAMA.update({'لا': 'lam-alif'})
SKALA = .36


def _huruf(a):
    c, seb, sel, n = a
    gy = ambil(n)
    h = Huruf(c)
    h.sebelum, h.selepas = seb, sel
    G = bina_suku([h], 0, {}, gy)
    return [q.poli for q in G] + [g for _, _, g, _ in letak_tanda([G], {}, True, gy=gy)[0]]


def _petak(G, dasar=(-330, 150), SKALA=SKALA):
    x0, x1 = min(g.bounds[0] for g in G) - 22, max(g.bounds[2] for g in G) + 22
    y0, y1 = min([g.bounds[1] for g in G] + [dasar[0]]) - 10, max([g.bounds[3] for g in G] + [dasar[1]]) + 10
    k = Kanvas(G, 0, 0, 10)
    k.x0, k.y0, k.vw, k.vh, k.z = x0, y0, x1 - x0, y1 - y0, SKALA
    k.W, k.H = int(k.vw * SKALA), int(k.vh * SKALA)
    return 255 - k.topeng() * 238, -y0 * SKALA


def _blok(nama, keping, f, skala=SKALA):
    """satu huruf: bentuk tunggal, awal, tengah, akhir dari kanan ke kiri, atas satu garis dasar"""
    P = [_petak(G, (-330 * SKALA / skala, 150 * SKALA / skala), skala) for G in keping]
    atas, bawah = max(d for _, d in P), max(a.shape[0] - d for a, d in P)
    lebar = sum(a.shape[1] + 12 for a, _ in P)
    im = Image.new('L', (max(lebar, int(f.getlength(nama)) + 16), int(atas + bawah) + 34), 255)
    d = ImageDraw.Draw(im)
    y = 30 + int(atas)
    d.line([(0, y), (im.width, y)], fill=205)
    x = im.width
    for a, t in P:
        x -= a.shape[1] + 6
        im.paste(Image.fromarray(np.minimum(a, np.asarray(im)[y - int(t):y - int(t) + a.shape[0], x:x + a.shape[1]]).astype(np.uint8)), (x, y - int(t)))
        x -= 6
    d.text((im.width - f.getlength(nama) - 8, 4), nama, fill=90, font=f)
    return im


def carta(fail, lebar=2400, gaya='thuluth'):
    gy = ambil(gaya)
    sk = SKALA * gy.BESAR
    f = ImageFont.load_default(22)
    kerja, had = [], []
    for c in [*NAMA]:
        r = 'la' if len(c) == 2 else HURUF[c][0]
        B4 = gy.RANGKA[r]
        k = [(c, i in (2, 3), i in (1, 2), gaya) for i in range(4) if B4[i] and not (c == 'ة' and i in (1, 2))]
        kerja += k
        had.append((NAMA[c], len(k)))
    with ProcessPoolExecutor() as p:
        lukis = list(p.map(_huruf, kerja))
    blok, i = [], 0
    for n, k in had:
        blok.append(_blok(n, lukis[i:i + k], f, sk))
        i += k
    for nama, D in (('angka 0 hingga 9', gy.ANGKA), ('tanda baca', gy.BACA)):
        blok.append(_blok(nama, [[gy.siap(D[c]().g)] for c in reversed(D) if c != ' '], f, sk))
    tnd = [j for j in KELAS['titik'] + KELAS['baris'] if j not in ('titik2v', 'tegakbawah')]
    blok.append(_blok('titik, hamzah kecil dan baris', [[af.scale(af.translate(gy.rupa(j), 0, -60), 1.7, 1.7, origin=(0, 0))] for j in tnd], f, sk))
    letak, x, y, tinggi = [], 10, 10, 0
    for b in blok:
        if x + b.width > lebar - 10:
            x, y, tinggi = 10, y + tinggi + 12, 0
        letak.append((b, x, y))
        x, tinggi = x + b.width + 12, max(tinggi, b.height)
    o = Image.new('L', (lebar, y + tinggi + 10), 222)
    for b, x, y in letak:
        o.paste(b, (x, y))
    Path(fail).parent.mkdir(parents=True, exist_ok=True)
    o.save(fail)
    return fail


def _teks(a):
    n, t = a
    k = Khat({'teks': t, 'gaya': n})
    if n != 'thuluth' and any('TIADA RUANG' in x for x in k.amaran):
        print(n, t, k.amaran)
    return k.bentuk


def banding(teks, fail, gaya=None, lebar=2000):
    """teks yang sama dalam setiap jenis khat, satu jenis satu baris, kanan ke kiri"""
    gaya = gaya or list(DAFTAR)
    f, jarak = ImageFont.load_default(30), 60
    with ProcessPoolExecutor() as p:
        semua = list(p.map(_teks, [(n, t) for n in gaya for t in teks]))
    baris = []
    for i, n in enumerate(gaya):
        B = semua[i * len(teks):(i + 1) * len(teks)]
        kotak = [(min(g.bounds[0] for g in G), max(g.bounds[2] for g in G)) for G in B]
        jum = sum(b - a for a, b in kotak)
        z = min(ambil(n).BESAR * .3, (lebar - 80 - jarak * (len(teks) - 1)) / jum)
        k = Kanvas([g for G in B for g in G], 0, 24 / z, 10)
        k.W, k.z, k.H = lebar, z, int(k.vh * z)
        im, x = np.zeros((k.H, lebar), np.float32), lebar - 40.
        for G, (a, b) in zip(B, kotak):
            k.x0 = b - x / z
            im = np.maximum(im, k.topeng(G))
            x -= (b - a) * z + jarak
        baris.append((n, Image.fromarray((255 - im * 240).astype(np.uint8))))
    o = Image.new('L', (lebar, sum(b.height + 56 for _, b in baris)), 255)
    d, y = ImageDraw.Draw(o), 0
    for n, b in baris:
        d.line([(0, y), (lebar, y)], fill=200, width=2)
        d.text((24, y + 8), n.replace('-', ' ').capitalize().replace('jali', 'Jali'), fill=110, font=f)
        o.paste(b, (0, y + 50))
        y += b.height + 56
    Path(fail).parent.mkdir(parents=True, exist_ok=True)
    o.save(fail)
    return fail


KELIRU = [('الرحمن', 'الدحمن'), ('بر', 'بد'), ('سلامت', 'سللمت'), ('لا', 'لد'), ('لاهد', 'لامد'), ('نهر', 'نمر'), ('سهم', 'سمم'), ('سفر', 'سمر'), ('بعد', 'بفد'), ('بعد', 'بمد'), ('معا', 'متا'),
          ('قول', 'وول'), ('سبت', 'نبتت'), ('نون', 'نوز'), ('من', 'مر'), ('له', 'لر'), ('عمه', 'عمر'), ('كل', 'دل'), ('مع', 'مح'), ('صبر', 'طبر'), ('نور', 'نول'), ('هدى', 'هاى'), ('الحمد', 'الحمر')]


def keliru(fail, gaya, lebar=2000):
    """pasangan yang mudah disalah baca, sebelah menyebelah; pasangan yang nampak sama perlu dilukis semula"""
    z = ambil(gaya).BESAR * .3
    with ProcessPoolExecutor() as p:
        G = list(p.map(_teks, [(gaya, t) for q in KELIRU for t in q]))
    P = []
    for g in G:
        k = Kanvas(g, 24, 24, 10)
        k.z, k.W, k.H = z, int(k.vw * z), int(k.vh * z)
        P.append(Image.fromarray((255 - k.topeng() * 240).astype(np.uint8)))
    petak = []
    for a, b in zip(P[::2], P[1::2]):       # yang pertama di kanan
        o = Image.new('L', (a.width + b.width + 24, max(a.height, b.height)), 255)
        o.paste(b, (0, o.height - b.height))
        o.paste(a, (b.width + 24, o.height - a.height))
        petak.append(o)
    baris, x = [[]], 12
    for o in petak:
        if x + o.width > lebar and baris[-1]:
            baris.append([])
            x = 12
        baris[-1].append((o, x))
        x += o.width + 24
    o, y = Image.new('L', (lebar, sum(max(q.height for q, _ in b) + 16 for b in baris) + 16), 215), 16
    for b in baris:
        for q, x in b:
            o.paste(q, (x, y))
        y += max(q.height for q, _ in b) + 16
    Path(fail).parent.mkdir(parents=True, exist_ok=True)
    o.save(fail)
    return fail
