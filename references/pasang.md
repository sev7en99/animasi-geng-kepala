# Pemasangan

Pakai lingkungan Python terpisah, taruh di drive yang lega. Di Windows aktifkan dengan `.venv\Scripts\activate`, di Mac/Linux `source .venv/bin/activate`.

## Wajib (sekitar 300 MB)

```
python -m venv .venv
python -m pip install numpy scipy soundfile imageio-ffmpeg playwright
```

Chrome yang sudah terpasang langsung dipakai. Kalau nggak ada: `python -m playwright install chromium`.

Cukup sampai sini untuk bikin gambar, render, dan pakai suara rekaman sendiri.

## Waktu kata otomatis (disarankan)

```
python -m pip install faster-whisper
```

Mengunduh model kecil sekitar 500 MB saat pertama dipakai, jalan juga di CPU. Tanpa ini, waktu tiap kata dikira-kira dari panjang katanya.

## Suara AI (opsional, besar)

Butuh GPU NVIDIA dengan VRAM sekitar 8 GB, ruang belasan GB, dan Python 3.10 sampai 3.12. **Sebutkan ukurannya dan minta izin user dulu.**

```
python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128
python -m pip install voxcpm faster-whisper
```

Model `openbmb/VoxCPM2` (sekitar 5 GB, lisensi Apache-2.0) terunduh otomatis. Supaya nggak masuk ke drive sistem, set `HF_HOME` ke folder di drive lain sebelum menjalankan `suara.py`.

Suara acuan di `assets/suara-kunci/` semuanya buatan AI, bukan rekaman orang. Jangan memakai skill ini untuk meniru suara orang sungguhan tanpa izinnya.

### Mesin studio

Modelnya terunduh sendiri ke `HF_HOME`. Kalau sudah punya foldernya, set `VOXCPM_MODEL` ke folder itu. Berkas kerja (take mentah, potongan render) ada di `_kerja/` di dalam proyek, jadi taruh proyeknya di drive yang lega: film 70 detik memakan sekitar 200 MB.

## Tanpa GPU

Rekam tiap baris sendiri (HP cukup), simpan sebagai `suara/a1.wav`, `suara/a2.wav`, dan seterusnya, lalu jalankan `campur.py`. Hening di awal dan akhir dipotong otomatis, volumenya disamakan.

## Kalau bermasalah

| Gejala | Penyebab |
|---|---|
| "Filmnya nggak kebuka" | internet mati atau jsDelivr diblokir |
| Render lambat sekali | Chrome memakai CPU, bukan GPU. Perbarui driver, tutup aplikasi berat, turunkan `--pekerja` ke 1 |
| `CERITA GAGAL DIMUAT` | salah ketik di `cerita.js`; pesannya menyebut adegan dan pilihan yang benar |
| Kehabisan VRAM saat rekam | tutup game atau aplikasi GPU lain, rekam sebagian lewat `--hanya` |
| Halaman web kosong | dibuka dengan klik dua kali. Pakai `python -m http.server` |
