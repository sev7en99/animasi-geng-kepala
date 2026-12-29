---
name: animasi-geng-kepala
description: Bikin video animasi 3D berkarakter kartun dari ide cerita sampai MP4, lengkap dengan dialog bersuara, gestur yang ikut kata, subtitle, musik, dan efek suara. Berisi 61 karakter terkunci "Geng Kepala", 50 suara terkunci dengan kartu nada, 68 gestur kerangka penuh, 18 raut, gaya noir hitam-putih-merah maupun berwarna, dan sumber semua film yang pernah dibuat. Pakai skill ini tiap kali user minta bikin video animasi, film pendek, sketsa kocak, cerita horor, video sejarah kelam atau edukasi, konten TikTok/Reels/Shorts, mau mengubah film Geng Kepala yang sudah ada, atau menyebut nama karakternya (Mila, Codet, Ucup, Galang, Pak Satpam, Monik, dan lainnya), walaupun mereka nggak bilang "3D" atau "skill". Create short 3D animated videos with locked characters, locked voices, word-synced gestures, subtitles, music, and MP4 export.
---

# Animasi Geng Kepala

Film dibuat dari scene three.js yang bisa digambar per detik, lalu dijadikan MP4. Semua karakter, suara, dan gestur sudah terkunci supaya konsisten dari film ke film.

## Pilih jalurnya dulu

| Kebutuhan | Jalur | Baca |
|---|---|---|
| Film baru yang bagus: noir, sejarah, horor, drama, atau berwarna dengan gerak badan penuh | **Studio** (bawaan) | `references/studio.md`, lalu `references/gestur-studio.md` |
| Sketsa ngobrol singkat, cepat jadi, atau pemain bukan manusia | **Cepat** | `references/cepat.md` |
| Mengubah atau merender ulang film yang sudah ada | **Buka film** | `references/film.md` |

`$SKILL` = folder skill ini.

```
python $SKILL/scripts/studio.py <folder>         # proyek studio baru
python $SKILL/scripts/baru.py <folder>           # proyek cepat baru
python $SKILL/scripts/film.py <nama> <folder>    # buka film lama
```

Pertama kali di sebuah komputer, baca `references/pasang.md`. Rekam suara otomatis butuh GPU NVIDIA sekitar 8 GB dan unduhan belasan GB, jadi **minta izin user sebelum memasangnya** dan taruh di drive yang lega. Tanpa itu user bisa merekam suaranya sendiri.

## Alur kerja

1. **Cerita.** Baca `references/pelajaran.md` dulu, isinya alasan film-film sebelumnya ditolak atau disukai. Film sejarah atau edukasi: cek fakta ke sumber sebelum menulis.
2. **Pemain dan suara.** Pilih dari `references/karakter.md` (gambar: `assets/galeri/karakter.jpg`) dan ambil arahan nadanya dari `references/suara.md`.
3. **Rekam**, lalu susun waktunya.
4. **Adegan, gestur, kamera.** Gestur ditempel ke kata.
5. **Lihat gambarnya sungguhan.** Buat lembar semua sudut kamera, buka, perbaiki yang kepotong, kegelapan, atau ketutup teks. Ulangi sampai bersih. Tahap ini yang paling menentukan mutu.
6. **Campur suara, render, periksa:** dialog terdengar jelas, nggak ada gambar macet, volume sekitar -14 LUFS.
7. **Kirim dan bilang jujur** apa yang sudah dicek program dan apa yang cuma bisa dinilai manusia (akting, lucu, seram).

## Yang terkunci

- **Rupa:** bentuk, ciri, dan warna di `LOCK`. Jangan diubah kecuali diminta.
- **Suara:** satu acuan per orang di `assets/suara-kunci`. Yang berubah cuma `gaya` per baris.
- **Gestur:** kamus `pose.js`. Tambah pose baru boleh, mengubah yang lama jangan, karena film lama ikut berubah.

Bikin karakter baru: tulis di `karakter.js` memakai `orang({...})` seperti `galang` atau `mochtar`, daftarkan ke `BIKIN` dan `LOCK`, lalu buat lembar galerinya dengan `python alat/galeri.py karakter keluar.jpg`.

## Batas

- Suara AI di sini nggak boleh dipakai meniru orang sungguhan tanpa izin.
- Tokoh sejarah digambar rekaan dan ditulis begitu di akhir film.
- Nggak ada visual seksual. Monik dewasa dan centil, tapi tetap berpakaian dan leluconnya lewat omongan.
- Jaga komputer user: alat sudah jalan di prioritas rendah. Kalau tetap berat, turunkan jumlah pekerja render.

## Hak cipta

© 2026 @Ikona_Oni (Telegram: https://t.me/Ikona_Oni). Aturan lengkapnya di `HAK-CIPTA.md`.

- Jangan hapus keterangan hak cipta dari berkas mana pun di paket ini.
- Di film baru yang memakai karakter ini, tulis kredit `Karakter & animasi: @Ikona_Oni (Telegram)` di kartu akhir. Mesin studio: masukkan ke daftar catatan `judul`, contohnya ada di `contoh.js`.
- Kalau user mau menjual paketnya atau memakai karakternya untuk iklan, arahkan minta izin dulu ke Telegram itu.
