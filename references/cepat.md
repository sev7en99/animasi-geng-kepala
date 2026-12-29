# Mesin cepat

Filmnya berupa scene three.js yang bisa dirender per detik (`render(t)`), jadi halaman web dan MP4 berasal dari sumber yang sama. Kamu menulis dua file, script mengurus sisanya:

| File | Isi |
|---|---|
| `naskah.json` | dialog, siapa yang ngomong, gaya suara, jeda, musik, efek |
| `cerita.js` | adegan, posisi pemain, kamera, benda, gestur per kata |

`mesin.js` (gerak, panggung, subtitle) dan `karakter.js` (45 karakter) biasanya nggak perlu disentuh.

## Persiapan

Butuh Python 3.10+, internet (three.js dan font diambil dari CDN), dan Chrome. Baca `pasang.md` saat pertama kali dipakai di sebuah komputer, atau kalau ada yang error. Rekam suara otomatis butuh GPU NVIDIA sekitar 8 GB dan unduhan belasan GB, jadi tanya user dulu sebelum memasangnya. Tanpa itu, user bisa rekam sendiri dan menaruh filenya di `suara/<id>.wav`.

## Alur kerja

`$SKILL` = folder skill ini. Semua perintah selain `baru.py` dijalankan dari folder proyek.

1. **Bikin proyek**: `python $SKILL/scripts/baru.py <folder>`. Isinya contoh film sekitar 20 detik (hasil jadinya: `assets/galeri/contoh-cepat.mp4`). Baca `naskah.json` dan `cerita.js`-nya, itu contoh format paling jelas.
2. **Tulis naskah.** Pilih pemain dari `references/karakter.md`. Format naskah ada di `references/naskah.md`.
3. **Kerjakan gambar duluan** tanpa nunggu suara: `python $SKILL/scripts/campur.py --kasar`. Ini mencetak waktu dan kunci tiap kata (`a1:kopinya`), yang dipakai buat gestur.
4. **Tulis adegan**: `references/adegan.md` (panggung, benda, kamera) dan `references/gestur.md` (37 gestur dan cara memasangnya).
5. **Lihat hasilnya**: `python $SKILL/scripts/gambar.py kontak lihat.jpg`, lalu buka gambarnya dan perhatikan sungguhan. Perbaiki sampai beres.
6. **Rekam suara**: `python $SKILL/scripts/suara.py`, lalu `python $SKILL/scripts/campur.py` tanpa `--kasar`. Baris bertanda KURANG JELAS direkam ulang dengan `--hanya <id> --ulang`.
7. **Periksa**: `python $SKILL/scripts/gambar.py cek`, lihat kontak lagi karena waktunya bergeser setelah ada suara, dan pakai `strip` di 2 atau 3 momen penting untuk lihat gerakannya.
8. **Render**: `python $SKILL/scripts/gambar.py video film.mp4`. Di GPU menengah, film 20 detik butuh belasan detik dan film 3 menit sekitar satu menit; tanpa GPU jauh lebih lama. Jalankan di latar belakang kalau filmnya panjang.

`index.html` di folder proyek adalah pemutar webnya. Karena memakai modul JS, buka lewat server lokal (`python -m http.server`), jangan klik dua kali.

## Yang bikin hasilnya bagus

Ini pelajaran dari revisi nyata, bukan teori:

- **Mayoritas seluruh badan.** Penonton bosan kalau semua adegan close up. Simpan close up untuk satu atau dua momen puncak, dan ganti-ganti sudut kamera tiap adegan.
- **Gestur nempel ke kata.** Tangan yang diam di satu pose lalu goyang bolak-balik kelihatan kaku. Kasih 2 sampai 4 gestur per kalimat di kata yang ditekan, dan jangan menggerakkan tangan pakai `S(t*8)`.
- **Yang nggak ngomong tetap main.** Kasih reaksi: ngangguk, kaget, noleh. Pemain yang mematung merusak adegan.
- **Suara jangan generik.** Tulis `gaya` sebagai arahan akting yang spesifik ("deadpan, slow, disappointed"), bukan cuma "sad". Suara tiap karakter dikunci sekali supaya konsisten.
- **Dialog pendek dan natural.** Bahasa ngobrol, satu ide per baris, 3 sampai 12 kata. Lelucon butuh jeda: naikkan `jeda` sebelum punchline dan matikan musiknya lewat `musik_diam`.
- **Pemain bervariasi.** Ada 45 karakter dengan sifat beda-beda, jangan selalu yang itu-itu saja. Desain mereka terkunci: jangan ubah bentuk atau warna khasnya kecuali diminta. Baju Ucup pakai `sarung`, `piyama`, atau `hoodie`.
- **Muka jangan ketutup** rambut orang lain, hati, bunga, atau subtitle. Ini kesalahan paling sering dan cuma kelihatan kalau gambarnya dibuka.
- **Fakta di video edukasi** harus dicek dari sumber tepercaya. Bedakan yang sudah pasti dari yang masih dugaan.

## Sebelum bilang selesai

Bilang jujur apa yang diperiksa. Kamu bisa mengukur kejelasan kata, volume, dan gerakan tangan, tapi nggak bisa mendengar aktingnya, jadi minta user menilai suara dan menyebut menit yang masih terasa aneh.

Jaga komputer user: script sudah jalan di prioritas rendah. Kalau komputer tetap berat, turunkan `--pekerja`. File besar (model suara) taruh di drive yang lega, jangan otomatis di drive sistem.
