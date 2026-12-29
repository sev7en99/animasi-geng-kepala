# Format naskah.json

```json
{
  "judul": "Janji Jam Dua",
  "bahasa": "id",
  "durasi": 60,
  "ekor": 2.4,
  "musik": [[0, "manis"], ["b1", "kocak"]],
  "musik_diam": [["a3", "a4:dikit"]],
  "hujan": [["c1", "akhir"]],
  "efek": [{"di": "a3:lima", "jenis": "buk", "keras": 0.8}],
  "suara": {"tono": {"deskripsi": "Old Javanese man, warm raspy voice", "contoh": "Kalimat 5 sampai 10 detik buat ngunci suaranya."}},
  "baris": [{"id": "a1", "siapa": "codet", "teks": "Neng, kopinya udah dingin.", "gaya": "deep bass man, slow", "jeda": 1.0}]
}
```

| Kunci | Arti |
|---|---|
| `durasi` | opsional. Kalau diisi, jeda diskalakan supaya pas. Kalau kosong, durasi ikut dialog. Patokan: 60 detik muat sekitar 18 sampai 22 baris pendek, 3 menit sekitar 60 baris |
| `ekor` | detik setelah kalimat terakhir, buat judul penutup |
| `suara` | cuma perlu untuk karakter yang belum punya suara bawaan, atau kalau mau suara lain. Tulis `deskripsi` dalam bahasa Inggris |

Isi satu baris: `id` (unik, huruf dan angka, misalnya `a1`), `siapa` (kunci karakter), `teks`, `gaya` (arahan akting, bahasa Inggris paling manjur), `jeda` (detik sebelum kalimat), `batin: true` (suara hati, mulut nggak gerak), `hening_maks` (jeda terlama di dalam kalimat, bawaan 0.3), `keras` (volume, bawaan 1).

**Penanda waktu** untuk `di`, `musik`, `musik_diam`, dan `hujan`: angka detik, `"a3"` (awal baris), `"a3:lima"` (saat kata itu diucapkan), `"a3:mau#2"` (kemunculan kedua), atau `"akhir"`. Kata ditulis huruf kecil tanpa tanda baca: "apa-apa" jadi `apaapa`.

**Musik**: `manis`, `kocak`, `sedih`, `tegang`, `tanpa`.
**Efek**: `ding`, `buk`, `detak`, `wus`, `plop`, `simbal`, `kaca`, `kilau`, `turun`, `naik`. Tambahan: `geser` (detik, bawaan -0.05), `keras`, `pan` (-1 sampai 1).

## Kejelasan suara

`suara.py` merekam 3 take per baris dan memilih yang paling jelas menurut pengenal suara. Semua take tersimpan di `suara/mentah/`; untuk menukar, salin yang diinginkan ke `suara/<id>.wav`. Kalau sebuah baris terus nggak jelas: pendekkan kalimat, ganti singkatan dengan ejaan pengucapannya, atau kurangi emosi ekstrem di `gaya`.
