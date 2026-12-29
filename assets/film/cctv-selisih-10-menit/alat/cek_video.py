# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Periksa berkas video jadi: jumlah bingkai, ukuran, durasi, bingkai rusak, dan lembar gambar dari video aslinya. python cek_video.py film.mp4 24"""
import subprocess,sys,re,imageio_ffmpeg; from concurrent.futures import ThreadPoolExecutor
F=imageio_ffmpeg.get_ffmpeg_exe(); v,fps=sys.argv[1],int(sys.argv[2]); O=str(D/"_kerja"/"")
def j(a): return subprocess.run([F,"-hide_banner",*a],capture_output=True,text=True,errors="ignore").stderr
def lembar(k): j(["-y","-v","error","-ss",str(k*105),"-t","105","-i",v,"-vf","fps=1/2.5:start_time=0,scale=320:-1,tile=6x7","-frames:v","1",f"{O}v{k}.jpg"])
with ThreadPoolExecutor(3) as P:
  a=P.submit(j,["-threads","3","-i",v,"-f","null","-"]); L=[P.submit(lembar,k) for k in range(4)]; t=a.result(); [x.result() for x in L]
print(*[x.strip() for x in t.splitlines() if "Stream #0" in x and "Video" in x or "Audio:" in x or "Duration" in x][:3],sep="\n"); print("bingkai",re.findall(r"frame=\s*(\d+)",t)[-1],"harus",420*fps,"| galat",sum("rror" in x for x in t.splitlines()))
