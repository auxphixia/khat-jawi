"""Jenis khat. ambil('nasakh') memulangkan satu Gaya: bentuk huruf, pena, jarak dan tandanya sendiri."""
import importlib

DAFTAR = {      # nama: (modul, keterangan)
    'thuluth': ('thuluth', 'Thuluth: tinggi, penuh harakat, untuk tajuk'),
    'nasakh': ('nasakh', 'Nasakh: kecil, jelas, untuk teks dan bacaan'),
    'riqah': ('riqah', "Riq'ah: pendek, tebal, tulisan harian"),
    'farisi': ('farisi', "Farisi (nasta'liq): kata menurun, batang nipis, mangkuk tebal"),
    'diwani': ('diwani', 'Diwani: serba melengkung, batang berbentuk S, ekor panjang'),
    'diwani-jali': ('diwani', 'Diwani Jali: huruf Diwani dengan ruang dipenuhi hiasan halus'),
    'muhaqqaq': ('muhaqqaq', 'Muhaqqaq: batang tinggi dan lurus, mangkuk lebar dan cetek, ekor rata'),
    'raihani': ('muhaqqaq', 'Raihani: adik Muhaqqaq yang kecil, pena halus, ekor panjang dan rata'),
    'kufi': ('kufi', 'Kufi awal: garis dasar tebal dan lurus, batang pendek, kepala bulat, kaf dua garis selari'),
}
SAMA = {'naskh': 'nasakh', 'naskhi': 'nasakh', 'ruqah': 'riqah', "riq'ah": 'riqah', 'tsuluts': 'thuluth', 'thulus': 'thuluth',
        'nastaliq': 'farisi', "nasta'liq": 'farisi', 'taliq': 'farisi', "ta'liq": 'farisi', 'jali': 'diwani-jali', 'jali-diwani': 'diwani-jali',
        'rayhani': 'raihani', 'reyhani': 'raihani', 'muhaqqak': 'muhaqqaq', 'kufic': 'kufi'}
_siap = {}


class Gaya:
    """asas semua jenis khat; setiap modul gaya memberi nilainya sendiri"""
    nama = ''
    RANGKA = ANGKA = BACA = None
    MENEGAK = {'alif', 'lam', 'kaf', 'to', 'la', 'kehe'}
    EKOR, KEPALA = {}, {}
    RAPAT, KATA, TEGAK = 13, 96, 62     # jarak antara suku dalam satu kata, antara kata, dan antara batang tegak
    LEBIH = 62                          # ruang tambahan atas jim untuk titik di bawah huruf sebelumnya
    BAWAH = frozenset()                 # huruf tengah yang turun di bawah garis, perlu ruang sebelum jim
    ATAS = -230                         # di atas garis ini hanya batang tegak
    BARIS = 830                         # jarak antara baris
    BESAR = 1.                          # pembesaran dalam carta dan gambar banding
    ALIF = (7, 9.2)                     # tinggi alif dalam titik, untuk semakan
    TITIK = 58                          # satu titik dalam unit
    PENUH = False                       # ruang kosong dipenuhi hiasan halus oleh penuh()
    JAUH = 150                          # titik boleh diturunkan atau dinaikkan sejauh ini mencari ruang
    GARIS = {'L': 104, 'w': 14}         # panjang dan tebal fathah dan kasrah

    def puncak(s, aras, k=1.):
        pass

    def siap(s, strok):
        raise NotImplementedError

    def sambung(s, x, y, L):
        raise NotImplementedError

    def rupa(s, jenis, **k):
        from ..tanda import rupa
        return rupa(jenis, **k)


def nama_gaya(nama):
    n = (nama or 'thuluth').strip().lower().replace(' ', '-').replace('_', '-')
    n = SAMA.get(n, n)
    if n not in DAFTAR:
        raise SystemExit(f"Jenis khat '{nama}' tiada. Yang ada: {', '.join(DAFTAR)}")
    return n


def ambil(nama=None):
    n = nama_gaya(nama)
    if n not in _siap:
        _siap[n] = importlib.import_module('.' + DAFTAR[n][0], __name__).gaya(n)
        _siap[n].nama = n
    return _siap[n]
