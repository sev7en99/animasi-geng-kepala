# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Periksa seluruh 7200 frame: tangan loncat, lengan kepanjangan, angka rusak, kontak di frame penanda, dan hasil seek sama dengan putar biasa."""
from gambar import *
with sync_playwright() as p:
  b,g=buka(p,480,270)
  r=g.evaluate("""()=>{const pv={},J={},L={};let nan=0;const sh=f=>F.shot((f+.01)/24).id,tamp={ojol:[[0,1031],[1500,7080]],asih:[[1488,5856]],lela:[[0,720],[6000,7080]]};
   for(const n in tamp)for(const by of[false,true])for(const[a,z]of tamp[n])for(let f=a;f<z;f++){const q=F.pose(n,f+1e-5,by),s=sh(f),st=s;for(const k of['l','r']){const h=q[k],id=`${s} ${n} ${k} ${by?'BAYANGAN':'badan'}`;if(h.some(v=>!isFinite(v))){nan++;continue}const o=pv[n+k+by];if(o&&o.f===f-1&&o.s===s){const d=Math.hypot(...h.map((v,i)=>v-o.h[i]));if(d>.17&&!(J[id]?.[0]>d))J[id]=[+d.toFixed(2),f]}pv[n+k+by]={f,s,h};const w=n==='lela'?.2:.165,D=Math.hypot(Math.abs(h[0])-w,h[1]-.95,h[2]);if(D>.86&&!(L[id]?.[0]>D))L[id]=[+D.toFixed(2),f]}}
   const jarak=(n,f,by,ref)=>{const a=F.pose(n,f+1e-5,by).l;return Math.hypot(...a.map((v,i)=>v-ref[i]))},K={};
   const puncak=(n,by,a,z,fn)=>{let m=9,mf=0;for(let f=a;f<=z;f++){const d=fn(F.pose(n,f+1e-5,by));if(d<m-1e-4){m=d;mf=f}}return mf};
   const helm=q=>Math.max(.012,Math.hypot(q.l[0]+.525,q.l[1]-1.545));
   K['S05 badan ketuk 1']=[puncak('ojol',false,498,506,helm),504];K['S05 bayangan ketuk 1']=[puncak('ojol',true,498,506,helm),504];K['S05 badan ketuk 2']=[puncak('ojol',false,508,514,helm),512];
   K['S38 bayangan ketuk 1']=[puncak('ojol',true,5280,5288,helm),5286];K['S38 bayangan ketuk 2']=[puncak('ojol',true,5290,5296,helm),5294];K['S38 badan ketuk 1']=[puncak('ojol',false,5284,5292,helm),5290];K['S38 badan ketuk 2']=[puncak('ojol',false,5294,5300,helm),5298];
   const mul=(n,by,a,z,ref)=>{const R=F.pose(n,ref+1e-5,by).l;return puncak(n,by,a,z,q=>Math.max(.012,Math.hypot(...q.l.map((v,i)=>v-R[i]))))};
   K['S31 bayangan bungkam']=[mul('asih',true,4270,4300,4287),4286];K['S31 badan bungkam']=[mul('asih',false,4270,4310,4297),4296];K['S48 bayangan bungkam']=[mul('ojol',true,6750,6790,6770),6768];K['S48 badan bungkam']=[mul('ojol',false,6750,6790,6782),6780];
   const sama=[];for(let f=5268;f<5280;f++){const a=F.pose('ojol',f+1e-5,false),b=F.pose('ojol',f+1e-5,true);sama.push(Math.max(...a.l.map((v,i)=>Math.abs(v-b.l[i])),...a.r.map((v,i)=>Math.abs(v-b.r[i])),Math.abs(a.pos[0]-b.pos[0])))}
   const c=document.getElementById('c'),hs=()=>{const u=c.toDataURL('image/png');let h=0;for(let i=0;i<u.length;i+=3)h=(h*31+u.charCodeAt(i))|0;return h},S=[504,2590,4300,5290,6780,7000],A=S.map(f=>{F.render(f);return hs()}),B=[...S].reverse().map(f=>{F.render(f-37);F.render(f);return hs()}).reverse();
   return{nan,J:Object.entries(J).sort((a,b)=>b[1][0]-a[1][0]),L:Object.entries(L).sort((a,b)=>b[1][0]-a[1][0]),K,sama:Math.max(...sama),seek:A.every((v,i)=>v===B[i])}}""")
  print("angka rusak",r["nan"],"| seek sama:",r["seek"],"| beda pose 5268-5279:",round(r["sama"],4))
  for k,(a,t) in r["K"].items(): print(("OK   " if abs(a-t)<=1 else "BEDA ")+k,a,"target",t)
  print("LONCAT",*r["J"][:25],sep="\n  "); print("PANJANG",*r["L"][:20],sep="\n  "); b.close()
