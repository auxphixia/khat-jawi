# Melukis huruf baharu

Kumpulan huruf ialah fungsi dalam `khat/huruf.py` yang memulangkan senarai goresan, didaftarkan dalam `khat/susun.py`.

## Apa yang ada

Kumpulan siap: `python3 -m khat senarai --gambar hasil/huruf.png`.

Goresan mentah dari lembaran 1866 dalam `data/strok.json`, dipanggil `F(nama, i)`: `alif`, `la`, `jim`, `sin`, `sinpj` (sin
panjang), `ain`, `ainmed` (ain tengah), `fara` (fa-ra), `fadal` (fa-dal), `qaf`, `kafba` (kaf-ba), `kafpj` (kaf panjang), `mim`,
`mimra`, `nun`, `hafin` (ha/jim hujung), `hainit` (ha awal), `wau`, `raj` (ra), `panjang`. Sebahagiannya belum dipakai oleh mana-mana
kumpulan, jadi ia bahan mula yang baik.

**Belum ada langsung:** sad, dad, ta (ط), za, ba atau ta tunggal, kaf dan lam tunggal, mim hujung, ya hujung, ca, ga dan
lain-lain. Banyak huruf yang ada pun cuma dalam kedudukan yang dipakai tajuk asas.

## Alat dalam `khat/pena.py`

- `N([(x, y, lebar), ...])` goresan sendiri melalui titik-titik itu. `a0` dan `a1` darjah potongan mata pena di hujung.
- `F(nama, i)` goresan dari lembaran; `.cut(p0, p1)` ambil sebahagian, `.mv`, `.sc`, `.rot`, `.taper(a, b)` tiruskan hujung.
- `chain(a, b, r=12)` sambung jadi satu tarikan yang licin. `rev(s)` terbalikkan arah.

Ukuran lembaran: satu titik lebih kurang 38 unit, goresan penuh lebar 28 hingga 36, dan y ke bawah.

## Contoh yang sudah diuji: ra tunggal

```python
# khat/huruf.py
def ra(v=0):
    """ra tunggal: kepala lukisan sendiri, ekor dari lembaran 1866; belum disemak khattat"""
    kepala = N([(556, 318, 3), (566, 336, 18), (572, 362, 28), (566, 392, 27)])
    ekor = F('fara', 0).cut((548, 418), (263, 468))
    return [chain(kepala, ekor, r=9).taper(0, 40, .12)]

# khat/susun.py, dalam DAFTAR: (fungsi, garis dasar dalam ukuran asal, goresan yang dipanjangkan)
'ra': (H.ra, 475, ()),
# dan dalam MAKNA
'ra': 'ر tunggal',
```

Goresan tegak (alif, lam) perlu `None` atau nombor goresannya di tempat `()`, supaya ia dipanjangkan sama tinggi dengan alif lain.

## Turutan kerja

1. Cari contoh huruf itu dalam latihan bertitik seorang khattat, bukan fon dan bukan poster. Kira titiknya.
2. Lukis, kemudian lihat dengan `senarai --gambar` di sebelah huruf lain: tebal, condong dan garis dasar mesti sepadan.
3. Lihat huruf itu kecil dan tanpa titik. Kalau boleh terbaca huruf lain, bentuknya belum betul.
4. Tambah titiknya pada fail tajuk, kemudian `semak`.
5. Catat dalam `kaedah.md` sama ada bentuk itu dari sumber atau lukisan sendiri.
