---
name: khat-thuluth
description: Lukis tajuk khat thuluth Jawi sebaris (SVG dan PNG emas, hitam lutsinar atau dakwat atas kertas lama) goresan demi goresan, bukan taip guna fon. Guna skill ini setiap kali pengguna minta khat, kaligrafi Jawi atau Arab, tulisan thuluth, tajuk Jawi untuk poster, sijil, backdrop, majlis atau masjid, atau minta khat sedia ada dibaiki sebab "tak nampak macam khat", huruf salah baca, titik salah tempat, hiasan terlalu banyak atau pena terlalu nipis. Use for thuluth calligraphy, Jawi title lettering and khat artwork.
---

# Khat thuluth sebaris

Skill ini melukis huruf sebagai goresan pena lalu menyusunnya rapat, kanan ke kiri. Hasilnya draf yang kemas untuk
dibawa kepada khattat atau guru Jawi. Ia bukan pengganti mereka.

**Had yang penting, beritahu pengguna di awal:** skill ini *tidak* boleh menulis sebarang teks. Yang ada cuma kumpulan
huruf dalam `python3 -m khat senarai` (gambar: `contoh/huruf-yang-ada.png`). Huruf lain kena dilukis dahulu, dan itu
kerja teliti, bukan satu arahan. Lihat `rujukan/huruf.md`.

## Sediakan

Jalankan semua arahan dari folder skill ini (folder yang ada `SKILL.md`). Perlu Python 3.10 ke atas dan pakej dalam
`requirements.txt`. Kalau pakej belum ada dan pengguna belum minta dipasang, tanya dahulu.

```bash
python3 -m pip install -r requirements.txt
python3 ujian/uji.py
```

## Aliran kerja

1. **Sahkan ejaan Jawi dahulu.** Tunjuk teks Jawi kepada pengguna sebelum melukis, dan sebut perkataan mana yang kau tak
   pasti. Ejaan salah merosakkan semua kerja selepasnya. Ejaan nama tempat ikut kata pengguna: Lahad Datu ialah
   **لاهد داتو**, bukan لحد داتو.
2. **Pecahkan teks kepada kumpulan bersambung** dan padankan dengan `python3 -m khat senarai`. Alif, dal, ra dan waw
   memutuskan sambungan. Contoh: داتو = `dal alif tuw`.
   - Semua kumpulan ada: terus ke langkah 3.
   - Ada yang tiada: beritahu pengguna huruf mana, kemudian lukis ikut `rujukan/huruf.md`. Jangan ganti dengan fon dan
     jangan guna huruf yang lebih kurang serupa.
3. **Buat rangka.** Titik dan baris disalin daripada tajuk asas, jadi baris itu ikut perkataan *asal*.
   ```bash
   python3 -m khat baharu tila wau ha alif alqur hamza alif nun -o tajuk/tilawah-alquran.json
   ```
   Isi `teks`, betulkan baris ikut perkataan baharu. Format fail ada di bawah.
4. **Semak, lihat, betulkan, ulang.**
   ```bash
   python3 -m khat semak tajuk/tilawah-alquran.json -o hasil
   ```
   Baca laporan, kemudian **buka gambarnya**. Ukuran tidak nampak huruf yang salah baca. Lihat bahagian tanpa tanda
   dahulu, besar dan kecil: setiap huruf mesti boleh dibaca dari bentuknya sendiri. Kemudian lihat setiap titik.
5. **Eksport** apabila sudah kemas.
   ```bash
   python3 -m khat bina tajuk/tilawah-alquran.json -o hasil --versi hitam emas gelap kertas
   ```
   `hitam` dan `emas` lutsinar, `gelap` emas atas hitam, `kertas` dakwat atas kertas lama (PNG sahaja; yang lain ada SVG).
   Buka setiap PNG sebelum menghantarnya.
6. **Hantar sebagai draf.** Beritahu apa yang belum disahkan: ejaan, baris, dan bentuk huruf yang dilukis sendiri.
   Cadangkan khattat atau guru Jawi menyemak sebelum cetak rasmi. Jangan kata "100 peratus" atau "ikut kaedah penuh".

## Fail tajuk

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
- Tanda diletak ikut turutan. Letak titik dahulu, kemudian baris, ihmal, pengisi. Mesin menganjakkan tanda yang
  terlanggar huruf; anjakan besar atau tiada ruang disebut dalam laporan.
- Satu titik (lebar mata pena) lebih kurang 58 unit.

## Kaedah ringkas

| Perkara | Ukuran | Semak dengan |
|---|---|---|
| Alif | 7 hingga 9 titik; kita guna 8.6 | laporan `semak` |
| Dal | siku di tengah, 2 titik di atas dan 2 di bawah | mata |
| Bukaan lam-alif | 6 titik | mata |
| Alif ke lam | 2 hingga 3 titik | mata |
| Pena baris | satu pertiga pena huruf, semua sama condong | sudah tetap dalam kod |
| Tiang alif dan lam | terbahagi seimbang sepanjang baris | mata |

Sumber setiap ukuran, dan apa yang tiada sumber, ada dalam `rujukan/kaedah.md`. Baca sebelum mengubah bentuk huruf atau
apabila pengguna bertanya "betul ikut kaedah ka?".

## Kesilapan yang pernah ditegur

Semak semuanya sebelum hantar. Cerita dan cara baiki ada dalam `rujukan/pelajaran.md`.

- Mim nampak macam **fa**: kepala mim mesti rendah dan condong, tanpa leher.
- Dal terbaca **ra**: siku kena jelas, lengan bawah berhenti tajam.
- Titik ta tersepit sebelah **dal** huruf seterusnya: titik duduk atas hurufnya sendiri.
- Hiasan terlalu banyak: pengisi hanya untuk ruang yang memang kosong.
- Pena terlalu nipis dan alif terlalu pendek: kelihatan macam fon, bukan khat.
- Kumpulan masuk ke dalam mangkuk nun atau ta sebelumnya, lalu titik nun nampak milik huruf lain. Tolak dengan `dx`.

## Bahan rujukan pengguna

Kalau pengguna hantar contoh khat orang lain, ambil prinsipnya sahaja (tebal pena, kepadatan, tinggi alif). Jangan jiplak
bentuknya: karya bertanda tangan atau bertera air ada tuannya. Jangan simpan gambar itu dalam repo ini.
