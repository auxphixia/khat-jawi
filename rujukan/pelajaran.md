# Pelajaran daripada teguran

Setiap satu datang daripada teguran sebenar semasa tajuk asas dibina.

| Teguran | Punca | Cara baiki | Di mana |
|---|---|---|---|
| "Masih tak natural" | Fon yang disusun semula | Lukis goresan pena sendiri | `pena.py`, `huruf.py` |
| "Tak nampak seni khat thuluth" | Pena nipis, huruf renggang, tanda banyak | Pena lebih tebal, huruf rapat, tanda sikit | `PEN`, `gap` |
| "Mim tu macam fa" | Kepala bulat, tinggi, berleher | Gelung rendah dan condong, bucu tajam di kanan | `huruf.mim` |
| Dal terbaca ra | Lengan atas pendek, siku lembut | Siku di tengah, lengan bawah berhenti tajam | `huruf.dal` |
| "Apa sebelah dal tu" | Dua titik ta tersepit di sebelah dal | Dal keluar dari mangkuk ta, titik atas ta | `dx` pada dal |
| Terlalu banyak pengisi | Semua ruang diisi | Buang dahulu, tambah hanya di ruang besar | `tanda` |
| Alif dan lam nampak satu batang | Jarak 0.2 titik | 2 hingga 3 titik | `dx` pada `alqur` |
| Pena nipis, nampak kurus | `PEN` 1.3, alif pendek | `PEN` 1.51 dan `TAMBAH` 104 | `susun.py` |
| Waw hujung nampak macam qaf | Mangkuk tertutup sebelah dua titik ta | Ekor pendek terbuka, `v: 2` | `huruf.wau` |
| Lahad Datu salah eja | لحد داتو | **لاهد داتو**, pembetulan pemilik | `teks` |

## Yang ditemui semasa menguji teks lain

| Masalah | Cara baiki |
|---|---|
| Alif dan lam pada *ال* nampak satu batang | Jarak khas antara batang tegak, `TEGAK` |
| Alif selepas kaf melanggar lengan kaf (كا) | Sambungan dipanjangkan sampai batang bebas |
| Alif tegak lafaz Allah duduk di sebelah kanan lam | Baris selepas syaddah sentiasa duduk di atas syaddah itu |
| Dua perkataan nampak bercantum selepas alif | `KATA` dibesarkan |
| Titik jim tersepit bila huruf bertindan (ججج) | Titik diletak di dalam mangkuk |
| Mim tengah tergantung macam kotak di bawah garis | Gelung condong yang duduk pada garis, `mim_m` |
| Ra tunggal selepas waw nampak macam mim | Kepala tirus, ekor lurus tanpa cangkuk, `ra_t` |
| Pengisi bertompok di sebelah kanan | Satu pengisi bagi setiap bahagian baris |

## Yang ditemui semasa menguji gubahan kedua

*Tilawah Al-Quran Lahad Datu* (`tajuk/tilawah-alquran-lahad-datu.json`) digubah dengan `baharu`. Rangka pertama meletak
lam-alif *Lahad* di dalam mangkuk nun *Al-Quran*. Titik nun teranjak ke bawah lam-alif dan `semak` menandakannya "lihat dengan
mata". Pembetulannya `dx: -258` pada `la`. Setiap gubahan baharu akan ada kes begini, jadi langkah melihat gambar tidak
boleh dilangkau.

## Beritahu pengguna dengan jujur

Pengguna pernah bertanya sama ada hasilnya 100 peratus. Jawapan yang betul: belum. Mesin boleh mengukur jarak, tinggi alif dan
liputan dakwat, tetapi hanya khattat boleh mengesahkan bentuk huruf, dan guru Jawi mengesahkan ejaan serta baris.
