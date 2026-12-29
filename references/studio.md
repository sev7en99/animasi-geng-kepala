# Mesin studio

Kerangka tubuh penuh, gerak pegas, 60 fps, dua rupa: **noir** (hitam-putih pekat, cuma benda berbahan `MERAH` yang merah) dan **warna**. Dipakai di film-film terbaru.

## Alur

```
python $SKILL/scripts/studio.py <folder>          # proyek baru, isinya film contoh 16 detik
cd <folder>
python alat/rekam.py buat - 3                     # rekam semua baris, 3 take (butuh GPU). Satu baris: rekam.py buat contoh-c1 3
python alat/data.py contoh                        # waktu kata, gerak bibir
FILM=contoh python alat/gambar.py cek.jpg shot:.2/.75 8 240     # lihat semua sudut kamera
FILM=contoh python alat/gambar.py cek.jpg 5.7,10.5 2 500        # detik tertentu
python alat/campur.py contoh                      # musik, bunyi, dialog
FILM=contoh python alat/render.py contoh.mp4 3    # angka terakhir = jumlah pekerja
```

PowerShell: tulis `$env:FILM="contoh"` di baris sendiri. `gambar.py` harus jalan sebelum `campur.py`, karena dia yang menyimpan waktu film. Setelah mengubah adegan, hapus potongan lama di `_kerja/bagian/<id>` sebelum render ulang.

Tanpa GPU: taruh rekaman sendiri di `_kerja/mentah/<film>-<baris>_0.wav`, lalu `python alat/rekam.py cek` (pengenal suaranya jalan di CPU).

## Berkas yang ditulis

| Berkas | Isi |
|---|---|
| `alat/naskah.py` | `FILM["id"]`: baris dialog, siapa, jeda, gaya, ucapan, teks layar. `KUNCI`: huruf ke berkas suara |
| `film/<id>.js` | adegan: waktu, set, lakon, kamera, tulisan. Salin dari `contoh.js` |
| `film/bunyi-<id>.py` | musik dan bunyi khusus film itu |
| `alat/cepat.json` | opsional, `{"id":{"n1":1.1}}` mempercepat baris |

## Isi `film/<id>.js`

`export const warna=true` untuk film berwarna. `adegan(A)` mengembalikan:

- `bab`: daftar babak `{n,t0,t1,Z,buat}`. `Z` = scene, `buat()` = pemain babak itu. Tambahan: `induk` (pemain nempel ke benda miring, misalnya kapal), `letak(q,t)` (geser atau perkecil pemain), `suara:{X:'S'}` (bibir X ikut suara S).
- `K`: kamera `[mulai, t=>pk(t,mulai,[posisi,lihat],[posisi akhir,lihat akhir],lensa,lama)]`.
- `dunia(t,n,Z,B,ked)`: gerak benda dan lampu tiap gambar. `ked` = kedip lampu halus.
- `atas(t,n)`: tulisan di layar, `ketik(...)` mesin tik dan `angka(...)` angka besar.
- `goyang:[[detik,kuat,redam]]`, `potong:[detik]` (gelap sebelum ganti babak), `tebal:[kata]` (kata merah di teks), `judul:[baris1,baris2,[catatan kecil]]`, `tJud`, `LAMA`, `WAKTU` (dibaca `campur.py`).

Bahan dari `A`: `Scn lampu berkas debu langit cakram laut hujan kaca lapuk papanT M G1 MERAH add grp rbox cyl ball`. Orang banyak: `cetak(Z,[[huruf,pose]],[[x,z,arah,jenis]])` mencetak satu pose jadi puluhan orang dengan ringan. Prajurit siluet: `siluet('X')`.

Benda jadi di `benda.js`: `kapal sekoci layar gerbong lok rel kelapa timbangan pulauMini kotaMini pala lentera api`.

## Bunyi

Suasana: `dron(mulai,akhir,(nada MIDI),keras)` `jangkrik` `anginS` `ombakS` `hujanS` `apiS` `relS`. Tegang: `jantung` `riser` `bum` `gesekT`. Melodi: `P(detik,nada)` piano, `lagu(detik,(nada...),jarak)`, `sinen` gesek panjang. Kejadian: `ketuk() dering() banting(w) gesekPintu(w) pisau(w) tebas(w) gores(w) sirene(a,b) terompet(w) ledak() langkahK(a,b) ketikan(teks,w)`. Yang berkurung kosong dipasang dengan `t(sfx,detik,gema(ketuk()),keras,kiri_kanan)`.

## Kamera di layar tegak

- Lebar gambar cuma 0,56 kali tingginya. Dua orang butuh jarak 5 sampai 6, satu orang seluruh badan 6 sampai 7, dekat 3 sampai 4.
- Kapal dan kereta butuh 20 sampai 29. Putar kapalnya serong supaya muat.
- Taruh pemain di dua pertiga tengah. Teks ada di tinggi 1540 dari 1920.
- Mayoritas seluruh badan. Close up cuma untuk puncak.
