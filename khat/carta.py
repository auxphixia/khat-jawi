"""Carta semua huruf dalam semua bentuk, angka, tanda baca dan baris: apa yang ada, untuk mata menilai."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from shapely import affinity as af

from . import bentuk as B
from .eksport import Kanvas
from .pena import shape
from .susun import PEN
from .tanda import KELAS, rupa
from .teks import HURUF, Huruf, bina_suku, letak_tanda

NAMA = dict(zip('اأإآٱبتثپجچحخدذرزژسشصضطظعغڠفڤڨقكڭکݢڬلمنڽهةوؤۏيۑىئء',
                'alif alif-hamzah-atas alif-hamzah-bawah alif-madd alif-wasla ba ta tha pe jim ca ha kha dal dzal ra zai zhe sin syin sad dad to zo ain ghain nga fa pa qaf-3 qaf kaf kaf-3 kaf-Jawi ga ga-kaf '
                'lam mim nun nya ha-besar ta-marbutah wau wau-hamzah va ya ya-3 alif-maqsurah ya-hamzah hamzah'.split()))
NAMA.update({'لا': 'lam-alif'})
SKALA = .36


def _huruf(a):
    c, seb, sel = a
    h = Huruf(c)
    h.sebelum, h.selepas = seb, sel
    G = bina_suku([h], 0, {})
    return [q.poli for q in G] + [g for _, _, g, _ in letak_tanda([G], {}, True)[0]]


def _petak(G, dasar=(-330, 150)):
    x0, x1 = min(g.bounds[0] for g in G) - 22, max(g.bounds[2] for g in G) + 22
    y0, y1 = min([g.bounds[1] for g in G] + [dasar[0]]) - 10, max([g.bounds[3] for g in G] + [dasar[1]]) + 10
    k = Kanvas(G, 0, 0, 10)
    k.x0, k.y0, k.vw, k.vh, k.z = x0, y0, x1 - x0, y1 - y0, SKALA
    k.W, k.H = int(k.vw * SKALA), int(k.vh * SKALA)
    return 255 - k.topeng() * 238, -y0 * SKALA


def _blok(nama, keping, f):
    """satu huruf: bentuk tunggal, awal, tengah, akhir dari kanan ke kiri, atas satu garis dasar"""
    P = [_petak(G) for G in keping]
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


def carta(fail, lebar=2400):
    f = ImageFont.load_default(22)
    kerja, had = [], []
    for c in [*NAMA]:
        r = 'la' if len(c) == 2 else HURUF[c][0]
        B4 = B.RANGKA[r]
        k = [(c, i in (2, 3), i in (1, 2)) for i in range(4) if B4[i] and not (c == 'ة' and i in (1, 2))]
        kerja += k
        had.append((NAMA[c], len(k)))
    with ProcessPoolExecutor() as p:
        lukis = list(p.map(_huruf, kerja))
    blok, i = [], 0
    for n, k in had:
        blok.append(_blok(n, lukis[i:i + k], f))
        i += k
    for nama, D in (('angka 0 hingga 9', B.ANGKA), ('tanda baca', B.BACA)):
        blok.append(_blok(nama, [[shape(D[c]().g, PEN)] for c in reversed(D) if c != ' '], f))
    tnd = [j for j in KELAS['titik'] + KELAS['baris'] if j not in ('titik2v', 'tegakbawah')]
    blok.append(_blok('titik, hamzah kecil dan baris', [[af.scale(af.translate(rupa(j), 0, -60), 1.7, 1.7, origin=(0, 0))] for j in tnd], f))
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
