# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python render.py [24|60] [keluaran.mp4] [pekerja] : 24 = master 10.080 bingkai dengan blur gerak, 60 = versi 60 fps. Bagian yang sudah jadi dilewati."""
import subprocess,time; from gambar import *; import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); BD=10 # detik per bagian
def T(fps): return (D/"_kerja"/f"bagian{fps}")
def bagian(fps,L):
  with sync_playwright() as p:
    b,g=buka(p,1920,1080); C=fps*BD
    for n in L:
      o=T(fps)/f"b{n:02d}.mp4"
      if o.exists(): continue
      t=time.time(); q=T(fps)/f"tmp{n:02d}.mp4"; f=subprocess.Popen([FF,"-y","-v","error","-f","mjpeg","-framerate",str(fps),"-i","-","-c:v","libx264","-preset","medium" if fps==24 else "fast","-crf","17" if fps==24 else "19","-vf","scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p","-color_range","tv","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-threads","2",str(q)],stdin=subprocess.PIPE)
      for a in range(n*C,(n+1)*C,8):
        for d in g.evaluate("([a,b,fps])=>{const o=[],c=document.getElementById('c');for(let i=a;i<b;i++){let k=c;if(fps===24)k=F.blur(i/24,3);else F.render(i/fps+1e-5);o.push(k.toDataURL('image/jpeg',.95).slice(23))}return o}",[a,min(a+8,(n+1)*C),fps]): f.stdin.write(base64.b64decode(d))
      f.stdin.close(); assert f.wait()==0; q.replace(o); print("bagian",n,round(time.time()-t),"detik",flush=True)
    b.close()
def gabung(fps,out):
  d=T(fps)/"daftar.txt"; d.write_text("".join(f"file 'b{n:02d}.mp4'\n" for n in range(420//BD))); subprocess.run([FF,"-y","-v","error","-f","concat","-safe","0","-i",str(d),"-i",str(D/"audio/mix.wav"),"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-t","420","-movflags","+faststart",out],check=True); print("JADI",out,round(Path(out).stat().st_size/1e6,1),"MB")
if __name__=="__main__":
  if sys.argv[1]=="--b": bagian(int(sys.argv[2]),[int(x) for x in sys.argv[3].split(",")]); sys.exit()
  fps=int(sys.argv[1]); out=sys.argv[2]; k=int(sys.argv[3]) if len(sys.argv)>3 else 3; T(fps).mkdir(parents=True,exist_ok=True); t=time.time(); sisa=[n for n in range(420//BD) if not(T(fps)/f"b{n:02d}.mp4").exists()]
  if any([p.wait() for p in [subprocess.Popen([sys.executable,__file__,"--b",str(fps),",".join(map(str,sisa[i::k]))]) for i in range(k) if sisa[i::k]]]): sys.exit("ada bagian yang gagal")
  gabung(fps,out); print(round(time.time()-t),"detik")
