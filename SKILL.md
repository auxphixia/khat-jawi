---
name: khat-jawi
description: Tulis sebarang teks Jawi atau Arab sebagai khat dalam sembilan jenis (Thuluth, Nasakh, Riq'ah, Farisi atau nasta'liq, Diwani, Diwani Jali, Muhaqqaq, Raihani, Kufi) sebagai SVG dan PNG emas, hitam lutsinar atau dakwat atas kertas lama, dilukis goresan demi goresan, bukan taip guna fon. Guna skill ini setiap kali pengguna minta khat, kaligrafi Jawi atau Arab, mana-mana jenis khat, banding jenis khat, nama, doa, zikir atau ayat dalam khat, tajuk Jawi untuk poster, sijil, backdrop, majlis atau masjid, atau minta khat sedia ada dibaiki sebab "tak nampak macam khat", huruf salah baca, titik salah tempat, hiasan terlalu banyak atau pena terlalu nipis. Use for thuluth, naskh, ruqah, nastaliq, diwani, muhaqqaq, rayhani and kufic calligraphy, Jawi or Arabic lettering and khat artwork.
---

# Khat

Taip teks, skill ini pilih bentuk setiap huruf (tunggal, awal, tengah, akhir), sambung dengan goresan pena, rapatkan kanan
ke kiri, dan letak titik serta baris dekat hurufnya sendiri. Semua huruf Arab dan huruf khas Jawi ada: چ ڠ ڤ ݢ ڽ ۏ.
Carta penuh: `contoh/carta-huruf.png` (Thuluth) dan `contoh/carta-<jenis>.png`.

## Pilih jenis khat

**Untuk ayat Al-Quran:** guna `nasakh`, `thuluth`, `muhaqqaq` atau `raihani` sahaja. Jangan guna `diwani`, `diwani-jali`, `riqah`,
`farisi` atau `kufi` untuk ayat: huruf dan titiknya diringkaskan, atau hiasannya mengganggu baris, jadi mudah tersalah baca. Kalau
pengguna tetap minta, beritahu sebabnya dahulu. Dalam jenis apa pun, khattat perlu semak sebelum ayat dicetak.

Satu pilihan, `--gaya`, menukar bentuk huruf, pena, garis dasar, jarak dan tandanya sekali. Asalnya Thuluth. Lihat semuanya
bersebelahan dalam `contoh/banding-semua-jenis.png`.

| `--gaya` | Rupa | Sesuai untuk |
|---|---|---|
| `thuluth` | batang tinggi, mangkuk dalam | tajuk, sijil, backdrop |
| `nasakh` | kecil, rata, paling mudah dibaca | teks panjang, ayat, nama |
| `riqah` | pendek dan tebal, dua titik jadi sengkang | tulisan santai, label |
| `farisi` | kata menurun ke kiri, batang nipis, mangkuk tebal | puisi, nama, kad |
| `diwani` | serba melengkung, batang berbentuk S | jemputan, sijil |
| `diwani-jali` | huruf Diwani, ruangnya penuh hiasan halus | hiasan; bukan untuk ayat atau teks yang perlu dibaca cepat |
| `muhaqqaq` | batang tinggi lurus, mangkuk lebar dan cetek | tajuk yang tenang, ayat |
| `raihani` | adik Muhaqqaq: pena halus, ekor panjang rata | ayat, teks sederhana |
| `kufi` | garis dasar tebal dan lurus, kepala bulat | logo, tajuk moden, hiasan |

Nama lain diterima: naskh, ruqah, nastaliq, jali, rayhani, muhaqqak, kufic. Kalau pengguna tak sebut jenis, guna Thuluth untuk
tajuk dan Nasakh untuk teks panjang, dan sebut pilihan itu. Kalau pengguna tak pasti, tunjuk teksnya dalam semua jenis:

```bash
python3 -m khat banding "لاهد داتو" "سلامت داتڠ" -o hasil/banding.png        # tambah -g nasakh diwani untuk sebahagian sahaja
```

**Hasilnya draf yang kemas, bukan karya khattat.** Beritahu pengguna di awal: ejaan, baris dan bentuk huruf perlu disemak
khattat atau guru Jawi sebelum cetakan rasmi.

## Sediakan

Jalankan semua arahan dari folder skill ini (folder yang ada `SKILL.md`). Perlu Python 3.10 ke atas dan pakej dalam
`requirements.txt`. Kalau pakej belum ada dan pengguna belum minta dipasang, tanya dahulu.

```bash
python3 -m pip install -r requirements.txt
python3 ujian/uji.py
```

## Aliran kerja

1. **Sahkan teks dahulu.** Ejaan salah merosakkan semua kerja selepasnya.
   - Teks rumi: tukar ke Jawi, tunjuk kepada pengguna, dan sebut perkataan mana yang kau tak pasti. Ejaan nama ikut kata
     tuannya. Contoh: Lahad Datu ialah **لاهد داتو**, bukan لحد داتو.
   - Ayat Al-Quran, hadis dan doa: salin dari sumber yang boleh dibuka, bukan dari ingatan. Selepas dilukis, banding huruf
     demi huruf dan baris demi baris dengan sumber itu, dan beritahu sumbernya.
   - Skill ini hanya melukis baris yang ada dalam teks. Jangan tambah baris sendiri tanpa memberitahu. Satu pengecualian:
     lafaz Allah tanpa baris diberi syaddah dan alif tegak, dan laporan menyebutnya.
2. **Tulis.**
   ```bash
   python3 -m khat tulis "سلامت هاري راي" --gaya nasakh -o tajuk/hari-raya.json
   ```
   Pilihan: `--gaya` jenis khat, `--baris 2` untuk pecah kepada dua baris, `--hias 4` untuk empat pengisi kecil, `@fail.txt` ganti teks panjang.
   Huruf yang tiada bentuk ditolak dengan namanya, dan tiada apa-apa ditulis.
3. **Buka gambar semakan.** Ukuran tidak nampak huruf yang salah baca. Lihat besar dan kecil. Baca semula perkataan itu dari
   gambar, bukan dari ingatan, kemudian semak setiap titik dan setiap baris.
4. **Laras kalau perlu**, ikut nombor dalam gambar, kemudian `python3 -m khat semak tajuk/hari-raya.json`.
5. **Eksport.**
   ```bash
   python3 -m khat bina tajuk/hari-raya.json -o hasil --versi hitam emas gelap kertas
   ```
   `hitam` dan `emas` lutsinar, `gelap` emas atas hitam, `kertas` dakwat atas kertas lama (PNG sahaja; yang lain ada SVG).
   Buka setiap PNG sebelum menghantarnya.
6. **Hantar sebagai draf.** Sebut apa yang belum disahkan: ejaan, baris, bentuk huruf. Jangan kata "100 peratus" atau "ikut
   kaedah penuh".

## Fail tajuk automatik

```json
{
  "nama": "hari-raya", "teks": "سلامت هاري راي", "gaya": "nasakh", "status": "draf", "baris": 1, "hias": 0,
  "laras": [
    {"suku": 3, "dx": 20, "dy": 0},
    {"suku": 0, "huruf": 1, "regang": 60},
    {"tanda": 4, "dx": -15, "dy": -10}
  ]
}
```

- **gaya** ialah jenis khat. Tukar nilainya untuk teks yang sama dalam jenis lain; `laras` lama mungkin perlu dibuang kerana
  jaraknya berbeza.
- **suku** ialah kumpulan huruf yang bersambung, nombor hijau dalam gambar. `dx` tambah = ke kanan (lebih rapat), tolak = ke
  kiri (lebih renggang); suku selepasnya ikut bergerak. `dy` tolak = naik.
- **regang** memanjangkan sambungan selepas huruf ke-`huruf` (kira dari 0) dalam suku itu. Tatwil `ـ` dalam teks buat kerja
  yang sama.
- **tanda** ialah titik atau baris, nombor jingga. `dx` dan `dy` ialah permintaan; mesin tetap cari ruang yang tidak
  menyentuh dakwat lain.
- `jarak_baris` jarak antara baris, asalnya ikut jenis khat (Thuluth 830). Satu titik (lebar mata pena) Thuluth lebih kurang 58 unit, jenis lain 34
  hingga 58.
- Laporan "TIADA RUANG" bermakna satu tanda tidak dilukis. Itu mesti dibaiki dengan `regang` atau `dx`, jangan dihantar.

## Bila perlu susunan tangan

Untuk satu tajuk penting yang padat dan berhias, seperti `tajuk/majlis-tilawah-lahad-datu.json`, ada cara kedua: kumpulan huruf
yang sudah digubah khusus, setiap satu diletak dengan tangan. Cara itu lebih kaya tetapi hurufnya terhad. Formatnya dalam
`rujukan/susunan-tangan.md`.

## Semak huruf yang mudah keliru

```bash
python3 -m khat keliru --gaya kufi -o hasil/keliru.png        # ra/dal, ha/mim, fa/mim, ain/fa, lam-alif/dua lam dan lain-lain, sebelah menyebelah
```

Buat ini setiap kali bentuk huruf diubah atau jenis baharu ditambah, dan tengok sendiri gambarnya. Ujian automatik hanya tahu bentuk
itu sah dan titiknya ada; ia tidak tahu ra sudah kelihatan seperti dal. Kalau satu pasangan nampak sama, lukis semula hurufnya.

## Apa yang kuat dan apa yang lemah

- Kuat: perkataan dan ayat satu hingga tiga baris, dengan atau tanpa baris, Jawi dan Arab.
- Setiap jenis ada huruf sendiri dalam semua bentuk sambungan, dipelajari dari contoh lama jenis itu. Kecuali: Diwani Jali memakai
  huruf Diwani dengan ruang yang diisi, dan Raihani memakai kerangka Muhaqqaq dengan pena, batang dan ekornya sendiri. Sejarahnya
  memang begitu, tetapi beritahu pengguna kalau dia tanya bezanya.
- Lemah: ini khat sebaris yang boleh dibaca. Tiada susunan bertindih (istif), tiada pilihan bentuk hiasan untuk huruf yang
  sama, dan huruf yang berulang nampak sama.
- Kufi di sini Kufi awal mushaf, dengan titik dan baris biasa ditambah supaya boleh dibaca. Kufi berbunga dan Kufi petak belum ada.
  Khat Ijazah (Tawqi') dan Maghribi juga belum ada.
- Diwani Jali: tanda kecil di celah huruf ialah hiasan, bukan baris bacaan, dan letaknya dibuat mesin.
- Lesen: kod dan jenis lain MIT; bentuk Thuluth CC BY-SA 3.0 IGO. Kalau pengguna mahu mengedarkan khat Thuluth, beritahu tentang kredit
  dan lesen yang sama, ikut bahagian Lesen dalam `README.md`.
- Bentuk yang dilukis sendiri, bukan dari lembaran 1866, disenaraikan dalam `rujukan/kaedah.md`.
- Tiada huruf Urdu, Parsi atau bahasa lain selain yang ada dalam carta. Tanda waqaf mushaf dibuang dengan amaran.

## Kesilapan yang pernah ditegur

Semak semuanya sebelum hantar. Cerita dan cara baiki ada dalam `rujukan/pelajaran.md`.

- Mim nampak macam **fa**, dal terbaca **ra**, waw hujung nampak macam **qaf**.
- Titik satu huruf tersepit dekat huruf lain, atau dua perkataan nampak bercantum.
- Alif dan lam terlalu rapat sampai nampak satu batang.
- Hiasan terlalu banyak: pengisi hanya untuk ruang yang memang kosong. Mula dengan sifar.
- Jenis khat bercampur: kepala huruf satu jenis dengan ekor jenis lain. Banding dengan `contoh/carta-<jenis>.png`.
- Pena terlalu nipis dan alif terlalu pendek: kelihatan macam fon, bukan khat.

Baca `rujukan/kaedah.md` sebelum mengubah bentuk huruf atau apabila pengguna bertanya "betul ikut kaedah ka?". Cara melukis
atau menambah huruf ada dalam `rujukan/huruf.md`.

## Bahan rujukan pengguna

Kalau pengguna hantar contoh khat orang lain, ambil prinsipnya sahaja (tebal pena, kepadatan, tinggi alif). Jangan jiplak
bentuknya: karya bertanda tangan atau bertera air ada tuannya. Jangan simpan gambar itu dalam repo ini.
