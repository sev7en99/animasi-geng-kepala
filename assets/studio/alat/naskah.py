# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
# FILM[id] = [(id baris, siapa, jeda detik sebelum baris, gaya akting, ucapan, teks layar)]
# KUNCI: huruf pemain -> nama berkas di suara-kunci/. RANCANG (opsional): huruf -> (deskripsi suara, kalimat contoh) untuk suara baru.
# KENAL (opsional): nama-nama sulit, bantu pengenal suara. PILIH (opsional): {"contoh-c1":2} memaksa take tertentu.
KUNCI=dict(N="narator-kelam",C="codet",U="ujang")
RANCANG={}
KENAL="paket"
FILM=dict(contoh=[
("n1","N",.9,"deep raspy whisper, slow, ominous, chilling","Malam itu, ada yang ngetuk pintu.","Malam itu, ada yang ngetuk pintu."),
("c1","C",1.1,"gruff, low, a bit scary, slow","Permisi. Paket.","Permisi. Paket."),
("u1","U",.5,"nervous, confused, trying to laugh","Gue nggak pesen apa-apa, Bang.","Gue nggak pesen apa-apa, Bang."),
("c2","C",.7,"whispering, suddenly terrified, voice shaking","Justru itu, yang bikin gue takut.","Justru itu, yang bikin gue takut."),
])
PILIH={}
