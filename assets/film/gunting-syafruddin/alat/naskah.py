# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
# (id, siapa, jeda sebelum, gaya, ucapan, teks layar)
KUNCI=dict(R="rendi",E="engkong",T="tuti",N="nenek",D="dimas",L="lela",B="bocil")
L=[
("r1","R",.75,"showing off, smug, loud, cheerful","Maaf ya, Mpok! Duit saya gede semua!","Maaf ya, Mpok! Duit saya gede semua!"),
("r2","R",1.25,"shocked, screaming, panicked","Engkong! Kok digunting?!","Engkong! Kok digunting?!"),
("e1","E",.35,"old man, calm, deadpan, dismissive","Halah. Tahun lima puluh, sekampung digunting semua.","Halah. Tahun 1950, sekampung digunting semua."),
("t1","T",1.0,"lively storyteller, intriguing","Ini beneran kejadian. Namanya, Gunting Syafrudin.","Ini beneran kejadian. Namanya, Gunting Syafruddin."),
("t2","T",.5,"storytelling, serious, clear","Tahun sembilan belas lima puluh, Indonesia baru beres perang. Kas negara tekor. Uang yang beredar kebanyakan. Harga pada naik.","Tahun 1950, Indonesia baru beres perang. Kas negara tekor. Uang yang beredar kebanyakan. Harga pada naik."),
("t3","T",.4,"storytelling, building suspense","Menteri Keuangan, Syafrudin Prawiranegara, ambil jalan nekat. Uangnya, digunting jadi dua!","Menteri Keuangan, Syafruddin Prawiranegara, ambil jalan nekat. Uangnya, digunting jadi dua!"),
("n1","N",1.1,"old woman, confused, plaintive","Nak, duit nenek kok tinggal separuh?","Nak, duit nenek kok tinggal separuh?"),
("d1","D",.3,"tired office clerk, flat, polite","Separuhnya lagi, dipinjam negara, Nek.","Separuhnya lagi, dipinjam negara, Nek."),
("n2","N",.35,"old woman, hopeful","Dibalikinnya kapan?","Dibalikinnya kapan?"),
("d2","D",.6,"tired office clerk, low voice, clear, slow, awkward","Puluhan tahun lagi.","Puluhan tahun lagi."),
("n3","N",.9,"old woman, outraged, loud","Nak! Umur nenek udah tujuh puluh!","Nak! Umur nenek udah tujuh puluh!"),
("t4","T",1.1,"teacher, cheerful, clear","Contohnya begini. Rendi punya uang, seratus rupiah.","Contohnya begini. Rendi punya uang, seratus rupiah."),
("t5","T",.9,"teacher, clear, explaining","Yang kiri tetap uang, tapi nilainya tinggal lima puluh.","Yang kiri tetap uang, tapi nilainya tinggal lima puluh."),
("t6","T",.4,"teacher, clear, explaining","Yang kanan, jadi surat utang negara. Lima puluh juga, bunganya tiga persen setahun.","Yang kanan, jadi surat utang negara. Lima puluh juga, bunganya tiga persen setahun."),
("l1","L",.35,"surprised, loud, sassy","Jadi yang bisa buat jajan, cuma lima puluh?!","Jadi yang bisa buat jajan, cuma lima puluh?!"),
("b1","B",.4,"worried little boy","Duitku cuma dua perak. Digunting juga?","Duitku cuma dua perak. Digunting juga?"),
("t7","T",.3,"teacher, warm, reassuring","Enggak. Yang digunting, cuma uang keluaran Belanda, lima rupiah ke atas.","Enggak. Yang digunting, cuma uang keluaran Belanda, lima rupiah ke atas."),
("b2","B",.25,"overjoyed little boy, shouting","Yes! Untung aku miskin!","Yes! Untung aku miskin!"),
("r3","R",.8,"whining, desperate","Terus duit saya gimana, Kong?","Terus duit saya gimana, Kong?"),
("e2","E",.4,"old man, wise, warning","Kalau sekarang, jangan ditiru. Ngerusak rupiah, ada pasalnya.","Kalau sekarang, jangan ditiru. Ngerusak rupiah, ada pasalnya."),
("r4","R",.25,"shocked, protesting, loud","Lah! Tadi Engkong gunting duit saya!","Lah! Tadi Engkong gunting duit saya!"),
("e3","E",.5,"old man, calm, deadpan","Tenang. Duit lu kan, duit mainan.","Tenang. Duit lu kan, duit mainan."),
("l2","L",1.0,"furious, yelling","Mainan?! Jadi kemarin bayar mi, pakai duit mainan?!","Mainan?! Jadi kemarin bayar mi, pakai duit mainan?!"),
("r5","R",.2,"screaming, panicked","Kaburrr!","KABUUUR!"),
]
PILIH=dict(n1=0,n2=0,e3=1) # take yang nadanya paling konsisten dengan tokohnya
