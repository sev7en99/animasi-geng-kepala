# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
from gambar import *
with sync_playwright() as p:
  b,g=buka(p,320,180); print(g.evaluate("""()=>{F.render(1);const o=[];for(let w=7;w<17.6;w+=(w<9?.15:.6))o.push(w.toFixed(1)+': jarak kepala '+F.N.ukur(w).map(x=>x.toFixed(2)).join(' '));return o.join('\\n')}""")); b.close()
