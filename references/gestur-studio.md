# Gestur mesin studio

Gambar semuanya: `assets/galeri/gestur.jpg` (68 pose tangan) dan `assets/galeri/raut.jpg` (18 raut). Datanya di `film/pose.js`. Mesin cepat memakai daftar lain, lihat `gestur.md`.

## Pose tangan

Tiap pose berlaku untuk tangan kiri dan kanan, dicermin otomatis. `L` = tangan kiri si tokoh (kanan layar kalau dia menghadap kamera), `R` = tangan kanannya.

| Kelompok | Pose |
|---|---|
| Diam | `gantung` `titip` `saku` `pinggang` `punggung` `belakang` `siap` `diri` `ikat` (diborgol di belakang) |
| Ngomong | `jelas` `sodor` `persil` `ajak` `tenang` `nasihat` `tantang` `ayo` |
| Nunjuk, angka | `tunjuk` `tunjukAtas` `tunjukJ` (jauh) `hitung` `jempol` `ssst` |
| Perasaan | `dada` `dadaKanan` `pipi` `pegangPipi` `mangap` `mulutT` `hidung` `tengkuk` `telinga` `perut` `sakit` `doa` `gigit` `lap` |
| Semangat | `sorak` `angkat` `kepalKe` `tepuk` `lariT` |
| Kerja, pegang benda | `jinjing` `pegangGelas` `kopi` `mikr` `telepon` `tabung` `meja` `tulis` `tuas` `pisauTurun` `pisauAngkat` `pisauTinggi` `pedang` |
| Tegang | `gedor` `siapG` (ancang-ancang gedor) `ketuk` `dorong` `sambar` `jeruji` `endap` `kaku` `tadah` (nadah air) |
| Lain | `panggil` `panggil2` `lihatTapak` `lutut` |

Gestur bolak-balik dibuat dari dua pose bergantian: `siapG` lalu `gedor`, `panggil` lalu `panggil2`, `angkat` lalu `sorak`.

**Titik bebas** kalau harus kena benda: `k.k('L',t,{w:[x,y,z],f:[arah jari],n:[arah telapak],b:'pegang',k:[arah siku]},{d:.35})`. `w` boleh fungsi `t=>[x,y,z]`. Bentuk jari `b`: `santai rata buka kepal genggam pegang tunjuk dua jempol lentik paha`.

## Raut

`emo(k, detik, 'nama')`: `biasa`, `ejek`, `ketawa`, `kaget`, `marah`, `tegas`, `takut`, `datar`, `sombong`, `lemes`, `bingung`, `khidmat`, `serius`, `ngeri`, `sedih`, `harap`, `datar_komedi`, `bingung_komedi`.
Isinya `[senyum, alis (+ sedih, - marah), alis naik, kelopak turun, mata melotot]`. Bisa diutak-atik sendiri lewat saluran `senyum alis alisNaik kelopak melotot`.

## Saluran badan

| Saluran | Isi | Contoh wajar |
|---|---|---|
| `lihat` | titik dunia yang dilihat. Mata duluan, kepala nyusul, dada terakhir | `[0,1.4,4]` = ke kamera |
| `kepala` | `[nunduk, noleh, miring]` | geleng: `.2`, `-.2`, `0` tiap .25 detik |
| `nod` | nunduk sesaat | `.06` sampai `.2` |
| `punggung` | `[condong depan, puntir, miring]` | kaget `[-.12,0,0]`, lemas `[.16,0,0]` |
| `bahu` | bahu naik | takut `.08` |
| `berat` | tumpuan ke satu kaki | `-1` sampai `1` |
| `duduk` | `[x, tinggi panggul, z]` | lihat film `penghuni-lantai-nol` |

`k.jalan(mulai,[x,z],[x2,z2],arahAkhir,{T:.46})` buat jalan (T = detik per langkah: santai .5, buru-buru .36, lari .30). `k.rute(...)` buat jalan berbelok.

## Aturan gerak natural

Ini hasil revisi berkali-kali, jadi ikuti:

1. **Tempel ke kata.** `w('c2',3)` = saat kata keempat baris c2. Mulai geraknya .1 detik lebih awal.
2. **Reaksi berurutan:** mata, kepala, badan, baru tangan. Selisih .05 sampai .15 detik.
3. **Jangan goyang sinus.** Tangan bergetar `S(t*8)` kelihatan robot. Pakai pose yang berganti.
4. **Kaki penumpu lurus, badan mengalir.** Sudah diurus `lakon.js`; jangan memindah badan tanpa `jalan`.
5. **Benda harus digenggam.** Ambil posisi tangan dari `PM.C.g.bagian.A[1].h`, jangan ditaruh melayang di dekatnya.
6. **Yang diam tetap main:** napas otomatis, tapi kasih lirikan dan reaksi.
7. **Cek gerak dari rangkaian gambar rapat** (tiap .07 detik), bukan dari satu gambar diam.
