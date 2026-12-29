# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Ukur kehalusan semua gerak: loncatan panggul, kepala, tangan (cm per 1/60 detik) dan sentakan, per shot. python cek_gerak.py t0 t1"""
from gambar import *
a,z=float(sys.argv[1]),float(sys.argv[2])
with sync_playwright() as p:
  b,g=buka(p,64,36); r=g.evaluate("""([a,z])=>{const o=[],pv={},M={};let nan=0;for(let i=Math.ceil(a*60);i<z*60;i++){const t=i/60+1e-4,s=F.N.shot(t);if(s.hitam)break;const q=s.penuh?F.N.layar(t,s).dunia:F.N.dunia(t);const T={};for(const n of['A','B'])if(q[n]){const P=q[n];T[n+' panggul']=P.pel.p;T[n+' kepala']=P.hp;T[n+' tangan kiri']=P.tg[1].p;T[n+' tangan kanan']=P.tg[-1].p;for(const k of[-1,1])T[n+' kaki '+(k>0?'kiri':'kanan')]=P.kk[k].p}if(q.O)T['Oyen']={x:q.O.x,y:q.O.y,z:q.O.z};T['kursi']={x:q.kursi.p[0],y:0,z:q.kursi.p[1]};
    for(const k in T){const v=T[k],id=s.id+' '+k;if(!isFinite(v.x+v.y+v.z)){nan++;continue}const w=pv[k];if(w&&w.s===s.id&&w.i===i-1){const d=[v.x-w.x,v.y-w.y,v.z-w.z],m=Math.hypot(...d)*100;let j=0;if(w.d)j=Math.hypot(d[0]-w.d[0],d[1]-w.d[1],d[2]-w.d[2])*100;const e=M[id]??={m:0,j:0};if(m>e.m){e.m=m;e.tm=t}if(j>e.j){e.j=j;e.tj=t}pv[k]={s:s.id,i,x:v.x,y:v.y,z:v.z,d}}else pv[k]={s:s.id,i,x:v.x,y:v.y,z:v.z}}}
   const B={panggul:[4,1.6],kepala:[8,3.2],tangan:[11,5],kaki:[13,5],Oyen:[7,2.5],kursi:[4,2]};for(const k in M){const e=M[k],b=B[Object.keys(B).find(x=>k.includes(x))];if(e.m>b[0]||e.j>b[1])o.push(`${k}: ${e.m.toFixed(1)} cm di ${e.tm.toFixed(2)}, sentak ${e.j.toFixed(1)} di ${e.tj.toFixed(2)}`)}return{o,nan}}""",[a,z]); b.close()
print("rusak" if r["nan"] else "angka aman",*r["o"],sep="\n ")
