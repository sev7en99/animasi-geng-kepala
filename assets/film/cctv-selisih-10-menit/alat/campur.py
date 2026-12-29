# © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md
"""Bikin semua bunyi dari nol, campur dengan dialog, tulis stem dan audio/mix.wav (48 kHz stereo, tepat 420 detik)."""
import json,csv,sys,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
D=Path(__file__).resolve().parent.parent; SR=48000; N=SR*420; R=np.random.default_rng(404); Q=json.loads((D/"film/data.js").read_text(encoding="utf8")[15:]); K={d["id"]:d for d in Q["dialog"]}; J=json.loads((D/"audio/jejak.json").read_text())
F32=np.float32
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],"band",fs=SR,output="sos"),x,axis=0)
def lp(x,a,o=2): return sosfilt(butter(o,a,"low",fs=SR,output="sos"),x,axis=0)
def hp(x,a,o=2): return sosfilt(butter(o,a,"high",fs=SR,output="sos"),x,axis=0)
T=lambda d:np.arange(int(d*SR))/SR; W=lambda d:R.standard_normal(int(d*SR))
def env(d,a,r): t=T(d); return np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/r)
def res(d,F,exc=.002): t=T(d); return sum(g*np.sin(2*np.pi*f*t+i)*np.exp(-t/q) for i,(f,g,q) in enumerate(F))+W(d)*np.exp(-t/exc)*.35
bump=lambda d,p=1:np.sin(np.pi*T(d)/d)**p
def acakan(d,n,lo=.3): return np.interp(T(d),np.linspace(0,d,max(2,n)),R.uniform(lo,1,max(2,n)))
def butir(d,n,f,g=1):
  y=np.zeros(int(d*SR)+9600)
  for _ in range(n): x=f()*R.uniform(.2,1); k=int(R.uniform(0,d)*SR); y[k:k+len(x)]+=x[:len(y)-k]
  return y[:int(d*SR)]*g
S={}
S["sol"]=lambda:lp(W(.16),850)*env(.16,.006,.03)*1.5+bp(W(.16),1300,4200)*env(.16,.012,.02)*.22
S["cicit"]=lambda:(lambda t:np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.06,.2],[1500,2100,1750]))/SR)*np.sin(np.pi*t/.2)**1.5+.2*bp(W(.2),1500,4000)*bump(.2))(T(.2))
S["klik"]=lambda:hp(res(.06,[(1900,1,.005),(3400,.6,.004),(700,.5,.008)],.0012),400)
S["sakelar"]=lambda:hp(res(.12,[(1100,1,.008),(2600,.6,.005),(420,.7,.018)],.0015),200)
S["selot"]=lambda:np.concatenate([bp(W(.13),900,4500)*bump(.13)*.35,lp(res(.32,[(240,1,.05),(610,.8,.04),(1480,.5,.05),(2350,.25,.04)],.003),5200)])
S["kaleng"]=lambda:res(.5,[(520,1,.05),(1180,.8,.07),(2140,.5,.06),(3350,.25,.04)],.0015)
S["plastikjatuh"]=lambda:lp(res(.35,[(190,1,.04),(430,.7,.03),(900,.4,.02)],.008),2600)+bp(W(.35),700,3000)*env(.35,.002,.03)*.4
S["lonceng"]=lambda f=2480:res(.75,[(f,1,.16),(f*1.51,.5,.10),(f*2.23,.28,.06)],.0006)
S["tok"]=lambda:hp(res(.2,[(410,1,.022),(870,.75,.016),(1630,.42,.010),(2750,.2,.006)],.0016),180)
S["tokpintu"]=lambda:lp(res(.45,[(128,1,.10),(262,.8,.07),(540,.45,.04),(1180,.2,.015)],.003),2400)
S["tokplastik"]=lambda:res(.18,[(330,1,.020),(720,.7,.014),(1450,.35,.008)],.0018)
S["bugh"]=lambda:lp(res(.35,[(82,1,.07),(155,.5,.045)],.012),480)
S["busa"]=lambda:lp(res(.28,[(105,1,.05),(210,.4,.03)],.014),620)
S["kain"]=lambda d=.45:bp(W(d),700,5000)*bump(d,1.6)*acakan(d,int(d*26)+3)
S["napas"]=lambda d=.6:bp(W(d),450,2500)*bump(d,1.4)
S["tetes"]=lambda:(lambda t:np.sin(2*np.pi*(900*t+2600*t*t))*np.exp(-t/.03))(T(.2))+lp(W(.2),1500)*env(.2,.002,.012)*.3
S["tik"]=lambda:hp(res(.3,[(3100,1,.05),(4700,.6,.035),(6900,.3,.02)],.0006),1200)
S["cakar"]=lambda:hp(W(.03),2200)*env(.03,.001,.006)+lp(W(.03),500)*env(.03,.002,.008)*.7
S["pisau"]=lambda:res(.45,[(2350,1,.09),(3720,.7,.07),(5480,.4,.05)],.001)+lp(res(.45,[(260,1,.03)],.004),900)*.7
S["putus"]=lambda:hp(W(.09),1600)*env(.09,.0008,.012)+res(.09,[(1700,.7,.01),(950,.5,.012)],.001)
def geserk(d,a=380,b=2600): return bp(W(d),a,b)*bump(d,.7)*acakan(d,int(d*22)+3)
def bangku(d): t=T(d); f=np.interp(t,np.linspace(0,d,9),R.uniform(210,330,9)); p=2*np.pi*np.cumsum(f)/SR; g=(np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3.01*p))*(.5+.5*np.abs(np.sin(2*np.pi*17*t))); return lp(g*.55+bp(W(d),300,2400)*.9,3200)*bump(d,.45)*acakan(d,int(d*18)+3,.45)
def roda(d,nat=()): 
  t=T(d); y=lp(bp(W(d),160,1500)*(.55+.45*np.sin(2*np.pi*11*t)),1300)*np.minimum(1,np.minimum(t/.12,(d-t)/.18))
  for n in nat: k=int(n*SR); x=res(.10,[(310,1,.016),(780,.6,.012),(1700,.3,.006)],.002)*1.6; y[k:k+len(x)]+=x[:max(0,len(y)-k)]
  return y
def pita(d): return butir(d,int(d*85),lambda:bp(W(.028),2600,9500)*env(.028,.001,.006))+hp(W(d),3800)*bump(d)*.10
def servo(d): t=T(d); f=np.interp(t,[0,.15,d-.2,d],[180,420,430,210]); p=2*np.pi*np.cumsum(f)/SR; return (np.sign(np.sin(p))*.25+np.sin(p)+.4*np.sin(3*p)+bp(W(d),1200,4000)*.25)*np.minimum(1,np.minimum(t/.08,(d-t)/.08))
def derit(d,f0,f1): t=T(d); f=np.interp(t,[0,d*.4,d],[f0,f1,f0*.9])*(1+.02*np.sin(2*np.pi*23*t)); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.5*np.sin(2.01*p)+.3*np.sin(3.02*p))*bump(d,.7)*.5+bp(W(d),f0,f1*3)*bump(d)*.3
def meong(d=.34): t=T(d); f=np.interp(t,[0,.3*d,d],[520,760,430]); p=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*p)*g for k,g in((1,1),(2,.8),(3,.55),(4,.3),(5,.15))); return bp(x,480,3400)*bump(d,.8)
def dengus(): return bp(W(.07),900,5200)*bump(.07)
def coret(d): return bp(W(d),2300,7600)*np.abs(np.sin(2*np.pi*4.2*T(d)+1))**.8*acakan(d,int(d*20)+3)
def kulit(d): t=T(d); return bp(W(d),500,2300)*bump(d,.6)*(.5+.5*np.abs(np.sin(2*np.pi*31*t)))+.10*derit(d,340,420)
def ruang(x,d,k): t=T(d); h=hp(W(d)*np.exp(-t*6.9/d),250); h[:int(.004*SR)]=0; h/=np.sqrt((h**2).sum()); return x+k*lp(fftconvolve(x,h)[:len(x)],5200)
BUS={k:np.zeros((N,2),F32) for k in("gerak","perangkat","suasana","dialog")}; MAN=[]
def t(w,n,g,pan=0,bus="gerak",nama=None,jauh=None):
  x=S[n]() if isinstance(n,str) else n; x=x/max(1e-9,np.abs(x).max())*g
  if jauh: x=lp(x,jauh)
  k=int(round(w*SR)); x=x[:max(0,N-k)]; B=BUS[bus]; l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4); B[k:k+len(x),0]+=(x*l*1.2).astype(F32); B[k:k+len(x),1]+=(x*r*1.2).astype(F32); MAN.append([round(w,3),nama or (n if isinstance(n,str) else "bunyi"),round(g,3),bus])
# langkah kaki dari data gerak film
SENYAP=[(84,96),(139,146)]
for w,n,x,z,d in J:
  if any(a<=w<b for a,b in SENYAP): continue
  lor=z<-1.7; g=.085 if d<.42 else .070; g*=.75 if (45<=w<53 or 174<=w<182) else 1; t(w,"sol",g*(1.15 if lor else 1),max(-.5,min(.5,x*.3)),nama="langkah "+n,jauh=2600 if 45<=w<53.4 else None)
# I
aduk=lp(bp(W(2.6),300,1700)*(.5+.5*np.sin(2*np.pi*.83*T(2.6)))**2+butir(2.6,26,lambda:S["tetes"]()[:4000])*.5,2600)*np.minimum(1,(2.6-T(2.6))/.2); t(0,aduk,.075,-.2,nama="mengaduk mi"); t(2.62,"tik",.12,-.2)
t(10.2,"napas",.03,-.1);t(13.6,"kain",.03,-.1);t(13.95,"tetes",.10,-.2)
t(18.15,"kain",.05);t(18.4,geserk(.25,700,3200),.05,.1);t(21.02,"plastikjatuh",.17,.2);t(21.9,"cicit",.065,.2);t(22.0,geserk(.3),.07,.2)
gt=butir(.95,20,lambda:S["kaleng"]()[:2600]); t(31.05,gt*np.linspace(.2,1,len(gt))**1.5,.055,.25,nama="kaleng bergetar"); t(32.545,"kaleng",.34,.2);t(32.55,"plastikjatuh",.42,.2);t(32.76,"kaleng",.12,.2);t(32.95,"kaleng",.05,.2);t(33.7,S["lonceng"](),.045,.4,nama="lonceng")
t(37.45,"kaleng",.05,.1);t(37.6,"plastikjatuh",.05,.1);t(38.9,S["lonceng"](2480),.075,.25,nama="lonceng");t(39.62,dengus(),.05,.25,nama="Oyen mengendus");t(40.17,dengus(),.045,.25);t(42.2,S["lonceng"](2860),.07,.2,nama="lonceng");t(42.52,dengus(),.05,.2);t(42.75,dengus(),.05,.2);t(43.4,"kain",.05)
# II
t(47.35,bangku(1.15),.16,.1,nama="bangku diseret",jauh=3600);t(49.20,"tokplastik",.20,.2,jauh=4200);t(49.45,"tokplastik",.17,.2,jauh=4200);t(50.12,geserk(.5,500,3000),.11,.2,nama="usap bangku");t(50.62,"cakar",.06,.3);t(51.0,"tokplastik",.08,.25);t(51.05,S["lonceng"](),.055,.25,nama="lonceng")
t(55.3,derit(.7,150,230),.025,-.3,nama="engsel");t(56.2,"selot",.10,-.3);t(56.22,"bugh",.12,-.3);t(57.6,"kain",.04);t(58.12,"kaleng",.07,0);t(59.95,geserk(.65,300,1500),.045,0,nama="gelas digeser")
t(65.4,pita(.6),.05,.3,nama="pita terseret");t(66.0,pita(.8),.045,.25);t(66.75,S["lonceng"](),.05,.2,nama="lonceng");t(67.62,"cakar",.05,.2);t(67.97,"sol",.05,.25);t(68.0,S["lonceng"](),.07,.25,nama="lonceng");t(68.7,pita(2.9)*np.linspace(1,.25,int(2.9*SR)),.085,.45,nama="pita menyapu ubin")
for i in range(5): t(68.7+i*.5,S["lonceng"](),.05*(1-.17*i),.3+.08*i,nama="lonceng")
for i in range(22): t(68.2+i*.145,"cakar",.022*(1-i*.035),.25+.02*i,nama="kaki Oyen")
t(69.8,geserk(1.6,900,4200),.025,.6,nama="tirai plastik")
t(74.7,"tetes",.04,-.1);t(78.0,"tok",.21,-.1);t(78.25,"tok",.17,-.1);t(78.875,geserk(.42,500,3200),.12,-.05,nama="buku jari menggesek meja");t(81.0,servo(2.65),.045,.5,"perangkat","motor kamera")
t(92.05,"tik",.24,0,nama="sendok jatuh");t(92.17,"tik",.13,.05);t(92.26,"tik",.07,.05)
t(97.1,"klik",.17,.15,"perangkat");t(100.5,"kain",.022);t(104.25,"klik",.11,.15,"perangkat");t(105.8,"klik",.11,.15,"perangkat");t(98.2,"napas",.03,0);t(107.4,S["napas"](.9),.03);t(113.8,S["napas"](.8),.028)
t(115.75,"klik",.12,-.4,"perangkat");t(119.6,"klik",.10,-.4,"perangkat")
# III
t(124.5,coret(3.4),.035,.05,nama="pulpen di struk");t(128.45,coret(.95),.055,.05,nama="coretan");t(124.05,butir(.35,20,lambda:bp(W(.03),1800,7000)*env(.03,.001,.007)),.05,.1,nama="kertas kusut");t(129.65,derit(1.0,420,640),.030,.25,nama="kaki layar")
t(131.1,roda(2.25,(.5,1.25,1.75)),.13,-.1,nama="roda kursi melintas nat");t(133.35,"bugh",.10,-.25);t(134.12,"selot",.30,-.2);t(137.48,"sakelar",.24,-.45)
t(140.6,derit(.5,300,430),.05,-.25,nama="kursi mengendap");t(140.7,roda(.4),.03,-.25);t(141.6,S["napas"](.6),.03)
t(146.4,"sakelar",.24,-.45);t(148.55,roda(1.95,(.45,1.0,1.5)),.12,-.1,nama="roda kursi melintas nat");t(150.5,"tokplastik",.05,-.1);t(153.0,"klik",.12,.15,"perangkat");t(158.4,kulit(2.3),.022,.2,nama="ibu jari menggosok layar");t(159.7,S["lonceng"](),.010,.6,nama="lonceng jauh",jauh=2600)
t(162.3,S["kain"](1.1),.06,-.1);t(163.5,S["kain"](.9),.05,-.1);t(167.2,"selot",.035,-.1);t(167.75,"selot",.03,-.1);t(170.8,S["kain"](.35),.03)
# IV
for w in(174.8,177.95,181.05,186.9,194.8,209.9,226.1,266.4,268.6,273.0,281.4,313.4): t(w,"tetes",.075 if w<182 or 265<w<275 else .04,.5,nama="tetes AC ke ember")
t(176.9,"sol",.055,-.35,nama="langkah batal di luar",jauh=900);t(177.5,geserk(.5,250,900),.035,-.35,nama="gesek di luar",jauh=1000)
t(182.85,"klik",.12,-.4,"perangkat");t(185.32,"klik",.10,-.4,"perangkat");t(182.3,"kain",.03,-.4);t(186.1,"kain",.03,-.3)
x=S["lonceng"]();x[int(.09*SR):]*=np.exp(-T(len(x)/SR)[:len(x)-int(.09*SR)]/.02);t(191.35,x,.05,.6,nama="lonceng separuh",jauh=3000);t(191.2,pita(.4),.045,.6,nama="pita tersentak",jauh=5000)
t(199.35,geserk(.62,250,1500),.09,-.35,nama="rel laci");t(200.35,"tik",.03,-.35);t(200.55,"kain",.03,-.3);t(201.0,"klik",.09,-.3,"perangkat");t(202.4,S["napas"](.35),.04,-.2);t(205.45,geserk(.5,220,1100),.06,-.35,nama="laci ditutup pinggul");t(205.95,"bugh",.06,-.35)
t(210.6,S["napas"](.55),.035);t(211.45,"busa",.09,-.1,nama="telapak menempel kaca",jauh=1200);t(211.6,kulit(3.0),.05,-.08,nama="kulit terseret di kaca",jauh=2200)
for w in(216.1,217.6,220.6): t(w,"klik",.12,.15,"perangkat")
t(216.9,"tokplastik",.05,0,nama="senter ditaruh");t(231.0,"tokpintu",.46,.05);t(231.25,"tokpintu",.38,.05);t(231.875,geserk(.45,240,1500),.19,.05,nama="gesekan di pintu",jauh=1900);t(231.1,S["napas"](.3),.05,-.1);t(234.0,"kain",.045)
t(244.1,"tok",.05,-.15,nama="punggung kena meja");t(247.4,"kain",.03,-.2);t(270.5,S["napas"](.8),.03,-.1);t(271.62,lp(S["napas"](.18),900),.03,.1,nama="B menelan ludah")
for w in(287.3,289.6,291.9): t(w,"klik",.13,.15,"perangkat")
t(295.4,S["napas"](.45),.05,0)
# V
t(301.35,geserk(.62,500,3000),.15,.05,nama="kisi digeser");t(301.97,"selot",.06,.05);t(309.7,"kain",.025);t(316.9,S["napas"](.7),.03,-.1);t(324.9,S["napas"](.5),.022,.1)
x=S["lonceng"](2050);x[int(.07*SR):]*=np.exp(-T(len(x)/SR)[:len(x)-int(.07*SR)]/.03);t(325.45,x,.12,.2,nama="lonceng tercekik")
t(327.35,"selot",.30,-.05);t(327.95,derit(1.3,140,250),.06,-.1,nama="engsel pintu");t(329.35,"tokplastik",.08,-.35,nama="pintu kena ganjal");t(328.82,meong(),.085,.15,nama="Oyen tertahan");t(329.6,pita(1.0),.05,.15);t(333.2,pita(.6),.06,.2);t(336.75,geserk(.45,250,1500),.12,-.35,nama="rel laci");t(337.55,"tik",.05,-.3,nama="pisau diambil")
t(343.6,pita(.8),.04,.0);t(344.3,S["lonceng"](),.05,0,nama="lonceng")
for i in range(9): t(351.32+i*.075,"cakar",.09,.05-.03*i,nama="Oyen kaget")
t(351.35,S["lonceng"](),.12,0,nama="lonceng")
for i in range(26): t(352.0+i*.115,"cakar",.075,-.1,nama="Oyen lari")
for i in range(9): t(351.8+i*.36,S["lonceng"](2480+R.integers(-60,60)),.10,-.1,nama="lonceng")
t(351.7,pita(3.2),.12,-.05,nama="pita terseret kencang")
# VI
t(355.05,"bugh",.10,-.25,nama="bahu kena kusen");t(355.35,roda(4.2,(.6,1.5,2.4,3.1)),.15,-.05,nama="roda ditarik pita");t(355.6,pita(1.6),.06,0);t(358.9,"bugh",.10,-.1,nama="lutut turun");t(359.75,geserk(.25,300,1600),.08,-.1,nama="roda ditahan");t(359.7,"tokplastik",.10,-.05);t(361.0,geserk(.17,1200,6000),.06,.05);t(361+4/24,"putus",.36,.05,nama="pita putus");t(361.24,S["lonceng"](2700),.13,.15,nama="lonceng bebas");t(361.4,S["napas"](.25)*1,.05,.2,nama="Oyen lega");t(361.72,"busa",.24,-.1);t(361.95,"bugh",.22,0,nama="B rebah");t(361.9,"kain",.08,0);t(361.6,roda(1.7),.09,.25,nama="kursi terdorong");t(362.68,"pisau",.20,.1,nama="pisau jatuh di alas");t(362.84,"pisau",.05,.1)
t(363.3,"kain",.05);t(364.6,S["napas"](.5),.035);t(365.5,S["napas"](.4),.028)
# VII
t(367.0,"kain",.045,0);t(369.6,S["kain"](.7),.06);t(370.5,"kain",.06);t(371.2,S["lonceng"](),.03,.3,nama="lonceng");t(371.6,roda(.8),.030,.35,nama="kursi berputar");t(376.2,hp(res(.3,[(100,1,.08),(200,.6,.05)],.002),60),.035,0,"perangkat","lampu meredup")
for i in range(4): t(373.4+i*.8,S["lonceng"](),.035,.2-.12*i,nama="lonceng")
t(376.9,S["kain"](.5),.06,-.1);t(378.2,S["lonceng"](),.07,-.2,nama="lonceng");t(378.4,S["kain"](.6),.06,-.1);t(379.6,"kain",.07,-.1);t(380.6,S["kain"](.5),.10,0,nama="kemeja menutup lensa")
t(396.9,"kain",.05,.1);t(400.95,bangku(2.9),.20,-.25,nama="bangku diseret");t(403.75,"bugh",.08,-.25,nama="B duduk");t(405.4,bangku(.8),.15,-.25,nama="bangku digeser");t(407.45,bangku(1.4),.16,-.15,nama="bangku digeser");t(411.6,S["lonceng"](),.04,-.2,nama="lonceng Oyen duduk")
def kotak(x): return np.tanh(bp(x,250,4300,2)*2.2)/2.2
t(413.75,kotak(S["tok"]()),.15,.1,"perangkat","ketukan A dari speaker");t(414.0,kotak(S["tok"]()),.12,.1,"perangkat","ketukan A dari speaker");t(414.625,geserk(.42,500,3000),.14,-.12,nama="gesekan B di bangku")
# suasana
def st(f,d): return np.stack([f(W(d)),f(W(d))],1)
def norm(x): return x/np.sqrt((x**2).mean())
def bus(a,b,x,g,f=.35): i,j=int(a*SR),min(N,int(b*SR)); n=j-i; x=x[:n]; e=np.minimum(1,np.minimum(np.arange(n)/(f*SR+1),np.arange(n)[::-1]/(f*SR+1))); BUS["suasana"][i:j]+=((x.T*e).T*g).astype(F32)
def ulang(x,d): return np.tile(x,(int(d*SR)//len(x)+1,1))[:int(d*SR)]
L=20.0; fz=int(1.0*SR)
def loop(x): y=x[:-fz].copy(); w=np.linspace(0,1,fz)[:,None]; y[:fz]=y[:fz]*w+x[-fz:]*(1-w); return y
ac=loop(norm(st(lambda x:bp(x,140,900),L)+.35*st(lambda x:bp(x,1500,5200),L)*.4)); tt=T(L); h=sum(g*np.sin(2*np.pi*f*tt+i) for i,(f,g) in enumerate([(50,1),(100,.8),(150,.35),(200,.3),(300,.12)]))*(1+.05*np.sin(2*np.pi*.35*tt)); komp=loop(norm(np.stack([h,h*.93],1)+st(lambda x:bp(x,90,480),L)*.75)); hj=norm(st(lambda x:bp(x,1100,7000),L)); lampu=loop(norm(np.stack([np.sin(2*np.pi*100*tt)+.4*np.sin(2*np.pi*300*tt)+.2*np.sin(2*np.pi*700*tt)]*2,1)+st(lambda x:hp(x,5000),L)*.15))
bus(0,416.5,ulang(ac,416.5),.0062,.6);bus(0,137.5,ulang(lampu,137.5),.0011,.1);bus(146.4,416.4,ulang(lampu,270),.0011,.1)
bus(0,265.02,ulang(komp,265.02),.0105,.12);bus(351.0,418.0,ulang(komp,67),.0105,.5);bus(0,30,ulang(loop(hj),30),.0052,3);bus(26,416,ulang(loop(hj),390),.0013,3)
m=norm(np.stack([lp(np.sin(2*np.pi*np.cumsum(np.interp(T(.55),[0,.55],[48,17]))/SR)*np.exp(-T(.55)/.22),200)]*2,1)); bus(265.0,265.55,m,.03,.01)
m=np.interp(T(1.6),[0,.12,.5,1.6],[.2,1.5,1,.4]); y=lp(np.sin(2*np.pi*np.cumsum(np.interp(T(1.6),[0,.35,1.6],[16,49,50]))/SR)*m+W(1.6)*.35*m,420); t(351.0,y,.17,.35,"perangkat","kompresor menyala"); t(350.99,"bugh",.15,.35,"perangkat","kompresor tersentak")
e=np.interp(np.arange(0,N,480)/SR,[0,84,84.1,96,96.1,264.9,265.2,351,351.1,363,363.4,366.8,368,416,418,418.01,420],[1,1,1,1,1,1,1.12,1.12,1,1,.55,.55,1,1,.0,0,0]); BUS["suasana"]*=np.repeat(e,480)[:N,None].astype(F32)
# ruang per lokasi: (mulai, akhir, gema, kadar)
BG=[(0,16,.28,.20),(16,45,.46,.30),(45,55,.40,.26),(55,64,.28,.20),(64,72,.46,.32),(72,84,.28,.20),(84,131,.28,.20),(131,190,.28,.20),(190,199,.44,.24),(199,326,.28,.20),(326,354,.44,.28),(354,420,.28,.20)]
def setiap(B,k0=1):
  O=np.zeros_like(B)
  for a,b,d,k in BG:
    i,j=int(a*SR),int(b*SR); x=np.concatenate([B[i:j],np.zeros((int(.6*SR),2),F32)]); y=np.stack([ruang(x[:,c],d,k*k0) for c in(0,1)],1); e=min(N,i+len(y)); O[i:e]+=y[:e-i].astype(F32)
  return O
for d in Q["dialog"]:
  x,_=sf.read(D/"audio/dialog"/f"{d['id']}.wav"); s=d["suara"]; g=1.0; pan=-.10 if d["siapa"]=="A" else .10
  if s=="B-P": x=np.concatenate([x,np.zeros(4800)]); x=lp(x,2000,2)*1.0+lp(x,480)*.45; g=1.28; pan=.12
  elif s=="B-K": x=lp(x,4600,2); g=1.08
  elif s=="A-PA":
    x=np.concatenate([x,np.zeros(int(.5*SR))]); q=np.tanh(bp(x,420,3300)*2.6)/2.6; q=ruang(q,.5,.5); dl=int(.092*SR); y=x.copy(); y[dl:]+=lp(q,2800)[:-dl]*.42; x=y
  elif s=="A-M": x=np.tanh(bp(x,250,4300,2)*3)/2.6; g=1.25; pan=.12
  if d["id"]=="D41":
    m=np.clip((np.arange(len(x))/SR-.0)/.6,0,1); x=lp(x,4600)*(1-m)+x*m
  if d["id"] in("D52",): x=ruang(np.concatenate([x,np.zeros(int(.5*SR))]),.6,.42)
  if d["id"]=="D45": g=1.2
  k=int(round(d["mulai"]*SR)); x=(x*g*.92)[:N-k]; p=pan; BUS["dialog"][k:k+len(x),0]+=(x*np.cos((p+1)*np.pi/4)*1.35).astype(F32); BUS["dialog"][k:k+len(x),1]+=(x*np.sin((p+1)*np.pi/4)*1.35).astype(F32)
BUS["dialog"]=setiap(BUS["dialog"],.55); BUS["gerak"]=setiap(BUS["gerak"]); BUS["perangkat"]=setiap(BUS["perangkat"],.5)
a=np.abs(BUS["dialog"]).max(1); q=np.convolve(a[::48],np.ones(120)/120,"same"); q=np.repeat(np.clip(q/.05,0,1),48)[:N]; q=np.pad(q,(0,N-len(q))).astype(F32); BUS["suasana"]*=(1-.30*q)[:,None]; mix=sum(BUS.values()).astype(np.float64)
def lufs(x):
  y=sosfilt(np.array([[1.53512485958697,-2.69169618940638,1.19839281085285,1,-1.69065929318241,.73248077421585]]),x,axis=0); y=sosfilt(np.array([[1,-2,1,1,-1.99004745483398,.99007225036621]]),y,axis=0); n=int(.4*SR); c=np.concatenate([[0],np.cumsum((y**2).sum(1))]); i=np.arange(0,len(y)-n,n//4); z=(c[i+n]-c[i])/n; l=-.691+10*np.log10(z+1e-12); g=z[l>-70]; r=-.691+10*np.log10(g.mean())-10; return -.691+10*np.log10(z[(l>-70)&(l>r)].mean())
G=10**((-16-lufs(mix))/20)
def batas(x,c=.80): p=np.abs(resample_poly(x,4,1,axis=0)).max(1).reshape(-1,4).max(1); g=np.minimum(1,c/np.maximum(p,1e-9)); w=int(.004*SR); return x*uniform_filter1d(minimum_filter1d(g,2*w+1),2*w+1)[:,None]
mix=batas(mix*G); mix[419*SR:]=0; n=int(.05*SR); mix[419*SR-n:419*SR]*=np.linspace(1,0,n)[:,None]; tp=20*np.log10(np.abs(resample_poly(mix,4,1,axis=0)).max()); assert mix.shape==(20_160_000,2)
sf.write(D/"audio/mix.wav",mix,SR,subtype="PCM_16"); P=(D/"_kerja"/"stem"); P.mkdir(parents=True,exist_ok=True)
for k,x in BUS.items(): sf.write(P/f"{k}.flac",np.clip(x*G,-1,1),SR,subtype="PCM_16")
with open(D/"audio/daftar-bunyi.csv","w",newline="",encoding="utf8") as f: w=csv.writer(f); w.writerow(["detik","bunyi","keras","stem"]); w.writerows(sorted(MAN))
print("LUFS",round(lufs(mix),2),"puncak",round(tp,2),"dBTP, bunyi",len(MAN),"| detik terakhir",round(float(np.abs(mix[419*SR:]).max()),6)); dl=BUS["dialog"]*G; ot=(BUS["gerak"]+BUS["perangkat"]+BUS["suasana"])*G
for d in Q["dialog"]:
  i,j=int(d["mulai"]*SR),int(d["akhir"]*SR); a,b=[np.sqrt((x[i:j]**2).mean()) for x in(dl,ot)]
  if d["id"][0]=="D" and 20*np.log10(a/b)<10: print(" tipis",d["id"],round(20*np.log10(a/b),1),"dB")
mono=mix.mean(1); print("mono/stereo dialog",round(float(np.sqrt((dl.mean(1)**2).mean())/np.sqrt((dl**2).mean())),2))
