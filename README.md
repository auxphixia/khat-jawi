# khat-thuluth

Skill Claude untuk menulis teks Jawi atau Arab sebagai khat thuluth, goresan demi goresan, tanpa fon.

![Bismillah](contoh/bismillah-emas-gelap.png)

> **Draf, bukan karya khattat.** Ejaan, baris dan bentuk huruf perlu disemak khattat atau guru Jawi sebelum cetakan rasmi.

## Cuba

Perlu Python 3.10 ke atas.

```bash
python3 -m pip install -r requirements.txt
python3 ujian/uji.py                                                   # semua lulus?
python3 -m khat tulis "سلامت داتڠ ک نݢري سبه" -o tajuk/selamat-datang.json   # tulis dan semak
python3 -m khat bina tajuk/selamat-datang.json -o hasil                # SVG dan PNG
```

`--baris 2` pecah kepada dua baris. `--hias 4` tambah empat pengisi kecil.

![Selamat datang](contoh/selamat-datang-kertas-lama.png)
![Al-Ikhlas](contoh/al-ikhlas-emas-gelap.png)

## Huruf yang ada

Semua huruf Arab, huruf khas Jawi (چ ڠ ڤ ݢ ڽ ۏ), hamzah dan kerusinya, lam-alif, angka, tanda baca dan baris, dalam semua bentuk
sambungan:

![Carta huruf](contoh/carta-huruf.png)

## Tajuk susunan tangan

Tajuk asas projek ini digubah kumpulan demi kumpulan, lebih padat dan berhias daripada hasil automatik
([caranya](rujukan/susunan-tangan.md)):

![Majlis Tilawah Al-Quran Peringkat Daerah Lahad Datu](contoh/majlis-tilawah-lahad-datu-emas-gelap.png)

## Guna dalam Claude

- **Claude Code:** klon repo ini ke `~/.claude/skills/khat-thuluth`, kemudian minta khat seperti biasa.
- **Aplikasi Claude:** simpan pakej `.skill` atau zip folder ini sebagai skill.

## Isi

| Folder | Isi |
|---|---|
| `SKILL.md` | panduan untuk Claude |
| `khat/` | kod: pena, bentuk huruf, penyusun teks, tanda, semakan, eksport |
| `data/` | goresan dari lembaran latihan 1866 |
| `tajuk/` | satu fail JSON setiap tajuk |
| `rujukan/` | kaedah dan sumber, pelajaran, cara mengubah huruf |
| `ujian/` | ujian ringkas |

Kredit dan hak: [KREDIT.md](KREDIT.md). Lesen belum dipilih.
