# Menulis adegan (cerita.js)

```js
export default ({S,mix,ease,back,wob,jalan})=>({
  warna:{mila:'#ecd9ff'},            // warna subtitle, opsional
  adegan:[{
    id:'buka', mulai:0, panggung:'kafe',
    pemain:{ mila:{at:[-.4,0,.1],turn:.3,muka:{smile:.5}} },
    properti:{pink:.5},
    kamera:[[.7,1.7,5.2],[.3,1.5,4.5],[0,1.2,0],[0,1.2,0],.01],
    gestur:{},
    judul:[{teks:'JUDUL',jeda:.2,ukuran:64,latar:'#ff4f8a',warna:'#fff',y:170}],
    hentak:true, sapu:true
  }]
})
```

- **mulai**: `0` untuk adegan pertama, lalu `'a2'` (sedikit sebelum baris itu), `['a4',-.35]` (geser detik), atau `'akhir'`. Adegan berlanjut sampai adegan berikutnya. Ganti adegan kira-kira tiap 1 sampai 2 baris.
- **pemain** dan **properti** boleh berupa fungsi `({t,e,k,sejak})=>...`. `e` = detik sejak adegan mulai, `k` = 0 sampai 1 sepanjang adegan, `sejak('b2')` = detik sejak baris itu. Kalau seluruh `pemain` berupa fungsi, isi juga `pemain:['mila','senja']` di tingkat atas untuk nama yang nggak muncul di adegan lain.
- **hentak** kilat kecil untuk kejutan, **sapu** transisi pindah tempat, **goyang** getaran kamera (bawaan .0015, panik .008).

## Pemain

`at:[x,y,z]` kaki di lantai (`y:0`). `turn` putar badan: `+` ke kanan layar, `-` ke kiri; dua orang yang ngobrol sekitar `.3` dan `-.3`. Jarak minimal dua orang .8. Tinggi orang dewasa sekitar 1.8, kepalanya besar (jari-jari .4), jadi yang di depan gampang menutupi yang di belakang.

`muka`: `smile` (-1 sampai 1), `lid` kelopak turun (0 sampai 1), `pop` mata melotot, `brow` (+ sedih, - marah), `lift` alis naik, `cock` satu alis, `lx`/`ly` lirikan (+ kanan, + atas). Lirikan harus ke lawan bicara.

**Duduk**: `duduk:true`, di bangku `luar` pakai `at:[-.46,0,-.02]` dan `[.46,0,-.02]`.

**Pegang benda**: `lw` atau `rw` = titik dunia yang digenggam tangan kiri atau kanan (dari penonton), plus `lb:'kepal'` atau `rb:'kepal'`. Benda ditaruh di koordinat yang sama lewat `properti`. Gestur tangan itu dikosongkan (`''`) supaya tetap memegang. Jangkauan lengan sekitar .5 dari bahu (x ±.17, y .97); kalau `cek` melaporkan lengan kepanjangan, dekatkan orangnya.

**Jalan**: pakai angka jarak yang sama untuk posisi dan langkah supaya kaki nggak meluncur.

```js
codet:({e})=>{const x=mix(1.6,.48,ease(e*.95));return{at:[x,0,0],turn:mix(-1.1,-.35,ease((e-.7)*3)),...jalan(-x,e<1.02,.34)}}
```

## Panggung dan benda

Posisi benda `[x,y,z,rx,ry,rz]`. `hati:{at:[0,1.1,-.6],r:.6,h:1.1,s:.15}` ada di semua panggung.

| Panggung | Properti |
|---|---|
| `kafe` | `surat`, `buku`, `bunga`, `menu`, `pink` (0-1), `sedih` (0-1, lampu redup), `utuh`+`us` hati besar, `pecah`+`pp` hati pecah (0-1) |
| `game` | `stik`, `bunga`+`bz`, `lembut` (lampu romantis), `tanpaMeja` |
| `pintu` | `bekal`, `bunga`+`bz`, `pesta` (detik konfeti jalan, 0 sampai 2) |
| `luar` | bangku hujan: `hujan` (0-1), `surat`, `buku`, `payung`, `hangat` (0-1), `satu`+`sp` hati besar |

Di panggung `game` ada meja di z .55, jadi kaki pemain ketutup dan tangannya harus di atas y .8.

**Panggung baru**: isi `panggung:A=>({...})` di tingkat atas cerita. Kembalikan scene dan fungsi `U` untuk memperbarui propertinya:

```js
panggung:({scene,add,T,mat,spot,rbox,PI})=>{const s=scene('#8fd0ff','#ffe6b0',.45),f=add(s,new T.PlaneGeometry(14,10),mat(0x7ac074,.8));f.rotation.x=-PI/2;
  spot(s,0xfff0d0,18,[2,4,3.6],[0,1,0]);s.add(new T.HemisphereLight(0xffffff,0x88aa66,.7));
  const kotak=add(s,rbox(.5,.4,.4),mat(0xd8344f,.5));
  return{taman:s,tamanU:(t,o)=>{kotak.visible=!!o.kotak;if(o.kotak)kotak.position.set(...o.kotak)}}}
```

Alat lain: `ball cap cyl grp tex glow point sign cloud surat bunga buku cangkir jendela lampu hatiT back wob ns`.

## Kamera

`[posisi awal, posisi akhir, titik lihat awal, titik lihat akhir, miring]`. Gerak halus sepanjang adegan.

| Ukuran | z kamera | Titik lihat |
|---|---|---|
| Seluruh badan 2-3 orang | 4.3 - 5.5 | `[0,1.2,0]` |
| Seluruh badan 1 orang | 3.5 - 4.4 | `[0,1.15,0]` |
| Close up (jarang) | 1.6 - 2.4 | `[0,1.36,0]` |

Ganti x antara -1 dan 1, y antara 1.0 dan 1.9, miring -.03 sampai .03. Subtitle ada di sekitar 79% tinggi layar, jadi muka harus di atasnya.

## Periksa di kontak

Muka ketutup? Benda melayang jauh dari tangan? Tangan nembus badan? Kepala kepotong? Dua adegan berurutan sudutnya sama? Subtitle nutup muka?
