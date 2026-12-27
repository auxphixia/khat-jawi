"""Thuluth: huruf dalam bentuk.py, dipadankan dengan lembaran 1866. Gaya asal projek ini; angkanya tidak diubah."""
import math

from .. import bentuk as B
from ..pena import shape
from ..susun import PEN
from . import Gaya

TINGGI = -470


class Thuluth(Gaya):
    RANGKA, ANGKA, BACA = B.RANGKA, B.ANGKA, B.BACA
    EKOR = {'ra': 175, 'wau': 175, 'mim': 210, 'nun': 60, 'sin': 60, 'sad': 60, 'qaf': 60, 'ya': 55, 'lam': 45, 'ba': 45, 'fa': 45, 'kaf': 45, 'kehe': 45, 'dal': 25}
    KEPALA = {'kaf': 150, 'kehe': 150, 'jim': 20}

    def puncak(s, aras, k=1.):
        B.PUNCAK = min(TINGGI * k + aras, -250)

    def siap(s, strok):
        return shape(strok, PEN)

    def sambung(s, x, y, L):
        if L > 24:
            return [B.chain(B.J(x, y), B.N([(x - L * t, y + 9 * math.sin(math.pi * t) * min(1, L / 90), 31) for t in (.25, .5, .75)]), B.J(x - L, y), r=10)]
        return [B.J(x, y), B.J(x - L, y)] if L < 14 else [B.chain(B.J(x, y), B.J(x - L, y), r=6)]


gaya = lambda nama: Thuluth()
