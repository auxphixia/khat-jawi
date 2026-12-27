# khat-jawi

Skill Claude untuk menulis teks Jawi atau Arab sebagai khat dalam sembilan jenis, goresan demi goresan, tanpa fon.

![Teks yang sama dalam semua jenis khat](contoh/banding-semua-jenis.png)

Untuk ayat Al-Quran guna Nasakh, Thuluth, Muhaqqaq atau Raihani sahaja, dan minta khattat semak sebelum cetak.

![Bismillah](contoh/bismillah-emas-gelap.png)

> **Draf, bukan karya khattat.** Ejaan, baris dan bentuk huruf perlu disemak khattat atau guru Jawi sebelum cetakan rasmi.

## Pasang dalam Claude

Yang diperlukan cuma `khat-jawi.zip`. Jangan buka atau zip semula fail itu.

**Aplikasi Claude (web atau komputer):**

1. Pastikan Claude dibenarkan menjalankan kod dan membuat fail: **Settings > Capabilities**.
2. Buka **Plugins** di bar sisi (claude.ai/plugins), tekan **Add**, kemudian **Upload plugin**, dan pilih `khat-jawi.zip`.
   Kalau bar sisi masih menunjukkan **Customize**: **Skills > + > Create skill > Upload a skill**.
3. Pastikan skill `khat-jawi` dihidupkan, kemudian minta dalam chat baharu, contohnya "tulis nama Aminah dalam khat nasakh".

**Claude Code:** buka zip di dalam `~/.claude/skills/`, supaya fail panduannya berada di `~/.claude/skills/khat-jawi/SKILL.md`.

Kali pertama, Claude mungkin perlu memasang pakej dalam `requirements.txt`.

## Cuba tanpa Claude

Perlu Python 3.10 ke atas.

```bash
python3 -m pip install -r requirements.txt
python3 ujian/uji.py                                                   # semua lulus?
python3 -m khat tulis "سلامت داتڠ ک نݢري سبه" -o tajuk/selamat-datang.json   # tulis dan semak
python3 -m khat bina tajuk/selamat-datang.json -o hasil                # SVG dan PNG
python3 -m khat tulis "لاهد داتو" --gaya kufi -o tajuk/lahad-datu.json   # jenis khat lain
python3 -m khat banding "لاهد داتو" -o hasil/banding.png                # semua jenis dalam satu gambar
```

Semak huruf yang mudah keliru, sebelah menyebelah: `python3 -m khat keliru --gaya kufi -o hasil/keliru.png`.

`--gaya` satu daripada `thuluth` (asal), `nasakh`, `riqah`, `farisi`, `diwani`, `diwani-jali`, `muhaqqaq`, `raihani`, `kufi`.
`--baris 2` pecah kepada dua baris. `--hias 4` tambah empat pengisi kecil.

![Selamat datang](contoh/selamat-datang-kertas-lama.png)
![Al-Ikhlas](contoh/al-ikhlas-emas-gelap.png)

## Huruf yang ada

Semua huruf Arab, huruf khas Jawi (چ ڠ ڤ ݢ ڽ ۏ), hamzah dan kerusinya, lam-alif, angka, tanda baca dan baris, dalam semua bentuk
sambungan:

![Carta huruf](contoh/carta-huruf.png)

Carta jenis lain: [Nasakh](contoh/carta-nasakh.png), [Riq'ah](contoh/carta-riqah.png), [Farisi](contoh/carta-farisi.png),
[Diwani](contoh/carta-diwani.png), [Diwani Jali](contoh/carta-diwani-jali.png), [Muhaqqaq](contoh/carta-muhaqqaq.png),
[Raihani](contoh/carta-raihani.png), [Kufi](contoh/carta-kufi.png).

## Tajuk susunan tangan

Tajuk asas projek ini digubah kumpulan demi kumpulan, lebih padat dan berhias daripada hasil automatik
([caranya](rujukan/susunan-tangan.md)):

![Majlis Tilawah Al-Quran Peringkat Daerah Lahad Datu](contoh/majlis-tilawah-lahad-datu-emas-gelap.png)

## Isi

| Folder | Isi |
|---|---|
| `SKILL.md` | panduan untuk Claude |
| `khat/` | kod: pena, bentuk huruf Thuluth, penyusun teks, tanda, semakan, eksport |
| `khat/gaya/` | satu fail setiap jenis khat |
| `data/` | goresan Thuluth dari lembaran latihan 1866 |
| `tajuk/` | satu fail JSON setiap tajuk |
| `rujukan/` | kaedah dan sumber, pelajaran, cara mengubah huruf |
| `ujian/` | ujian ringkas |

## Lesen

Hak cipta (c) 2026 auxphixia. Dua lesen dipakai:

| Bahagian | Lesen |
|---|---|
| Kod, panduan, dan bentuk Nasakh, Riq'ah, Farisi, Diwani, Diwani Jali, Muhaqqaq, Raihani dan Kufi | [MIT](LICENSE-MIT.txt) |
| Bentuk Thuluth: `data/strok.json`, bentuk dan ukuran huruf dalam `khat/huruf.py` dan `khat/bentuk.py`, tajuk dalam `tajuk/`, dan gambar Thuluth dalam `contoh/` (termasuk `banding-semua-jenis.png`) | [CC BY-SA 3.0 IGO](LICENSE-CC-BY-SA-3.0-IGO.txt) |

Maksudnya bila kau guna skill ini:

- **Selain Thuluth:** khat yang kau buat boleh dipakai sesuka hati, termasuk untuk jualan. Kalau kau kongsi semula kodnya, sertakan fail lesen MIT.
- **Thuluth:** boleh juga dipakai dan dijual. Kalau hasilnya diedarkan, beri kredit, sebut perubahan yang dibuat, dan kongsi dengan lesen yang sama.
  Kredit yang boleh disalin: "Khat Thuluth dibuat dengan khat-jawi (auxphixia), berdasarkan gambar Khalili Collections / CC BY-SA 3.0 IGO."

Pembahagian ini langkah berhati-hati, bukan nasihat undang-undang. Sumber penuh: [KREDIT.md](KREDIT.md).
