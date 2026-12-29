# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
from contoh import *
with sync_playwright() as p:
  b,g=bk(p,320,180)
  print(g.evaluate("""()=>{const P=F.A.ojol.P,o=[];const v=(f,k)=>(P[f+1].pel.p[k]-P[f-1].pel.p[k])*30;const L=[];for(let f=6;f<150;f+=6)L.push((f/60).toFixed(1)+':'+(v(f,'x')*100).toFixed(0));o.push('kecepatan maju badan (cm/dtk) '+L.join(' '));
   const rg=(a,z,k)=>{let m=9,M=-9,j=0;for(let f=a;f<z;f++){const x=v(f,k);m=Math.min(m,x);M=Math.max(M,x);j=Math.max(j,Math.abs(v(f+1,k)-x)*60)}return `${(m*100).toFixed(0)}..${(M*100).toFixed(0)} cm/dtk, percepatan maks ${(j*100).toFixed(0)}`};o.push('tengah jalan (0.7-1.7) maju: '+rg(42,102,'x'));o.push('naik turun: '+rg(42,102,'y'));
   let mn=9,mx=0;for(let f=42;f<102;f++){mn=Math.min(mn,P[f].pel.p.y);mx=Math.max(mx,P[f].pel.p.y)}o.push('ayunan tinggi '+((mx-mn)*100).toFixed(1)+' cm');
   for(const s of[-1,1]){let J=0,at=0;for(let f=3;f<150;f++){const q=i=>P[i].kk[s].p,a=q(f+1).clone().add(q(f-1)).addScaledVector(q(f),-2).length();if(a>J)J=a,at=f}o.push(`kaki ${s} sentakan ${(J*100).toFixed(1)} di ${(at/60).toFixed(2)}`)}return o.join('\\n')}""")); b.close()
