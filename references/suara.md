# Kartu suara (terkunci)

Setiap pemain punya satu rekaman acuan di `assets/suara-kunci/<nama>.ogg`. Rekaman itu yang bikin suaranya sama dari film ke film. **Jangan ganti acuannya**; yang boleh berubah cuma `gaya` (arahan akting) per baris.

## Cara menulis nada

- Tulis `gaya` dalam bahasa Inggris, 3 sampai 6 kata sifat, urut dari **warna suara**, **kecepatan**, lalu **emosi**: `deep raspy whisper, slow, ominous`.
- Tiap baris boleh beda emosi walau orangnya sama. Satu gaya untuk semua baris bikin suaranya kedengeran generik.
- Tanda baca itu jeda. `Ini bukan penyakit. Ini, racun.` punya jeda sebelum kata terakhir.
- Tulis angka dan tahun sebagai kata di kolom ucapan (`sembilan belas empat puluh lima`), angkanya di teks layar.
- Kata yang salah diucapkan: ubah ejaannya di kolom ucapan saja (`toél`, `Syafrudin`).
- Rekam 3 sampai 5 take, alatnya memilih yang paling jelas dan nadanya paling dekat ke acuan.
- Kalau narator kelambatan, percepat di `alat/cepat.json` (1.05 sampai 1.15), jangan direkam ulang dengan "fast".

## Resep nada yang terbukti

| Suasana | Narator | Gaya |
|---|---|---|
| Sejarah kelam, kriminal | `narator-kelam` | `deep raspy whisper, slow, ominous, chilling` untuk pembuka; `deep raspy, low, sorrowful, heavy` untuk korban; `deep raspy, bitter, angry underneath` untuk ketidakadilan |
| Azab, komedi mistis | `narator-azab` | `deep, ominous, theatrical, slow` |
| Penyiar, sejarah ringan | `wira` | `radio announcer, deep, dramatic, storytelling` |

Semua suara buatan AI (VoxCPM2), bukan rekaman orang. Jangan dipakai untuk meniru orang sungguhan.
Tara tunawicara, jadi sengaja nggak punya suara: dia ngomong lewat gestur.

## Kartu per suara

### Arga (`arga`)
- **Suara dasar:** Energetic young Indonesian male athlete, confident, playful, competitive, shouting a challenge
- **Nada tengah:** sekitar 120 Hz

### Bu Asih (`asih`)
- **Suara dasar:** Kind gentle Indonesian woman in her thirties, warm, soft, caring, smiling voice
- **Nada tengah:** sekitar 213 Hz
- **Arahan akting yang pernah dipakai:**
  - `panicked whisper, desperate` → "Telan! Telan!"

### Bos Ayam (`ayam`)
- **Suara dasar:** Middle aged Indonesian boss, deep gruff pompous cartoon voice, booming, grumpy, strict, over the top comedy
- **Nada tengah:** sekitar 260 Hz

### Bayu (`bayu`)
- **Suara dasar:** Very calm Indonesian man, slow, deep, soothing meditation guide voice, dry humor
- **Nada tengah:** sekitar 151 Hz
- **Arahan akting yang pernah dipakai:**
  - `sudden loud sneeze, explosive` → "Haaa, hatsyi!"
  - `very calm man, deadpan, slow` → "Nggak dingin, kok."
  - `very calm man, deadpan` → "Iya, sering."
  - `very calm man, deadpan, honest, slow` → "Piring di rumah belum dicuci tiga hari."
  - `very calm man, warm, gentle smile` → "Kamu lucu. Besok aku lamar, ya?"
  - `very calm man, deadpan, content` → "Ibuku udah di jalan."

### Bocil (`bocil`)
- **Suara dasar:** Little Indonesian boy, six years old, high childish voice, bratty, yelling excitedly
- **Nada tengah:** sekitar 278 Hz
- **Arahan akting yang pernah dipakai:**
  - `worried little boy` → "Duitku cuma dua perak. Digunting juga?"
  - `overjoyed little boy, shouting` → "Yes! Untung aku miskin!"

### Codet (`codet`)
- **Suara dasar:** Rough Indonesian parking thug, gravelly threatening shout, then suddenly polite and small, comedy
- **Nada tengah:** sekitar 114 Hz
- **Arahan akting yang pernah dipakai:**
  - `tough man, urgent, hushed command` → "Lampu mati! Jendela tutup!"
  - `tough man, panicked, angry` → "Jangan! Nanti apinya kelihatan!"
  - `tough man, panicked, yelling angrily` → "Matiin!"
  - `tough man, shouting orders urgently` → "Semua kru, ke sekoci!"
  - `tough man, calling out loudly from a distance` → "Ada orang Belanda?"
  - `deep bass man, curious, polite, slow` → "Neng, itu buku apaan?"
  - `deep bass man, impressed, sincere, naive` → "Wah, rajin. Risetnya kapan?"

### Saudagar VOC (rekaan) (`coen`)
- **Suara dasar:** a cold, arrogant, aristocratic middle-aged man, low calm menacing voice, speaking slowly
- **Nada tengah:** sekitar 152 Hz
- **Arahan akting yang pernah dipakai:**
  - `cold, calm, menacing, cruel, slow` → "Kalau begitu, kosongkan pulaunya."

### Coki Kecoa (`coki`)
- **Suara dasar:** Tiny suave cockroach cartoon character, squeaky but overly cool and smooth, cocky, comedic
- **Nada tengah:** sekitar 167 Hz

### Dimas (`dimas`)
- **Suara dasar:** Exhausted Indonesian office worker man, flat tired voice, sighing, sarcastic, burned out, comedic
- **Nada tengah:** sekitar 133 Hz
- **Arahan akting yang pernah dipakai:**
  - `tired office clerk, flat, polite` → "Separuhnya lagi, dipinjam negara, Nek."
  - `tired office clerk, low voice, clear, slow, awkward` → "Puluhan tahun lagi."
  - `terrified, panicking, crying, out of breath, voice shaking` → "Tolong! Badan mereka, kaku semua!"
  - `terrified, screaming, desperate, pounding on door` → "Buka pintunya! Airnya masuk!"
  - `exhausted, weak, hopeful, pleading` → "Nggak ada. Tolong, kami orang Jerman."
  - `desperate, hoarse, weak shouting, pounding on wall, thirsty` → "Air! Tolong, minta air!"

### Emosi (`emosi`)
- **Suara dasar:** Hysterical tiny cartoon character, very high pitched squeaky voice, screaming in total panic, comedic
- **Nada tengah:** sekitar 320 Hz

### Engkong (`engkong`)
- **Suara dasar:** Very old Indonesian grandfather, frail shaky creaky voice, warm, slow storytelling, chuckling, comedic
- **Nada tengah:** sekitar 174 Hz
- **Arahan akting yang pernah dipakai:**
  - `old man, slow serious warning` → "Lang. Jaga mulut. Nanti kena azab."
  - `old man, calm, deadpan` → "Nah. Itu azabnya."
  - `old man, calm, deadpan, tired` → "Tanahnya juga males dengerin."
  - `old man, calm, deadpan, dismissive` → "Halah. Tahun lima puluh, sekampung digunting semua."
  - `old man, wise, warning` → "Kalau sekarang, jangan ditiru. Ngerusak rupiah, ada pasalnya."
  - `old man, calm, deadpan, amused` → "Pindah diam-diam? Halah. Ibu kota kita juga pernah."
  - `old man, wise, teaching` → "Jadi, rahasianya tiga. Gelap. Pelan. Jangan berisik."

### Galang (`galang`)
- **Suara dasar:** Adult Indonesian man, age thirty, low chesty baritone voice, swaggering cocky street comedian, loud, slightly hoarse and raspy, mocking
- **Nada tengah:** sekitar 182 Hz
- **Arahan akting yang pernah dipakai:**
  - `shouting mockingly, cackling` → "Bu Tuti! Itu alis, apa jembatan layang?!"
  - `teasing loudly, laughing` → "Pak RT! Udah sembilan bulan tuh, kapan lahiran?!"
  - `arrogant, challenging the sky, shouting` → "Azab? Mana azabnya?! Suruh sini, gue bacotin sekalian!"
  - `weak, dazed, croaking, slow` → "Yah... beneran dateng."
  - `complaining loudly, annoyed` → "Woi! Ini kain kafan, atau taplak warteg?!"
  - `mocking, disgusted, loud` → "Ujang! Napas lu, bau got! Mundur!"
  - `scoffing, cocky, fast` → "Halah! Azab kok tali pramuka!"

### Gigi (`gigi`)
- **Suara dasar:** Fussy diva cartoon character, bright crisp high voice, dramatic, disgusted, comedic
- **Nada tengah:** sekitar 271 Hz

### Gita (`gita`)
- **Suara dasar:** Teenage Indonesian girl gamer, raging, fast, high energy, shouting at teammates, frustrated
- **Nada tengah:** sekitar 239 Hz

### Bang Jago (`jago`)
- **Suara dasar:** Big tough Indonesian street thug, very deep gravelly intimidating voice, then suddenly terrified, comedy
- **Nada tengah:** sekitar 208 Hz

### Jantung (`jantung`)
- **Suara dasar:** Hopeless romantic cartoon character, dreamy, breathless, giddy, high energy, swooning, squealing
- **Nada tengah:** sekitar 302 Hz

### Kang Bakso (`kang`)
- **Suara dasar:** Indonesian street food seller man, loud singsong calling voice, warm, raspy, cheerful
- **Nada tengah:** sekitar 216 Hz

### Kinan (`kinan`)
- **Suara dasar:** Energetic young Indonesian female runner, bright, determined, out of breath, motivating
- **Nada tengah:** sekitar 254 Hz

### Kuman (`kuman`)
- **Suara dasar:** Cartoon villain, raspy evil voice, maniacal laugh, over the top, comedic
- **Nada tengah:** sekitar 235 Hz

### Mbak Kunti (`kunti`)
- **Suara dasar:** Indonesian female ghost, high eerie cackling laugh, then gossipy excited whisper, theatrical comedy
- **Nada tengah:** sekitar 258 Hz

### Mpok Lela (`lela`)
- **Suara dasar:** Middle aged Indonesian woman, loud Betawi food stall owner, shouting across the street, sharp, comedic nagging
- **Nada tengah:** sekitar 333 Hz
- **Arahan akting yang pernah dipakai:**
  - `surprised, loud, sassy` → "Jadi yang bisa buat jajan, cuma lima puluh?!"
  - `furious, yelling` → "Mainan?! Jadi kemarin bayar mi, pakai duit mainan?!"
  - `suspicious, slow, menacing` → "Rendi. Mau ke mana?"

### Logika (`logika`)
- **Suara dasar:** Indonesian man, very sleepy nerdy professor cartoon voice, slow, nasal, yawning, monotone deadpan comedy
- **Nada tengah:** sekitar 158 Hz

### Mila (`mila`)
- **Suara dasar:** Very shy young Indonesian woman, tiny quiet hesitant voice, almost whispering, nervous
- **Nada tengah:** sekitar 219 Hz

### Dokter Mochtar (rekaan) (`mochtar`)
- **Suara dasar:** a mature Indonesian man in his fifties, calm, wise, warm low voice, serious doctor
- **Nada tengah:** sekitar 106 Hz
- **Arahan akting yang pernah dipakai:**
  - `horrified, quiet, trembling with realization` → "Ini bukan penyakit. Ini, racun."
  - `exhausted, weak, but firm and dignified` → "Saya tidak meracuni siapa pun."
  - `quiet, trembling, resigned, brave` → "Saya tanda tangan. Tapi, lepaskan mereka semua."

### Monik (`monik`)
- **Suara dasar:** Flirty adult Indonesian woman in her late twenties, husky smoky alto voice, teasing, clingy, playful giggle, mischievous comedy
- **Nada tengah:** sekitar 246 Hz
- **Arahan akting yang pernah dipakai:**
  - `husky, pretending to be innocent, playful` → "Oh, ini? Bahan risetku."
  - `husky slow seductive whisper, smug, comedy` → "Tiap malam."
  - `husky, flirty, teasing, clingy` → "Dingin, ya? Mau dipeluk, atau mau alasan lain?"
  - `husky, playful, giggling, flirty` → "Aku tuh polos, lho. Cuma pikirannya aja yang enggak."
  - `husky, teasing, mischievous, excited` → "Hayo, kamu mikir jorok, ya?"
  - `shocked, thrilled, gasping` → "Hah? Serius?"
  - `frustrated, whining loudly, comedy` → "Bukan jorok yang itu!"

### Narator Azab (`narator-azab`)
- **Suara dasar:** Old Indonesian male narrator of a melodramatic mystical TV drama, very deep booming theatrical voice, slow, ominous, dramatic pauses
- **Nada tengah:** sekitar 129 Hz
- **Arahan akting yang pernah dipakai:**
  - `deep, ominous, theatrical, slow` → "Ini Galang. Hobinya cuma satu. Ngebacot."
  - `deep, solemn, theatrical` → "Galang pun tewas. Tapi bacotnya, belum."
  - `deep, wise, slow preaching` → "Pesan moralnya, jangan kebanyakan ngebacot. Karena orang yang kebanyakan ngebacot itu, biasanya"
  - `in pain, startled, yelping` → "Aduh! Iya, iya! Ampun!"

### Narator Kelam (`narator-kelam`)
- **Suara dasar:** an old Indonesian man with a very deep, raspy, gravelly voice, speaking slowly and quietly, dark true crime storyteller, ominous
- **Nada tengah:** sekitar 98 Hz
- **Arahan akting yang pernah dipakai:**
  - `deep raspy whisper, slow, ominous, chilling` → "Sembilan ratusan orang, disuntik."
  - `deep raspy, slow, grave, heavy pauses` → "Tiga hari kemudian, semuanya mati."
  - `deep raspy whisper, suspicious, bitter` → "Katanya sih, itu cuma vaksin."
  - `deep raspy, low, sorrowful, angry underneath` → "Mereka romusha. Orang desa, yang dijanjiin makan, sama upah."
  - `deep raspy, hushed, mysterious` → "Sampelnya dikirim ke satu dokter. Achmad Mochtar."
  - `deep raspy whisper, tense, suspenseful` → "Dan dia nemuin sesuatu, yang harusnya nggak ada di situ."
  - `deep raspy, accusing, intense, building` → "Racun tetanus. Di dalam vaksin, buatan tentara Jepang."

### Nenek Ijah (`nenek`)
- **Suara dasar:** Very old sweet Indonesian grandmother, soft shaky loving voice, gentle nagging
- **Nada tengah:** sekitar 241 Hz
- **Arahan akting yang pernah dipakai:**
  - `old woman, confused, plaintive` → "Nak, duit nenek kok tinggal separuh?"
  - `old woman, hopeful` → "Dibalikinnya kapan?"
  - `old woman, outraged, loud` → "Nak! Umur nenek udah tujuh puluh!"

### Ocong (`ocong`)
- **Suara dasar:** Shy timid little ghost, trembling soft voice, nervous, polite, comedic
- **Nada tengah:** sekitar 200 Hz

### Bang Ojol (`ojol`)
- **Suara dasar:** Cheerful young Indonesian motorcycle taxi driver, friendly, energetic, fast talking, casual
- **Nada tengah:** sekitar 213 Hz

### Otak (`otak`)
- **Suara dasar:** Indonesian man, cocky sarcastic cartoon sidekick voice, slightly nasal and raspy, fast talking, bouncy, laughing while speaking, over the top comedy acting, casual Jakarta slang
- **Nada tengah:** sekitar 213 Hz

### Oyen (`oyen`)
- **Suara dasar:** Arrogant grumpy cat cartoon character, raspy, bossy, smug, lazy, deadpan comedy
- **Nada tengah:** sekitar 232 Hz

### Pak RT (`pakrt`)
- **Suara dasar:** Middle aged Indonesian neighborhood chief, pompous, official megaphone announcement voice, stern then petty, comedic
- **Nada tengah:** sekitar 232 Hz
- **Arahan akting yang pernah dipakai:**
  - `panicked, amazed, loud` → "Tiap dia ngebacot, talinya nambah sendiri!"

### Perut (`perut`)
- **Suara dasar:** Chubby cartoon creature, whiny, hungry, low goofy voice, begging, comedic
- **Nada tengah:** sekitar 145 Hz

### Rara (`rara`)
- **Suara dasar:** Young Indonesian woman, sassy, dry sarcasm, exasperated with her friend, natural casual Jakarta slang, expressive
- **Nada tengah:** sekitar 262 Hz
- **Arahan akting yang pernah dipakai:**
  - `calm, patient, a little too confident` → "Nggak apa-apa, Bang. Saya nunggu orang. Janjinya jam dua."
  - `whispering to herself, stubborn, deadpan` → "Berarti tinggal dikit lagi."
  - `scolding, fed up, funny` → "Tiga jam?! Hujannya aja udah pulang!"

### Bu Ratna (`ratna`)
- **Suara dasar:** Firm commanding Indonesian woman, site supervisor, strong, clear, decisive, no nonsense
- **Nada tengah:** sekitar 246 Hz

### Rendi (`rendi`)
- **Suara dasar:** Arrogant rich young Indonesian man, smug, lazy drawl, showing off, comedy
- **Nada tengah:** sekitar 195 Hz
- **Arahan akting yang pernah dipakai:**
  - `showing off, smug, loud, cheerful` → "Maaf ya, Mpok! Duit saya gede semua!"
  - `shocked, screaming, panicked` → "Engkong! Kok digunting?!"
  - `whining, desperate` → "Terus duit saya gimana, Kong?"
  - `shocked, protesting, loud` → "Lah! Tadi Engkong gunting duit saya!"
  - `screaming, panicked` → "Kaburrr!"
  - `hushed, nervous, sneaky, half whispering` → "Sst! Gue mau pindahan. Jangan bilang Mpok Lela!"
  - `shocked, confused, loud` → "Hah? Ibu kota nunggak kontrakan?!"

### Reno (`reno`)
- **Suara dasar:** Young Indonesian man, tough cool punk rocker, deep raspy swagger voice, then suddenly obedient and sheepish on the phone, comedy
- **Nada tengah:** sekitar 246 Hz

### Sasa (`sasa`)
- **Suara dasar:** Bubbly young Indonesian female influencer, super cheerful, fast, high pitched, livestream energy
- **Nada tengah:** sekitar 262 Hz

### Pak Satpam (`satpam`)
- **Suara dasar:** Indonesian security guard man, firm barking commanding voice, suspicious, over serious, comedic
- **Nada tengah:** sekitar 267 Hz
- **Arahan akting yang pernah dipakai:**
  - `gruff soldier, loud, reporting` → "Gerbong depan, kosong!"
  - `gruff soldier, alarmed, shouting` → "Siapa itu?!"
  - `gruff soldier, relieved, annoyed, mumbling` → "Halah. Cuma kambing."
  - `gruff soldier, shouting furiously, commanding` → "Buka pintunya!"
  - `gruff soldier, shouting furiously, interrogating` → "Ngaku!"
  - `gruff soldier, shouting orders, impatient` → "Masuk! Cepat!"
  - `gruff soldier, cold, dismissive, cruel` → "Nggak ada air. Adanya peluru."

### Mas Senja (`senja`)
- **Suara dasar:** Melancholic young Indonesian man, soft breathy poetic voice, slow, overly dramatic, deadpan comedy
- **Nada tengah:** sekitar 124 Hz
- **Arahan akting yang pernah dipakai:**
  - `out of breath, dramatic, apologetic` → "Maaf telat! Aku kebanyakan lihat hujan."

### Dokter Sinta (`sinta`)
- **Suara dasar:** Indonesian female doctor, calm, warm, confident, clear, slightly amused, natural
- **Nada tengah:** sekitar 205 Hz

### Suster (`suster`)
- **Suara dasar:** a young Indonesian woman, soft, tired, worried
- **Nada tengah:** sekitar 246 Hz
- **Arahan akting yang pernah dipakai:**
  - `soft, tired, polite, answering the phone` → "Halo? Rumah sakit."

### Bu Tuti (`tuti`)
- **Suara dasar:** Strict middle aged Indonesian female school teacher, sharp, loud, clear articulation, intimidating, comedic
- **Nada tengah:** sekitar 390 Hz
- **Arahan akting yang pernah dipakai:**
  - `shocked, offended gasp, shrill` → "Astaga! Mulutnya!"
  - `shocked, screaming, confused` → "Loh! Kok dibalikin?!"
  - `lively storyteller, intriguing` → "Ini beneran kejadian. Namanya, Gunting Syafrudin."
  - `storytelling, serious, clear` → "Tahun sembilan belas lima puluh, Indonesia baru beres perang. Kas negara tekor. Uang yang beredar kebanyakan. Harga pada naik."
  - `storytelling, building suspense` → "Menteri Keuangan, Syafrudin Prawiranegara, ambil jalan nekat. Uangnya, digunting jadi dua!"
  - `teacher, cheerful, clear` → "Contohnya begini. Rendi punya uang, seratus rupiah."
  - `teacher, clear, explaining` → "Yang kiri tetap uang, tapi nilainya tinggal lima puluh."

### Tuyul (`tuyul`)
- **Suara dasar:** Tiny mischievous goblin child, high nasal sneaky whisper, giggling, comedic
- **Nada tengah:** sekitar 296 Hz

### Ucup (`ucup`)
- **Suara dasar:** Young Indonesian man, stand-up comedian energy, loud, whiny, very expressive and over the top, cracking voice, comedic timing, casual Jakarta slang
- **Nada tengah:** sekitar 348 Hz

### Ujang (`ujang`)
- **Suara dasar:** Goofy Indonesian comedian man, silly nasal voice, giggling at his own joke, high energy
- **Nada tengah:** sekitar 216 Hz
- **Arahan akting yang pernah dipakai:**
  - `scared, trembling, stammering` → "Pak RT, kok jenazahnya masih ngomong?!"
  - `screaming in terror` → "Kaburrr!"
  - `innocent, cheerful, silly` → "Bang, boleh ngerokok nggak?"
  - `innocent, puzzled` → "Bang, kita barusan disalip kambing."
  - `shouting with joy, triumphant` → "Merdeka!"
  - `innocent, puzzled, deadpan` → "Bang, kita disalip kambing."
  - `shocked, funny, loud` → "Bang! Kambingnya ikut!"

### Vira (`vira`)
- **Suara dasar:** Young Indonesian woman, tough rebellious punk, low raspy husky voice, threatening, then suddenly melting and cooing cutely, comedy
- **Nada tengah:** sekitar 254 Hz

### Wira (`wira`)
- **Suara dasar:** Smooth Indonesian male radio announcer, deep velvety late night radio voice, charming, playful
- **Nada tengah:** sekitar 168 Hz
- **Arahan akting yang pernah dipakai:**
  - `radio announcer, deep, dramatic, storytelling` → "Januari, sembilan belas empat puluh enam. Jakarta gawat! Tentara Belanda datang lagi. Nyawa para pemimpin kita terancam."
  - `radio announcer, storytelling, building suspense` → "Jadi, ibu kota harus pindah ke Yogyakarta. Malam-malam. Diam-diam. Naik kereta."
  - `radio announcer, hushed, suspenseful` → "Keretanya maju mundur, di belakang rumah Bung Karno. Biar dikira kereta biasa."
  - `radio announcer, amused, dry` → "Jalannya juga pelan banget. Cuma lima kilometer per jam."
  - `radio announcer, tense, suspenseful` → "Di Manggarai, tentara Belanda memeriksa gerbong paling depan. Kosong."
  - `radio announcer, whispering, suspenseful` → "Gerbong lainnya gelap gulita. Dikira kosong juga."
  - `radio announcer, triumphant, excited, loud` → "Begitu masuk wilayah Republik, lampunya nyala! Gas!"

### Kaka Yos (`yos`)
- **Suara dasar:** Indonesian man, deep warm resonant voice, joyful, relaxed, big smile, musical intonation
- **Nada tengah:** sekitar 155 Hz
