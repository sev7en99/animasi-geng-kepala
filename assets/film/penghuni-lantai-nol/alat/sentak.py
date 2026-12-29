# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
from contoh import *
with sync_playwright() as p:
  b,g=bk(p,320,180)
  print(g.evaluate("""()=>{const P=F.A.ojol.P,R=F.R.ojol,V=P[0].pel.p.constructor,A={'-1':[],1:[]},O={'-1':[],1:[]};for(let f=0;f<150;f++){F.render(f);for(const s of[-1,1]){const H=new V(s*R.pg,0,0).applyQuaternion(P[f].pel.q).add(P[f].pel.p),N=R.J.lutut[s],M=R.J.mata[s];const a=N.clone().sub(H).normalize(),c=M.clone().sub(N).normalize();A[s].push(Math.acos(Math.min(1,a.dot(c)))*57.3);O[s].push(H.distanceTo(M)-.405)}}
   const o=[];for(const s of[-1,1]){let m=0,mt=0,j=0,jt=0,v=0,vt=0;for(let f=2;f<149;f++){const d=Math.abs(A[s][f]-A[s][f-1]),c=Math.abs(A[s][f+1]-2*A[s][f]+A[s][f-1]);if(d>m)m=d,mt=f;if(c>j)j=c,jt=f;if(O[s][f]>v)v=O[s][f],vt=f}o.push(`lutut ${s}: berubah maks ${m.toFixed(1)} derajat/frame di ${(mt/60).toFixed(2)}, sentakan ${j.toFixed(1)} di ${(jt/60).toFixed(2)}, kaki kependekan ${(v*100).toFixed(1)} cm di ${(vt/60).toFixed(2)}`);o.push(' sudut '+A[s].filter((x,i)=>i>=30&&i<110&&i%4==0).map(x=>x.toFixed(0)).join(' '))}return o.join('\\n')}""")); b.close()
