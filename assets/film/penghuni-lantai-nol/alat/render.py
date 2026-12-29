# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python render.py [keluaran.mp4] [pekerja] : render 7200 frame 1080p lalu gabung dengan audio/mix.wav. Bagian yang sudah jadi dilewati (hapus folder bagian untuk mulai dari nol)."""
import subprocess,time,shutil; from gambar import *; import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); T=(D/"_kerja"/"bagian"); BG=600
def bagian(i,k):
  with sync_playwright() as p:
    b,g=buka(p,1920,1080)
    for n in range(i,7200//BG,k):
      o=T/f"b{n:02d}.mp4"
      if o.exists(): continue
      t=time.time(); q=T/f"tmp{n:02d}.mp4"; f=subprocess.Popen([FF,"-y","-v","error","-f","mjpeg","-framerate","24","-i","-","-c:v","libx264","-preset","medium","-crf","17","-vf","scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p","-color_range","tv","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-threads","3",str(q)],stdin=subprocess.PIPE)
      for a in range(n*BG,(n+1)*BG,8):
        for d in g.evaluate("([a,b])=>{const o=[],c=document.getElementById('c');for(let i=a;i<b;i++){F.render(i);o.push(c.toDataURL('image/jpeg',.96).slice(23))}return o}",[a,min(a+8,(n+1)*BG)]): f.stdin.write(base64.b64decode(d))
      f.stdin.close(); assert f.wait()==0; q.replace(o); print("bagian",n,round(time.time()-t),"detik",flush=True)
    b.close()
if __name__=="__main__":
  if len(sys.argv)>1 and sys.argv[1]=="--b": bagian(int(sys.argv[2]),int(sys.argv[3])); sys.exit()
  out=sys.argv[1] if len(sys.argv)>1 else str(D/"penghuni-lantai-nol.mp4"); k=int(sys.argv[2]) if len(sys.argv)>2 else 3; T.mkdir(parents=True,exist_ok=True); t=time.time()
  if any([p.wait() for p in [subprocess.Popen([sys.executable,__file__,"--b",str(i),str(k)]) for i in range(k)]]): sys.exit("ada bagian yang gagal")
  (T/"daftar.txt").write_text("".join(f"file 'b{n:02d}.mp4'\n" for n in range(7200//BG))); subprocess.run([FF,"-y","-v","error","-f","concat","-safe","0","-i",str(T/"daftar.txt"),"-i",str(D/"audio/mix.wav"),"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-t","300","-movflags","+faststart",out],check=True); print("JADI",out,round(Path(out).stat().st_size/1e6,1),"MB",round(time.time()-t),"detik")
