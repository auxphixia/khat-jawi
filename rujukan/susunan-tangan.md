# Tajuk susunan tangan

Cara lama yang melahirkan `tajuk/majlis-tilawah-lahad-datu.json`. Guna apabila satu tajuk perlu lebih padat dan berhias daripada
hasil automatik, dan semua perkataannya boleh dibina daripada kumpulan huruf yang ada: `python3 -m khat senarai`, gambar
`contoh/huruf-yang-ada.png`.

```bash
python3 -m khat baharu tila wau ha alif alqur hamza alif nun -o tajuk/tilawah.json   # rangka
python3 -m khat semak tajuk/tilawah.json -o hasil                                    # ukur, kemudian buka gambarnya
```

Titik dan baris dalam rangka disalin daripada tajuk asas, jadi baris itu ikut perkataan *asal*. Betulkan dahulu.

```json
{
  "nama": "nama-fail-hasil", "teks": "داتو", "status": "draf",
  "huruf": [{"huruf": "dal", "v": 2, "y": -28}, {"huruf": "alif", "y": 4}, {"huruf": "tuw", "v": 2, "y": 8}],
  "tanda": [{"jenis": "titik2", "h": 2, "x": 101, "y": -228}, {"jenis": "fatha", "h": 0, "x": 2, "y": -444}]
}
```

- `huruf`: ikut turutan baca. `v` pilih bentuk, `y` naik (tolak) atau turun (tambah), `dx` geser selepas dirapatkan
  (tolak = ke kiri), `k` skala.
- `tanda`: `h` nombor kumpulan yang memiliki tanda itu, `x` dari tengah kumpulan (tambah = ke kanan), `y` dari garis
  dasar (tolak = ke atas). Pilihan: `k` skala, `L` panjang fatha atau kasra, `gap` jarak paling dekat.
- Tanda diletak ikut turutan: titik dahulu, kemudian baris, ihmal, pengisi. Anjakan besar atau tiada ruang disebut dalam laporan.
- Fail yang ada `huruf` dibaca sebagai susunan tangan; fail yang ada `teks` sahaja dibaca sebagai automatik.

## Tambah kumpulan huruf

Kumpulan ialah fungsi dalam `khat/huruf.py` yang memulangkan senarai goresan, didaftarkan dalam `khat/susun.py`:
`'nama': (H.nama, garis_dasar, goresan_yang_dipanjangkan)`, dan maknanya dalam `MAKNA`. Goresan tegak (alif, lam) perlu
`None` atau nombor goresannya di tempat `()`, supaya ia dipanjangkan sama tinggi dengan alif lain.
