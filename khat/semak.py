"""Semakan sebelum hantar: apa yang mesin boleh ukur, dan gambar untuk mata menilai."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from shapely.ops import unary_union

from .eksport import Kanvas
from .gaya import ambil
from .susun import TITIK
from .tanda import KELAS_BAGI

WARNA = {'titik': (30, 110, 180), 'baris': (200, 40, 40), 'ihmal': (120, 120, 120), 'pengisi': (165, 165, 165)}


def ukur(t):
    """pulangkan (baris laporan, senarai masalah)"""
    R, X = [], list(t.amaran)
    H = [g for _, g in t.huruf]
    d = sorted((round(a.distance(b), 1), j, i) for i, a in enumerate(H) for j, b in enumerate(H[:i]) if a.bounds[0] - 60 < b.bounds[2] and b.bounds[0] - 60 < a.bounds[2] and a.bounds[1] - 60 < b.bounds[3] and b.bounds[1] - 60 < a.bounds[3])
    if d:
        s, a, b = d[0]
        R.append(f'Jarak huruf paling rapat: {s} unit ({s / TITIK:.2f} titik), kumpulan {a} dan {b}')
        X += [f'huruf bersentuh atau hampir bersentuh: kumpulan {a} dan {b} ({s} unit)' for s, a, b in d if s < 4]
    for i, (n, g) in enumerate(t.huruf):
        if n == 'alif':
            gy = getattr(t, 'gaya', None) or ambil()
            h = (g.bounds[3] - g.bounds[1]) / gy.TITIK
            R.append(f'Alif (kumpulan {i}): {h:.1f} titik')
            if not gy.ALIF[0] <= h <= gy.ALIF[1]:
                X.append(f'alif kumpulan {i} tingginya {h:.1f} titik; untuk {gy.nama} sepatutnya {gy.ALIF[0]:.0f} hingga {gy.ALIF[1]:.0f}')
    U = unary_union(t.bentuk)
    b = U.bounds
    R.append(f'Liputan dakwat: {100 * U.area / ((b[2] - b[0]) * (b[3] - b[1])):.1f}% (contoh khat sebaris penuh harakat dan pengisi yang diukur: 23 hingga 24%; teks tanpa harakat memang lebih rendah)')
    kira = {k: sum(KELAS_BAGI[j] == k for _, j, _ in t.tanda) for k in WARNA}
    R.append('Tanda: ' + ', '.join(f'{v} {k}' for k, v in kira.items()))
    if kira['pengisi'] > max(2, len(H)) and not (hasattr(t, 'gaya') and t.gaya.PENUH):
        X.append(f"pengisi terlalu banyak: {kira['pengisi']} untuk {len(H)} kumpulan huruf")
    for i, j, g in t.tanda:
        if i is not None and KELAS_BAGI[j] == 'titik':
            tuan = t.tuan(i)
            dekat = sorted((g.distance(q), m) for m, q in enumerate(H))
            if dekat[0][1] != tuan:
                m = dekat[0][1]
                X.append(f'lihat dengan mata: tanda[{i}] {j} milik kumpulan {tuan} ({t.huruf[tuan][0]}) lebih dekat dengan kumpulan {m} ({t.huruf[m][0]})')
    return R, X


def _lukis(t, lebar, warna):
    k = Kanvas(t.bentuk, 40, 60, lebar)
    im = np.full((k.H, k.W, 3), 255, np.float32)
    lapis = [([g for _, g in t.huruf] + ([] if warna else [g for _, j, g in t.tanda if KELAS_BAGI[j] == 'titik']), (17, 17, 17))]
    if warna:
        lapis += [([g for _, j, g in t.tanda if KELAS_BAGI[j] == c], w) for c, w in WARNA.items()]
    for G, w in lapis:
        A = k.topeng(G)[..., None]
        im = im * (1 - A) + np.array(w) * A
    return k, Image.fromarray(im.round().astype(np.uint8))


def gambar(t, fail):
    """atas: huruf dan titik sahaja, besar dan kecil. Bawah: keratan kanan ke kiri dengan tanda berwarna, nombor tanda (jingga),
    nombor kumpulan atau suku (hijau) dan grid 100 unit"""
    b = unary_union(t.bentuk).bounds
    n = max(1, round((b[2] - b[0]) * (1.1 if b[3] - b[1] < 1100 else .6) / 1800))
    lebar = 1800 * n
    f = ImageFont.load_default(26)
    keping = [_lukis(t, w, False)[1] for w in (1800, 420)]
    k, im = _lukis(t, lebar, True)
    d = ImageDraw.Draw(im)
    for y in range(-600, int(b[3]) + 100, 100):
        Y = (y - k.y0) * k.z
        if 0 < Y < k.H:
            d.line([(0, Y), (k.W, Y)], fill=(205, 222, 240))
            for X in range(0, k.W, 1800):
                d.text((X + 4, Y), f'y {y}', fill=(0, 0, 190), font=f)
    kecil = ImageFont.load_default(20)
    for i, j, g in t.tanda:
        if i is not None and KELAS_BAGI[j] in ('titik', 'baris'):
            d.text(((g.bounds[2] - k.x0) * k.z + 2, (g.bounds[1] - k.y0) * k.z - 14), str(i), fill=(200, 90, 0), font=kecil)
    for i, (nama, g) in enumerate(t.huruf):
        c = ((g.bounds[0] + g.bounds[2]) / 2 - k.x0) * k.z
        for s in (-200, -100, 0, 100, 200):
            d.line([(c + s * k.z, k.H - 14 if s else k.H - 40), (c + s * k.z, k.H)], fill=(0, 120, 0), width=2)
        d.text((c + 6, k.H - 44 - 26 * (i % 2)), f'{i} {nama}' if nama.isascii() else str(i), fill=(0, 120, 0), font=f)
    keping += [im.crop((1800 * i, 0, 1800 * (i + 1), k.H)) for i in reversed(range(n))]
    o = Image.new('RGB', (1800, sum(p.height + 10 for p in keping)), (120, 120, 120))
    y = 0
    for p in keping:
        o.paste(p, (0, y))
        y += p.height + 10
    Path(fail).parent.mkdir(parents=True, exist_ok=True)
    o.save(fail)
    return fail
