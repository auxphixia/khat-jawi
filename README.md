# khat-thuluth

Skill Claude untuk melukis tajuk khat thuluth Jawi sebaris, goresan demi goresan, tanpa fon.

![Majlis Tilawah Al-Quran Peringkat Daerah Lahad Datu](contoh/majlis-tilawah-lahad-datu-emas-gelap.png)

> **Draf, bukan karya khattat.** Ejaan, baris dan bentuk huruf perlu disemak khattat atau guru Jawi sebelum cetakan rasmi.

## Cuba

Perlu Python 3.10 ke atas.

```bash
python3 -m pip install -r requirements.txt
python3 ujian/uji.py                                              # semua lulus?
python3 -m khat bina tajuk/majlis-tilawah-lahad-datu.json -o hasil     # SVG dan PNG tajuk asas
```

## Tajuk baharu

```bash
python3 -m khat senarai                                           # kumpulan huruf yang ada
python3 -m khat baharu dal alif hamza yar ha -o tajuk/daerah.json # rangka
python3 -m khat semak tajuk/daerah.json -o hasil                  # ukur, kemudian buka gambarnya
python3 -m khat bina tajuk/daerah.json -o hasil
```

Ia **tidak** menulis sebarang teks secara automatik. Hanya huruf dalam gambar di bawah yang sudah dilukis; yang lain kena
dilukis dahulu ([caranya](rujukan/huruf.md)).

![Kumpulan huruf yang ada](contoh/huruf-yang-ada.png)

Contoh kedua, *Tilawah Al-Quran Lahad Datu*, digubah semula daripada huruf yang sama:

![Tilawah Al-Quran Lahad Datu](contoh/tilawah-alquran-lahad-datu-emas-gelap.png)

## Guna dalam Claude

- **Claude Code:** klon repo ini ke `~/.claude/skills/khat-thuluth`, kemudian minta khat seperti biasa.
- **Aplikasi Claude:** simpan pakej `.skill` atau zip folder ini sebagai skill.

## Isi

| Folder | Isi |
|---|---|
| `SKILL.md` | panduan untuk Claude |
| `khat/` | kod: pena, huruf, susunan, tanda, semakan, eksport |
| `data/` | goresan dari lembaran latihan 1866 |
| `tajuk/` | gubahan, satu fail JSON setiap tajuk |
| `rujukan/` | kaedah dan sumber, pelajaran, cara melukis huruf |
| `ujian/` | ujian ringkas |

Kredit dan hak: [KREDIT.md](KREDIT.md). Lesen belum dipilih.
