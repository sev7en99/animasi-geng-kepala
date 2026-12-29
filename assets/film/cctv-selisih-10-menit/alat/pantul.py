# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""lihat pantulan lemari di klip pada beberapa bingkai: python pantul.py out.jpg 90,94,98"""
from gambar import *
with sync_playwright() as p:
  b,g=buka(p,960,540); U=[int(x) for x in sys.argv[2].split(",")]
  u=g.evaluate("""U=>{const c=document.getElementById('c'),o=document.createElement('canvas');o.width=4*480;o.height=Math.ceil(U.length/4)*270;const x=o.getContext('2d');U.forEach((u,i)=>{F.klipUji(u);x.drawImage(c,(i%4)*480,(i/4|0)*270,480,270);x.fillStyle='#0f0';x.font='15px Arial';x.fillText('u='+u,(i%4)*480+5,(i/4|0)*270+16)});return o.toDataURL('image/jpeg',.9)}""",U); Path(sys.argv[1]).write_bytes(base64.b64decode(u.split(",")[1])); b.close()
