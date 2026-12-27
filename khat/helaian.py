"""Helaian contoh semua kumpulan huruf, untuk melihat apa yang ada."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from .eksport import Kanvas
from .pena import shape
from .susun import DAFTAR, PEN, kumpulan

VARIAN = {'wau': (0, 1, 2), 'alif': (0, 1, 2), 'dal': (0, 1, 2), 'yar': (0, 1), 'tuw': (0, 1, 2), 'majlisp': (60,), 'ngkatp': (1.36,)}


def helaian(fail, lebar=1800, skala=.42):
    f = ImageFont.load_default(20)
    petak = []
    for n in DAFTAR:
        for v in VARIAN.get(n, (0,)):
            g = shape(kumpulan(n, v), PEN)
            k = Kanvas([g], 30, 30, max(60, int((g.bounds[2] - g.bounds[0] + 60) * skala)))
            a = Image.fromarray((255 - k.topeng() * 238).astype(np.uint8))
            nama = n + (f':{v}' if n in VARIAN else '')
            t = Image.new('L', (max(a.width, int(f.getlength(nama)) + 12), a.height + 30), 255)
            t.paste(a, ((t.width - a.width) // 2, 30))
            ImageDraw.Draw(t).text((6, 4), nama, fill=90, font=f)
            petak.append(t)
    x = y = tinggi = 0
    letak = []
    for t in petak:
        if x + t.width > lebar:
            x, y, tinggi = 0, y + tinggi + 16, 0
        letak.append((t, x, y))
        x, tinggi = x + t.width + 16, max(tinggi, t.height)
    o = Image.new('L', (lebar, y + tinggi), 255)
    for t, x, y in letak:
        o.paste(t, (x, y))
    o.save(fail)
    return fail
