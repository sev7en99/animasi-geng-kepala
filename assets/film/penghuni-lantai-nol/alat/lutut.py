# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
from contoh import *
with sync_playwright() as p:
  b,g=bk(p,320,180)
  print(g.evaluate("""()=>{const o=[],P=F.A.ojol.P,R=F.R.ojol,V=P[0].pel.p.constructor;const J=f=>{F.render(f);const h={};for(const s of[-1,1]){const H=new V(s*R.pg,0,0).applyQuaternion(P[f].pel.q).add(P[f].pel.p),N=R.J.lutut[s],M=R.J.mata[s];const a=N.clone().sub(H).normalize(),c=M.clone().sub(N).normalize();h[s]=Math.round(Math.acos(Math.min(1,a.dot(c)))*57.3)}return h};
   for(let f=20;f<140;f+=5){const j=J(f),q=P[f],y=q.pel.q,fw=new V(0,0,1).applyQuaternion(y),m=q.kk[-1].p.clone().add(q.kk[1].p).multiplyScalar(.5).sub(q.pel.p);const st=s=>q.kk[s].p.y<.002?'napak':'ayun ';o.push(`${(f/60).toFixed(2)} tinggi ${q.pel.p.y.toFixed(3)} | kiri ${st(-1)} lutut ${j[-1]} | kanan ${st(1)} lutut ${j[1]} | badan di belakang tengah kaki ${(m.dot(fw)*100).toFixed(1)} cm`)}
   const d=J(260);o.push('berdiri diam lutut '+d[-1]+' '+d[1]);return o.join('\\n')}""")); b.close()
