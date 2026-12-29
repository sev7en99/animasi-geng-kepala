# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
from pathlib import Path
p=Path("../film/karakter.js"); s=p.read_text(encoding="utf8")
if "export const galang" not in s:
  s+=r'''
/* GALANG: mulut lebar, rambut jabrik ujung oranye, kaos gelembung BLA */
const headGL=kepalaP({w:.33,h:.32,jx:.165,jw:.18,jh:.165,n:.05,dagu:1});
const JGL=[[[0,.24,.16],[.03,.4,.27],[.14,.47,.36]],[[-.13,.23,.14],[-.17,.38,.24],[-.12,.49,.33]],[[.14,.23,.12],[.22,.36,.2],[.33,.4,.26]],[[-.06,.3,.02],[-.07,.47,.06],[.02,.6,.1]],[[.1,.3,0],[.17,.46,.0],[.29,.53,.02]],[[-.2,.24,0],[-.3,.38,.02],[-.32,.51,.04]],[[0,.28,-.16],[.01,.42,-.22],[.1,.52,-.28]],[[-.17,.22,-.17],[-.27,.34,-.24],[-.3,.45,-.27]],[[.2,.18,-.12],[.32,.27,-.18],[.42,.33,-.2]]];
const JLD=Array.from({length:17},(_,i)=>{const a=i*2.4,e=.35+.65*((i*7)%17)/17,c=Math.cos(e*1.45),q=[S(a)*c,S(e*1.45),Co(a)*c-.12];return[[q[0]*.24,.1+q[1]*.2,q[2]*.24],[q[0]*.42,.1+q[1]*.44,q[2]*.42],[q[0]*.58+.02*S(i*5),.1+q[1]*.66,q[2]*.58]]});
const mukaGL=x=>({gap:.12,y:.01,my:-.185,ew:.09,eh:.114,iris:0x4a2a14,lid:0xb0744a,brow:0x1a1210,browS:1.12,bmax:.17,blush:'#ff6240',bx:.23,by:-.1,line:'#4d1218',ms:1.5,...x});
export const galang=()=>orang({key:'glg',f:headGL,kulit:0xc08455,hy:1.44,muka:mukaGL(),
 atas:(h)=>{const A=new T.Color(0x1a1210),B=new T.Color(0xff7a1c),bk=(k,J,n)=>add(h,memo(k,()=>sculpt((x,y,z)=>{let d=topi(x,y,z,.11,.6)+.022;let j=9;for(const l of J)j=smin(j,lock(x,y,z,l,n,.01,.0008),.014);return smin(d,j,.035)},[-.62,-.32,-.62],[.62,.84,.56],.0135,(q,x,y,z)=>q.copy(A).lerp(B,k==='rbGL'?ss(.36,.5,y+.18*Math.abs(x)):0))),vv({roughness:.34,sheen:0}));h.rambut=[bk('rbGL',JGL,.092),bk('rbLD',JLD,.062)];h.rambut[1].visible=false;cincin(h,besi(0xffc93c),.372,-.115,0,.027,.0075,.2)},
 badan:R=>{const t=tex(2048,512,g=>{g.fillStyle='#e8412f';g.fillRect(0,0,2048,512);g.fillStyle='#ffd84f';g.fillRect(0,96,2048,22);for(const x of[0,2048]){g.fillStyle='#fffaf0';g.beginPath();g.ellipse(x,300,215,92,0,0,7);g.fill();g.beginPath();g.moveTo(x+70,370);g.lineTo(x+150,455);g.lineTo(x+140,345);g.fill();g.fillStyle='#e8412f';g.font='800 118px "Baloo 2",Arial';g.textAlign='center';g.fillText('BLA BLA',x,340)}});torso(R,kain(0xffffff,{map:t}));bawah(R,kain(0x33507f));const k=add(R,new T.TorusGeometry(.132,.02,12,48),kain(0xffd84f),0,1.05,0);k.rotation.x=PI/2},
 lim:lengan(kain(0xe8412f),kain(0x33507f),{shoe:0xf4f1ea,slK:.5,slR:.088,clK:.62})});
const tali=0xd9b778;
export const galangPocong=()=>orang({key:'glp',f:headGL,kulit:0x8a7262,hy:1.3,polos:1,muka:mukaGL({lid:0x7a6354,blush:'#5a3a2a',ew:.094,eh:.12,bmax:.18}),
 atas:h=>{const k=kain(0xf7f3e8,{side:T.DoubleSide});add(h,memo('kfnG',()=>sculpt(kafan,[-.46,-.46,-.48],[.46,.66,.42],.0118)),k);const u=kain(tali),t=add(h,new T.TorusGeometry(.064,.024,14,40),u,0,.452,-.02);t.rotation.x=PI/2;
  for(let i=0;i<5;i++){const a=add(h,new T.CapsuleGeometry(.017,.05,6,10),vinyl(0x15100e),-.12+i*.06,.235+.015*S(i*2),.285-.015*Math.abs(i-2));a.rotation.set(.5,0,.5-i*.25)}
  const m=h.bekap=grp(h,0,-.19,.0);m.rotation.x=.08;for(const y of[-.045,.0,.045]){const r=add(m,new T.TorusGeometry(.392,.03,14,72),u,0,y,0);r.rotation.x=PI/2;r.scale.set(1,.98,1)}add(m,ball(.055,20),u,.11,0,.385,[1.2,1,.7]);for(const s of[-1,1]){const e=add(m,new T.CapsuleGeometry(.018,.11,8,14),u,.11+s*.055,-.09,.39);e.rotation.z=s*.45}m.visible=false},
 badan:R=>{const k=kain(0xf7f3e8),u=kain(tali);add(R,memo('bdC2',()=>sculpt((x,y,z)=>{const a=Math.atan2(x,z),r=Math.hypot(x,z),P=[[0,.2],[.1,.17],[.17,.115],[.26,.19],[.5,.275],[.62,.268],[.74,.3],[.9,.275],[1.03,.2],[1.1,.18]];let i=0;while(i<P.length-2&&y>P[i+1][0])i++;const q=ss(P[i][0],P[i+1][0],y),R0=mix(P[i][1],P[i+1][1],q);let d=r-R0-.009*S(a*6+S(y*7)*1.6)*ss(1.05,.8,y)-.014*S(a*10)*ss(.17,.05,y);return smax(d*.75,smax(-y+.005,y-1.1,.02),.03)},[-.38,-.03,-.38],[.38,1.14,.38],.0125)),k);
  R.tali=[[.165,.122],[.62,.272],[.80,.292],[.42,.252],[.95,.258],[.31,.218]].map(([y,r])=>{const g=grp(R,0,y,0),t=add(g,new T.TorusGeometry(r,.024,14,60),u);t.rotation.x=PI/2;add(g,ball(.038,20),u,.02,0,r+.012,[1.1,.9,.8]);for(const s of[-1,1]){const e=add(g,new T.CapsuleGeometry(.014,.07,8,14),u,.02+s*.036,-.05,r+.016);e.rotation.z=s*.5}return g})}});
Object.assign(BIKIN,{galang,galangPocong});
'''
  p.write_text(s,encoding="utf8")
