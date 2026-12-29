/* © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md */
// CERITA: siapa berdiri di mana, kamera, benda, dan gestur per kata.
// Panduan lengkap: references/adegan.md dan references/gestur.md di folder skill.
export default ({S,mix,ease,back,wob,jalan})=>({
  warna:{codet:'#ffd27a',rara:'#8ff0dc',senja:'#ffc9a8'},
  adegan:[
    {id:'buka',mulai:0,panggung:'kafe',
      judul:[{teks:'JANJI JAM DUA',jeda:.2,ukuran:64}],
      pemain:{
        rara:{at:[-.42,0,.15],turn:.25,muka:{smile:.2,lx:.3}},
        /* masuk dari kanan: posisi dan langkah pakai angka yang sama supaya kakinya nggak meluncur */
        codet:({e})=>{const x=mix(1.6,.48,ease(e*.95));return{at:[x,0,.05],turn:mix(-1.1,-.35,ease((e-.7)*3)),...jalan(-x,e<1.02,.34),muka:{smile:-.1,lx:-.4}}}},
      kamera:[[.7,1.7,5.2],[.3,1.5,4.5],[0,1.2,0],[.03,1.2,0],.01],
      gestur:{
        codet:[[0,'gantung','gantung'],['a1:kopinya','pinggang','bawah',{rx:.05}],['a1:dingin','pinggang','jelas',{hz:.08}],['a1:tadi','bahu','bahu',{sh:.03}]],
        rara:[['a1:neng','','',{hy:.15}],['a1:dingin','','',{angguk:.7}]]}},
    {id:'nunggu',mulai:'a2',panggung:'kafe',
      pemain:{
        rara:{at:[-.32,0,.2],turn:.2,muka:{smile:.6,lid:.15,lx:.3}},
        codet:{at:[.55,0,-.1],turn:-.35,muka:{smile:-.1,lx:-.4}}},
      kamera:[[-.6,1.5,4.6],[-.3,1.45,4.1],[0,1.18,0],[0,1.18,0],-.01],
      gestur:{
        rara:[[0,'gantung','gantung'],['a2:nggak','rendah','rendah',{geleng:.6}],['a2:nunggu','jalin','dada',{hx:.03},.5],['a2:janjinya','jalin','satu',{hz:.08}],['a2:dua','jalin','dua',{sh:.02},.36]],
        codet:[[0,'lipat','lipat'],['a2:orang','','',{angguk:.6}],['a2:dua','','',{kejut:.5,hz:.1}]]}},
    {id:'jamlima',mulai:'a3',panggung:'kafe',hentak:true,
      pemain:{
        codet:{at:[.4,0,.1],turn:-.25,muka:{smile:-.2,lid:.2,lx:-.3}},
        rara:{at:[-.5,0,-.1],turn:.4,muka:{smile:.3,lx:.4}}},
      kamera:[[.4,1.2,4.0],[.3,1.25,3.6],[.1,1.2,0],[.12,1.2,0],.02],
      gestur:{
        codet:[[0,'lipat','lipat'],['a3:jam','pinggang','empat',{rx:.05,hx:.04},.4]],
        rara:[['a3:lima','','',{kejut:.8}]]}},
    {id:'dikit',mulai:['a4',-.35],panggung:'kafe',
      properti:({k})=>({sedih:.45*ease(k*3)}),
      pemain:{rara:({k})=>({at:[0,0,.2],muka:{smile:mix(-.3,.5,ease((k-.5)*4)),lid:.3,pop:0}})},
      kamera:[[0,1.5,4.3],[0,1.45,3.4],[0,1.15,0],[0,1.2,0],0],
      gestur:{rara:[[0,'jalin','jalin',{sh:-.02}],['a4:berarti','','',{napas:1}],['a4:dikit','jalin','kepal',{angguk:.8,hx:-.02},.36]]}},
    {id:'datang',mulai:['b1',-.45],panggung:'pintu',sapu:true,
      pemain:{
        senja:({e})=>{const z=mix(-1.0,.2,ease(e*1.3));return{at:[-.35,0,z],turn:.25,...jalan(z,e<.75,.3),muka:{pop:.4,smile:-.3,brow:.5,lx:.4}}},
        rara:{at:[.5,0,.1],turn:-.5,muka:{smile:-.6,brow:-.4,lid:.2,lx:-.4}}},
      kamera:[[.5,1.3,5.0],[.1,1.4,4.4],[.05,1.2,0],[.05,1.2,0],.02],
      gestur:{
        senja:[[0,'gantung','gantung'],['b1:maaf','mohon','mohon',{rx:.07,hx:.06},.36],['b1:aku','gantung','dada',{napas:.8}],['b1:hujan','gantung','sajak',{hx:-.08,hy:-.15},.55]],
        rara:[[0,'lipat','lipat'],['b1:kebanyakan','','',{hz:.1}],['b1:hujan','','',{geleng:.5}]]}},
    {id:'telat',mulai:'b2',panggung:'pintu',hentak:true,
      pemain:({t,sejak})=>({
        rara:{at:[.3,0,.3],turn:-.4,muka:{smile:-.5,brow:-.6,pop:.3,lx:-.4}},
        senja:{at:[-.5,0,0],turn:.4,muka:{pop:.6,smile:sejak('b2')>1.6?.2:-.4,lx:.4}}}),
      properti:({e})=>({pesta:e>2.6?(e-2.6)*.7:0}),
      kamera:[[-.4,1.2,4.5],[0,1.4,4.0],[-.05,1.2,0],[-.05,1.2,0],-.02],
      judul:[{teks:'TAMAT',jeda:3.0,latar:'#3a1038',warna:'#ffe98a'}],
      gestur:{
        rara:[[0,'pinggang','pinggang'],['b2:tiga','pinggang','empat',{rx:.08,kejut:.5},.3],['b2:hujannya','lepas','pinggang',{hy:-.1},.4],['b2:pulang','bahu','bahu',{sh:.04,hz:.1},.34]],
        senja:[[0,'jalin','jalin'],['b2:tiga','rendah','rendah',{kejut:1,rx:-.05},.3],['b2:pulang','gantung','garuk',{hz:-.1,hx:.05},.5]]}}
  ]
});
