# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""python render.py keluar.mp4 [pekerja] : 1080x1920, 60 fps, blur gerak 2 potret, digambar 1,5x lalu dihaluskan."""
import subprocess,time; from gambar import *; import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); FPS=60; BD=5; B=(D/"_kerja"/"bagian")/FILMID
LM=json.loads((D/f"film/waktu-{FILMID}.json").read_text())["LAMA"]; TOT=int(LM*FPS); JB=-(-TOT//(BD*FPS))
def kerja(L):
  with sync_playwright() as p:
    b,g=buka(p,1080,1920,1.5)
    for n in L:
      o=B/f"b{n:02d}.mp4"
      if o.exists(): continue
      t=time.time(); q=B/f"tmp{n:02d}.mp4"; f=subprocess.Popen([FF,"-y","-v","error","-f","mjpeg","-framerate","60","-i","-","-c:v","libx264","-preset","fast","-crf","18","-vf","scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p","-color_range","tv","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-threads","2",str(q)],stdin=subprocess.PIPE); a,z=n*BD*FPS,min(TOT,(n+1)*BD*FPS)
      for k in range(a,z,6):
        for d in g.evaluate("([a,b])=>{const o=[];for(let i=a;i<b;i++)o.push(F.bingkai(i/60+1e-5,2).toDataURL('image/jpeg',.94).slice(23));return o}",[k,min(k+6,z)]): f.stdin.write(base64.b64decode(d))
      f.stdin.close(); assert f.wait()==0; q.replace(o); print("bagian",n,round(time.time()-t),"dtk",flush=True)
    b.close()
if __name__=="__main__":
  if sys.argv[1]=="--b": kerja([int(x) for x in sys.argv[2].split(",")]); sys.exit()
  k=int(sys.argv[2]) if len(sys.argv)>2 else 3; B.mkdir(parents=True,exist_ok=True); L=[n for n in range(JB) if not(B/f"b{n:02d}.mp4").exists()]
  if any([p.wait() for p in [subprocess.Popen([sys.executable,__file__,"--b",",".join(map(str,L[i::k]))]) for i in range(k) if L[i::k]]]): sys.exit("ada bagian gagal")
  (B/"daftar.txt").write_text("".join(f"file 'b{n:02d}.mp4'\n" for n in range(JB))); subprocess.run([FF,"-y","-v","error","-f","concat","-safe","0","-i",str(B/"daftar.txt"),"-i",str(D/f"audio/{FILMID}.wav"),"-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-c:a","aac","-b:a","192k","-ar","48000","-t",f"{TOT/FPS:.3f}","-movflags","+faststart",sys.argv[1]],check=True); print("JADI",Path(sys.argv[1]).stat().st_size/1e6,"MB")
