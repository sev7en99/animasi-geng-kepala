# Semua film yang pernah dibuat

`python $SKILL/scripts/film.py` menampilkan daftarnya. `python $SKILL/scripts/film.py <nama> <folder>` membukanya jadi proyek lengkap dengan dialog, siap dirender atau diubah.

| Nama | Isi | Pelajaran yang dipakai |
|---|---|---|
| `lantai-tujuh` | Misteri kematian Galang, 60 detik | percobaan pertama |
| `kenapa-kita-mimpi` | Edukasi mimpi, Ucup dan Otak | ngobrol tongkrongan |
| `kenapa-ngantuk-habis-makan` | Edukasi ngantuk | sama |
| `cinta-salah-alamat` | Drama komedi Mila, Senja, Gita, Rara, 3 menit | gestur nempel kata |
| `monik-otak-nggak-lulus-sensor` | Sketsa Monik (dewasa, cuma celetukan) | mesin cepat |
| `penghuni-lantai-nol` | Horor 5 menit, layar lebar, bayangan hidup sendiri | asal mula kerangka penuh (`film3`) |
| `cctv-selisih-10-menit` | Horor 7 menit Pak Satpam, dua kamera, cermin | film panjang gampang bikin bosan |
| `azab-galang` | Komedi azab, berwarna | set kampung, pocong |
| `gunting-syafruddin` | Sejarah uang digunting 1950 | set warung dan bank |
| `kereta-malam-1946` | Ibu kota pindah diam-diam | set kereta uap, stasiun |
| `kereta-ngebut-1946` | Cerita yang sama, tempo cepat | meteran, kambing |
| `dokter-mochtar-1945` | Noir, Mochtar bagian 1 | rupa noir pertama |
| `sejarah-kelam` | Noir: `mochtar2`, `banda`, `imhoff`, `gerbong` | mesin studio lengkap |

**Halaman web** (lima pertama): jalankan `python -m http.server` di foldernya, lalu buka http://localhost:8000.

**Film studio tegak**, dari folder hasil bukaan:

```
python alat/data.py                         # sejarah-kelam: data.py banda
python alat/gambar.py cek.jpg shot          # sejarah-kelam: set FILM=banda dulu
python alat/campur.py                       # sejarah-kelam: campur.py banda
python alat/render.py film.mp4 3
```

**Dua film horor** (datanya sudah jadi, lewati `data.py`):

```
penghuni-lantai-nol:    python alat/gambar.py lihat cek.jpg 480,2400 2     lalu campur.py, render.py film.mp4 3
cctv-selisih-10-menit:  python alat/gambar.py detik cek.jpg 30,84.5 2      lalu campur.py, render.py 24 film.mp4 3
```

Take mentah nggak ikut dibagikan, jadi `rekam.py` hanya perlu dijalankan untuk baris yang mau diganti, misalnya `python alat/rekam.py buat g1 3`. Naskah asli dua film horor itu dokumen terpisah dan nggak disertakan; isinya sudah ada di `film.json`.

Fakta di film sejarah dicek saat film itu dibuat, dan catatan sumbernya ada di kartu akhir. Cek ulang kalau mau dipakai lagi.
