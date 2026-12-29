# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Pengganti lingkungan rekam: prioritas rendah, benih acak, letak model."""
import os,sys,time,json
os.environ.setdefault("OMP_NUM_THREADS","2")
import numpy as np,soundfile as sf
try: import torch
except ImportError:  # tanpa GPU/torch: mode "cek" untuk rekaman sendiri tetap jalan
  class torch:
    __file__=__file__
    class cuda:
      is_available=staticmethod(lambda:False)
      empty_cache=staticmethod(lambda:None)
      manual_seed_all=staticmethod(lambda k:None)
    set_num_threads=staticmethod(lambda n:None)
    manual_seed=staticmethod(lambda k:None)
import santai
MODEL=os.environ.get("VOXCPM_MODEL","openbmb/VoxCPM2")
_l=os.path.join(os.path.dirname(torch.__file__),"lib")
if os.name=="nt": os.environ["PATH"]=_l+";"+os.environ["PATH"]
def seed(k):
  torch.manual_seed(k); np.random.seed(k)
  if torch.cuda.is_available(): torch.cuda.manual_seed_all(k)
