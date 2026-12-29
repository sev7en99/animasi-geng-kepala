# Gestur

```js
gestur:{ rara:[
  [0,        'gantung','gantung'],                      // 0 = pose awal, langsung ada saat adegan mulai
  ['a2:nggak','rendah','rendah',{geleng:.6}],           // [kapan, tangan kiri, tangan kanan, badan, lama]
  ['a2:dua',  '',      'dua',   {sh:.02}, .36],
]}
```

- **Kapan**: `'baris:kata'`, `'baris:kata#2'`, `'baris'`, atau angka detik sejak adegan mulai. Tangan otomatis berangkat lebih awal supaya sampai tepat di katanya.
- **Kiri dan kanan dilihat dari penonton.** String kosong artinya tangan itu tetap di gestur sebelumnya.
- **Lama** gerak dalam detik, bawaan 0.4. Kaget 0.28 sampai 0.34, lembut atau sedih 0.5 sampai 0.7.
- Tanpa entri pertama `0`, pemain mulai dari gaya diamnya sendiri (Codet lipat tangan, Mila tangan saling genggam).

## Daftar gestur

| Kelompok | Nama |
|---|---|
| Diam | `gantung` lepas di samping, `pinggang`, `jalin` saling genggam di depan perut, `lipat` lipat tangan (pakai di dua sisi), `sikut` menopang siku tangan satunya, `paha` untuk yang duduk |
| Ngomong | `jelas` telapak ke atas, `bahu` angkat bahu, `lepas` sapuan keluar, `sajak` angkat puitis, `rendah` telapak ke bawah menenangkan |
| Nunjuk dan angka | `satu` telunjuk ke atas, `dua` dua jari, `empat` telapak penuh, `depan` nunjuk ke depan, `bawah`, `tengah` nunjuk ke tengah, `noel` colek orang di sebelah dua kali (jarak dua orang sekitar 1.05) |
| Perasaan | `dada` tangan di dada, `peluk`, `mohon` telapak ketemu, `pipi`, `mulut` nutup mulut, `tutup` nutup mata, `dahi` tepok jidat, `dagu` mikir, `garuk` garuk kepala |
| Semangat | `kepal`, `pompa` tinju ke atas, `sorak`, `jempol`, `lambai` (goyang sendiri), `cakar`, `corong` teriak |
| Nolak | `stop`, `tolak` (goyang sendiri) |
| Lain | `hirup` minum dari cangkir, `asal` balik ke benda yang dipegang (`lw`/`rw`) |

Gestur dua tangan yang sering dipakai: `sikut` + `dagu` (mikir), `sikut` + `mulut` (nahan ketawa), `pinggang` + `satu` (nasihat), `jalin` + `satu` (ragu).

## Badan

Nilai yang bertahan sampai entri berikutnya yang juga punya objek badan (yang nggak disebut balik ke 0):
`hx` nunduk (+) dagu naik (-), `hy` noleh kanan (+), `hz` miring kepala, `rx` condong depan, `rz` miring badan, `ws` geser tumpuan, `sh` bahu naik, `y` naik turun, `turn` putar badan; muka: `smile`, `lid`, `pop`, `brow`, `lx`, `ly`. Kisaran wajar 0.03 sampai 0.15.

Reaksi sekali jalan, skala 0.4 sampai 1.2: `angguk`, `geleng`, `kejut`, `tawa`, `napas`.

Napas, geser tumpuan, lirikan mata, dan anggukan mengikuti tekanan suara sudah jalan sendiri.

## Resep

- **Pendengar** cukup badan saja: `['a1:kata','','',{angguk:.7}]`.
- **Punchline**: tangan diam dulu, gerak kecil tepat di kata lucunya.
- **Kaget**: `{kejut:1}` dengan `rendah` di dua tangan, lama 0.3.
- **Kecewa**: `{napas:1}` lalu `gantung` dengan `{sh:-.04,hx:.1}`, lama 0.6.

Karakter tanpa tangan (`ocong`, `ayam`) cuma memakai bagian badan.
