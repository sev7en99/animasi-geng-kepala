# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Ambil waktu pendaratan kaki tiap pemeran dari film, untuk bunyi langkah."""
from gambar import *
with sync_playwright() as p:
  b,g=buka(p,64,36); r=g.evaluate("""()=>{const o=[];for(const b of F.N.BB){b.j=b.f();if(b.t0===349){const k=F.N.K('V0');for(const n of['A','B'])for(const l of k[n].L)o.push([l.t1+354,n,l.x,l.z,l.t1-l.t0]);continue}if(b.t0===381||b.t0<416)for(const n of['A','B'])if(b.j[n]&&b.j[n].L&&!(n==='A'&&b.j.feedA))for(const l of b.j[n].L)if(l.t1>=b.t0&&l.t1<b.t1)o.push([l.t1,n,l.x,l.z,l.t1-l.t0]);b.j=null}return o}"""); b.close()
r=[x for x in r if x[0]<416]; r.sort(); (D/"audio/jejak.json").write_text(json.dumps(r)); print(len(r),"langkah",[round(x[0],1) for x in r][:12])
