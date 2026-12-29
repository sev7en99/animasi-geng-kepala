# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python contoh.py lihat out.jpg 0,30,.. kolom | render out.mp4"""
import subprocess,time; from gambar import *; import imageio_ffmpeg,numpy as np,soundfile as sf
FF=imageio_ffmpeg.get_ffmpeg_exe(); T=(D/"_kerja"/"bagian3")
def bk(p,w,h):
  b=p.chromium.launch(channel="chrome",args=santai.ARG); g=b.new_page(); g.on("pageerror",lambda e:print("ERR",str(e)[:700],flush=True)); g.on("console",lambda m:print("KONSOL",m.text[:500],flush=True) if m.type=="error" and "404" not in m.text else 0); g.goto(f"http://127.0.0.1:{server()}/film3/alat.html?w={w}&h={h}"); g.wait_for_function("window.siap",timeout=60000); return b,g
if __name__=="__main__":
  md,out=sys.argv[1:3]
  with sync_playwright() as p:
    if md=="lihat":
      b,g=bk(p,960,540); L=[int(float(x)*60) for x in sys.argv[3].split(",")]; K=int(sys.argv[4]); kr=json.loads(sys.argv[5]) if len(sys.argv)>5 else None
      u=g.evaluate("""([L,K,kr])=>{const c=document.getElementById('c'),w=K>5?330:K>4?400:K>3?500:660,h=w*9/16|0,o=document.createElement('canvas');K=Math.min(K,L.length);o.width=K*w;o.height=Math.ceil(L.length/K)*h;const x=o.getContext('2d');L.forEach((f,i)=>{F.render(f,{lihat:kr});x.drawImage(c,(i%K)*w,(i/K|0)*h,w,h);x.fillStyle='#0f0';x.font='14px Arial';x.fillText((f/60).toFixed(2),(i%K)*w+5,(i/K|0)*h+15)});return o.toDataURL('image/jpeg',.9)}""",[L,K,kr]); Path(out).write_bytes(base64.b64decode(u.split(",")[1])); b.close()
    else:
      b,g=bk(p,1920,1080); CU=[(0.1,2.5,[[-2.1,.62,3.1],[-2.1,.52,.3]]),(2.9,4.3,[[-.55,1.02,1.75],[-1.12,.84,.45]]),(5.2,6.9,[[.55,1.0,1.75],[1.05,.76,.1]]),(11.2,13.3,[[-.25,.85,1.9],[-.66,.5,.0]]),(13.95,16.3,[[-.05,.95,1.55],[-.2,.6,.02]])]
      FR=[(i,None) for i in range(int(17.6*60))]+[(i,c) for a,z,c in CU for i in range(int(a*60),int(z*60))]; N=len(FR); x,sr=sf.read(str(D/"_kerja"/"contoh.wav")); A=[x]
      for a,z,c in CU: y=x[int(a*sr):int(z*sr)].copy()*.8; n=int(.03*sr); y[:n]*=np.linspace(0,1,n)[:,None]; y[-n:]*=np.linspace(1,0,n)[:,None]; A.append(y)
      W=str(D/"_kerja"/"contoh2.wav"); sf.write(W,np.concatenate(A),sr); q=subprocess.Popen([FF,"-y","-v","error","-f","mjpeg","-framerate","60","-i","-","-i",W,"-c:v","libx264","-preset","medium","-crf","18","-vf","scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p","-color_range","tv","-colorspace","bt709","-threads","5","-c:a","aac","-b:a","160k","-t",str(N/60),"-movflags","+faststart",out],stdin=subprocess.PIPE); t=time.time()
      for a in range(0,N,8):
        for d in g.evaluate("L=>L.map(([f,c])=>{F.render(f,{lihat:c});return document.getElementById('c').toDataURL('image/jpeg',.96).slice(23)})",FR[a:a+8]): q.stdin.write(base64.b64decode(d))
      q.stdin.close(); q.wait(); b.close(); print("JADI",out,round(Path(out).stat().st_size/1e6,1),"MB",round(time.time()-t),"detik",round(N/60,1),"s")
