# Bentuk huruf: cara ia disimpan, diubah dan ditambah

Bentuk Thuluth ada dalam `khat/bentuk.py`; jenis lain dalam `khat/gaya/<jenis>.py`. Lihat semuanya:
`python3 -m khat carta --gaya nasakh -o hasil/carta.png`.

## Empat bentuk

`RANGKA['ba'] = (tunggal, awal, tengah, akhir)`. Satu rangka dikongsi huruf yang berbeza titik sahaja: ب ت ث پ memakai `ba`.
Titik dan rangka bagi setiap huruf ada dalam jadual `HURUF` di `khat/teks.py`.

Setiap fungsi memulangkan `Bentuk(goresan, keluar, dasar, tx, dalam)`:

- Sambungan kanan (bentuk tengah dan akhir) bermula di **(0, 0)**. Sambungan kiri (awal dan tengah) keluar di `keluar`. Kedua-duanya
  memakai `J(x, y)`: garis mendatar dengan mata pena yang sama, jadi mana-mana dua huruf boleh bertemu tanpa bucu.
- `dasar`: berapa huruf akhir itu turun dari titik sambung. `tx`: tempat titik di sepanjang huruf. `dalam`: tempat titik di
  dalam mangkuk (jim, nun).
- y ke bawah. Goresan penuh lebar 28 hingga 36 sebelum pena ditebalkan 1.51 kali. Puncak alif di -470.

## Tambah huruf yang cuma beza titik

Satu baris dalam `HURUF`, contohnya `'ٹ': ('ba', 'titik2', 'atas')`. Jenis tanda ada dalam `khat/tanda.py`.

## Ubah atau lukis bentuk

Alat dalam `khat/pena.py`:

- `N([(x, y, lebar), ...])` goresan sendiri melalui titik-titik itu. `a0` dan `a1` darjah potongan mata pena di hujung.
- `F(nama, i)` goresan dari lembaran 1866 (`data/strok.json`); `.cut(p0, p1)` ambil sebahagian, `.mv`, `.sc`, `.rot`,
  `.taper(a, b)` tiruskan hujung.
- `chain(a, b, r=12)` sambung jadi satu tarikan yang licin. `rev(s)` terbalikkan arah.

Turutan kerja:

1. Cari contoh huruf itu dalam latihan bertitik seorang khattat, bukan fon dan bukan poster. Kira titiknya.
2. Lukis, lihat dalam carta di sebelah huruf lain: tebal, condong dan garis dasar mesti sepadan.
3. Uji dalam perkataan sebenar: selepas gigi, selepas lam, sebelum jim, sebelum alif, di hujung.
4. Lihat kecil dan tanpa titik. Kalau boleh terbaca huruf lain, bentuknya belum betul.
5. Jalankan `ujian/uji.py`, dan catat dalam `kaedah.md` sama ada bentuk itu dari sumber atau lukisan sendiri.

## Jenis khat dan cara menambahnya

`khat/gaya/__init__.py` menyimpan senarai `DAFTAR` dan kelas asas `Gaya`: bentuk huruf (`RANGKA`), jarak (`RAPAT`, `KATA`, `TEGAK`),
huruf yang ekornya boleh masuk ke bawah jirannya (`EKOR`), julat tinggi alif (`ALIF`), dan cara melukis titik serta baris (`rupa`).

Jenis yang ditulis dengan pena rata (Nasakh, Riq'ah, Farisi, Diwani, Muhaqqaq, Raihani) memakai `khat/gaya/mata.py`:

- `Pena(lebar, sudut, tebal, skala)`; `P.g((x, y), (x, y, tekan), '/', ...)` satu tarikan melalui titik itu. `tekan` 1 = seluruh mata pena,
  .3 = hujung tirus; `'/'` = bucu. Mata pena tetap sudutnya, jadi tebal nipis datang sendiri dan dua huruf bertemu tanpa tampalan.
- Sambungan kanan di (0, 0). `keluar` boleh lebih rendah daripada itu: begitulah kata Farisi dan Diwani menurun.

Kufi memakai `pita(tepi_atas, tepi_bawah)` dan `isi(..., pusat, r)` dalam `khat/gaya/kufi.py`, kerana garisnya tidak datang dari mata pena serong.

Jenis baharu: salin fail jenis yang paling hampir, lukis setiap huruf dari contoh lama, daftar dalam `DAFTAR`, kemudian
`python3 ujian/uji.py <jenis>` dan `python3 -m khat keliru --gaya <jenis>`. Jangan condongkan atau kecilkan huruf jenis lain; hasilnya tetap nampak jenis asal.

## Cara susunan berjalan (`khat/teks.py`)

1. `baca`: teks dipecah kepada kata dan suku; angka 0-9 jadi ٠-٩; huruf yang tiada bentuk ditolak.
2. `bina_suku`: huruf disambung kanan ke kiri. Huruf sebelum jim duduk lebih tinggi. Lengan kaf dan batang tegak dijarakkan.
3. `susun_baris`: suku dirapatkan mengikut bentuk sebenar. Ekor ra, waw dan mim boleh masuk ke bawah huruf seterusnya.
   `RAPAT`, `KATA` dan `TEGAK` ialah jarak dalam kata, antara kata, dan antara batang tegak.
4. `letak_tanda`: semua titik dahulu, kemudian baris. Setiap tanda mencari ruang terdekat yang tidak menyentuh dakwat dan lebih
   dekat dengan hurufnya sendiri daripada huruf lain. Kalau tiada ruang, sambungan dipanjangkan sedikit dan dicuba semula.
