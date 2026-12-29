/* © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md */
// LAKON: gerak dari pose kunci lewat pegas orde dua (ancang-ancang, lewat sedikit, tenang).
// Urutan tubuh: mata -> kepala -> dada -> tangan. Kaki menapak, panggul mencari keseimbangan di atas kaki.
import {T,V,cl,mix,S,PI,ease,ns} from './mesin.js';import {BENTUK} from './karakter.js';
const DT=1/120,lerp3=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k),sudut=a=>Math.atan2(Math.sin(a),Math.cos(a));
/* pegas orde dua: f frekuensi (Hz), z redaman, r respons awal (negatif = ancang-ancang) */
class Pegas{constructor(n,f,z,r){this.k1=z/(PI*f);this.k2=1/((2*PI*f)**2);this.k3=r*z/(2*PI*f);this.y=null;this.v=Array(n).fill(0);this.x=null}
 maju(x){if(!this.y){this.y=x.slice();this.x=x.slice();return this.y}const k2=Math.max(this.k2,DT*DT/2+DT*this.k1/2,DT*this.k1);for(let i=0;i<x.length;i++){const xd=(x[i]-this.x[i])/DT;this.y[i]+=DT*this.v[i];this.v[i]+=DT*(x[i]+this.k3*xd-this.y[i]-this.k1*this.v[i])/k2}this.x=x.slice();return this.y}
 paksa(y){this.y=y.slice();this.v.fill(0);this.x=y.slice()}}
/* posisi pergelangan di badan istirahat [x keluar, y, z depan], jari, telapak, bentuk, arah siku */
export const POSE={
 gantung:[[.295,.585,.05],[.1,-1,.22],[-1,-.05,.25],'santai',[.55,-.2,-1]],
 titip:[[.085,.695,.325],[-1,-.3,.12],[.1,.45,-1],'rata',[1,-.55,-.35]],jinjing:[[.075,.715,.31],[0,-1,.12],[-1,0,.1],'genggam',[1,-.55,-.35]],
 sodor:[[.2,.88,.44],[-.02,.12,1],[-.25,1,-.1],'buka',[.7,-1,-.3]],jelas:[[.33,.86,.33],[.4,.15,.9],[-.15,1,-.1],'buka',[.7,-1,-.4]],
 diri:[[.12,.87,.265],[-1,.22,.03],[0,.1,-1],'rata',[1,-.75,.05]],tengkuk:[[.33,1.2,-.1],[-.75,.55,-.4],[-.4,-.1,.9],'lentik',[1,.1,-.1]],
 panggil:[[.26,.95,.42],[-.05,.2,1],[0,-1,.2],'buka',[.8,-1,-.2]],panggil2:[[.24,.9,.38],[-.05,-.35,.9],[0,-.9,-.35],'genggam',[.8,-1,-.2]],
 persil:[[.33,.8,.42],[.25,-.12,1],[-.15,1,.15],'buka',[.8,-1,-.3]],/* film CCTV */
 dada:[[.10,.80,.285],[-.95,.28,.05],[0,.05,-1],'rata',[1,-.6,-.1]],dadaKanan:[[.02,.86,.275],[-1,.15,.05],[0,.05,-1],'rata',[1,-.7,-.05]],tenang:[[.20,.66,.40],[-.05,-.12,1],[0,-1,.12],'buka',[.8,-.6,-.4]],
 pisauTurun:[[.33,.60,.10],[.05,-1,.25],[-1,0,.2],'genggam',[.6,-.3,-1]],pisauAngkat:[[.24,.80,.36],[-.12,-.02,1],[-1,-.1,-.1],'genggam',[.9,-.8,-.4]],pisauTinggi:[[.19,1.05,.42],[-.2,.12,1],[-.9,-.3,-.1],'genggam',[1,-.55,-.3]],
 lutut:[[.20,.52,.34],[-.05,-.6,.8],[0,-.8,-.5],'paha',[1,-.2,-.5]],lap:[[.14,1.17,.36],[-.65,.72,-.1],[-.1,.1,-1],'rata',[1,-.6,0]],sambar:[[.42,.86,.30],[.45,.1,.9],[0,-1,.2],'buka',[.8,-.5,-.6]],dorong:[[.20,.86,.44],[-.02,.55,.85],[0,-.8,.6],'buka',[.9,-.7,-.4]],
 punggung:[[.12,.62,-.27],[-1,-.15,-.1],[0,0,-1],'santai',[1,-.1,.1]],pegangGelas:[[.16,.80,.40],[-.35,.1,1],[-1,0,-.2],'pegang',[.9,-.8,-.3]],pipi:[[.205,1.19,.30],[-.15,1,-.05],[-.55,0,-.85],'rata',[1,-.5,-.1]],lihatTapak:[[.13,.98,.40],[-.25,.95,.15],[0,.2,-1],'buka',[.9,-.9,-.2]],ketuk:[[.17,1.10,.42],[-.1,.55,.85],[-.2,-.8,.5],'kepal',[.9,-.7,-.3]],gigit:[[.10,1.10,.42],[-.6,.35,-.6],[-.5,-.2,-.8],'pegang',[1,-.5,.1]],ajak:[[.24,.62,.44],[-.1,-.25,1],[-.2,.9,.2],'buka',[.8,-.7,-.4]],saku:[[.27,.60,.10],[-.15,-1,.25],[-1,0,.1],'santai',[.7,-.2,-1]],telinga:[[.30,1.24,.05],[-.05,1,.12],[-1,0,.1],'rata',[1,-.3,-.2]],kepalKe:[[.17,.86,.33],[-.35,.5,.6],[-.6,-.1,-.7],'kepal',[.9,-.8,-.2]],
 siap:[[.27,.68,.2],[-.05,-.6,.8],[-.5,-.6,0],'santai',[.7,-.4,-.9]]};
export class Aktor{
 constructor(r,o){this.r=r;this.o=o;this.K={};this.L=[];this.lutut={};this.bahu={};this.seed=o.seed||1;this.bentukKaki={}}
 /* L = tangan/kaki KIRI anatomis (s=+1), R = KANAN (s=-1) */
 k(ch,t,v,x={}){ch={L:'ka',R:'ki',kL:'kka',kR:'kki'}[ch]||ch;(this.K[ch]??=[]).push([t,v,x]);return this}
 nilai(ch,t,d){const L=this.K[ch];let v=d;if(L)for(const q of L)if(t>=q[0])v=q[1];return v}
 kunci(ch,t){const L=this.K[ch];let q=null;if(L)for(const z of L)if(t>=z[0])q=z;return q}
 /* langkah: kaki s angkat di t0, mendarat di t1 */
 langkah(s,t0,t1,x,z,yaw,o={}){this.L.push({s,t0,t1,x,z,yaw,...o});return this}
 /* berjalan dari titik ke titik: langkah bergantian, terakhir merapat */
 /* rute berbelok: titik-titik jalan, langkah dibagi rata sepanjang garis mulus */
 rute(t0,W,yawAkhir,o={}){const c=new T.CatmullRomCurve3(W.map(p=>V(p[0],0,p[1])),false,'centripetal'),D=c.getLength(),n=o.n||Math.max(2,Math.round(D/(o.L||.38))),T_=o.T||.46;let s=o.s||-1;const p=V(0,0,0),g=V(0,0,0);for(let i=1;i<=n+1;i++){const u=Math.min(1,i/n),ak=i>=n;c.getPointAt(u,p);c.getTangentAt(Math.min(1,u*.97+.03),g);const yw=ak&&yawAkhir!=null?yawAkhir:Math.atan2(g.x,g.z),L=t0+T_*i;this.langkah(s,L-T_*.9,L,p.x+s*.075*Math.cos(yw),p.z-s*.075*S(yw),yw+s*(i>n?.1:.045),{h:o.h??(i>n?.05:.075),pra:T_*.46,per:T_*.32});s=-s}return t0+(n+1)*T_}
 jalan(t0,p0,p1,yawAkhir,o={}){const dx=p1[0]-p0[0],dz=p1[1]-p0[1],D=Math.hypot(dx,dz),yw=Math.atan2(dx,dz),n=o.n||Math.max(2,Math.round(D/.38)),T=o.T||.46;let s=o.s||-1;for(let i=1;i<=n+1;i++){const u=Math.min(1,i/n),ak=i>=n,y=ak?yawAkhir:yw,c=Math.cos(yw),q=-Math.sin(yw),cc=Math.cos(y),qq=-Math.sin(y),L=t0+T*i;this.langkah(s,L-T*.9,L,p0[0]+dx*u+s*.075*(ak?cc:c),p0[1]+dz*u+s*.075*(ak?qq:q),y+s*(i>n?.1:.045),{h:i>n?.05:.075,pra:T*.46,per:T*.32});s=-s}return t0+(n+1)*T}
 /* iring: jalur badan yang mengalir di atas rangkaian langkah. Titik singgahnya saat tumit mendarat, kecepatannya bersambung */
 susun(){const L=[...this.L].sort((a,b)=>a.t1-b.t1),pos={'-1':[this.o.awal[-1][0],this.o.awal[-1][1]],1:[this.o.awal[1][0],this.o.awal[1][1]]},G=[];let g=null;const mid=()=>[(pos[-1][0]+pos[1][0])/2,(pos[-1][1]+pos[1][1])/2];
  for(const l of L){const a=l.t0-(l.pra??.13);if(!g||a>g.W[g.W.length-1].t+.12){g={W:[{t:a,p:mid(),sep:0,s:-l.s}]};G.push(g)}pos[l.s]=[l.x,l.z];g.W.push({t:l.t1,p:mid(),sep:Math.hypot(pos[-1][0]-pos[1][0],pos[-1][1]-pos[1][1]),s:l.s})}
  for(const g of G){const W=g.W;const z=W[W.length-1];W.push({t:z.t+.16,p:z.p,sep:0,s:-z.s});for(let k=0;k<W.length;k++){const a=W[k-1],b=W[k+1];W[k].m=a&&b&&k<W.length-2?[(b.p[0]-a.p[0])/(b.t-a.t),(b.p[1]-a.p[1])/(b.t-a.t)]:[0,0];W[k].jt=k===0||k>=W.length-1?0:(()=>{const hb=Math.max(0,Math.sqrt(Math.max(0,W[k].sep**2-.15**2))/2-.03);return Math.max(0,.4925-(.106+Math.sqrt(.4042**2-Math.min(.3,hb)**2)))})()}g.a=W[0].t;g.b=W[W.length-1].t}
  this.G=G}
 iring(t){const g=this.G.find(g=>t>=g.a&&t<g.b);if(!g)return null;const W=g.W;let k=0;while(k<W.length-2&&t>=W[k+1].t)k++;const A=W[k],B=W[k+1],d=B.t-A.t,u=(t-A.t)/d,u2=u*u,u3=u2*u,h=i=>(2*u3-3*u2+1)*A.p[i]+(u3-2*u2+u)*d*A.m[i]+(-2*u3+3*u2)*B.p[i]+(u3-u2)*d*B.m[i];
  const c2=Math.cos(PI*u)**2,lg=w=>cl((Math.sqrt(Math.max(0,w.sep**2-.15**2)))/.36),amp=mix(lg(A),lg(B),ease(u)),am=k===0?lg(B):k===W.length-2?lg(A):Math.max(lg(A),lg(B));
  return{p:[h(0),h(1)],turun:(u<.5?A.jt:B.jt)*c2,sisi:A.s*.021*S(PI*u)*(k===0||k===W.length-2?.5:1),puntir:-A.s*Math.cos(PI*u)*amp,roll:-A.s*.04*S(PI*u)*am,ayun:A.s*Math.cos(PI*u)*amp,w:ease((t-g.a)/.3)*ease((g.b-t)/.3)}}
 /* tapak khusus (berlutut, rebah): dicampur dengan rencana langkah */
 kaki(s,t){const L=this.K[s<0?'kki':'kka'];if(!L)return this.kaki0(s,t);let cur=null;const w=z=>typeof z==='function'?z(t):z;for(const[a,v,x]of L){if(t<a)break;const u=ease((t-a)/(x.d||.45)),dari=cur||this.kaki0(s,t);let ke=v?{ayun:null,jinjit:0,pitch:0,yaw:0,lutut:null,...w(v)}:this.kaki0(s,t);if(u>=1){cur=ke;continue}const ar=u*(1-u)*4*(x.h??.04),fy=dari.yaw+sudut(ke.yaw-dari.yaw)*u,lu=(q,k)=>q.lutut||[S(k)*1,0,Math.cos(k)*1];cur={p:[mix(dari.p[0],ke.p[0],u),mix(dari.p[1],ke.p[1],u)+ar,mix(dari.p[2],ke.p[2],u)],yaw:fy,pitch:mix(dari.pitch,ke.pitch,u),jinjit:mix(dari.jinjit||0,ke.jinjit||0,u),ayun:null,lutut:dari.lutut||ke.lutut?lerp3(lu(dari,fy),lu(ke,fy),u):null}}return cur||this.kaki0(s,t)}
 kaki0(s,t){const P=this.o.awal[s];let p=[P[0],0,P[1]],yaw=P[2];for(const z of this.L){if(z.s!==s)continue;const pra=z.pra??.13,per=z.per??.10,jr=Math.hypot(z.x-p[0],z.z-p[2]),g=cl(jr/.36);
   if(t<z.t0-pra)break;
   if(t<z.t0){/* tumit terangkat */const u=ease((t-z.t0+pra)/pra);return{p,yaw,pitch:.62*g*u,jinjit:.62*g*u,ayun:null}}
   if(t<z.t1){const u=(t-z.t0)/(z.t1-z.t0),k=u*u*u*(10-15*u+6*u*u),h=(z.h||.07),dy=sudut(z.yaw-yaw),tu=1-ease((u-.14)/.46),dp=ease((u-.5)/.46),pt=.62*g*tu-.36*g*dp+(.18*g*S(PI*cl(u/.6))*(1-tu));return{p:[mix(p[0],z.x,k),h*1.05*S(PI*Math.pow(u,.7))**2*(.55+.45*g),mix(p[2],z.z,k)],yaw:yaw+dy*ease(u),pitch:pt,jinjit:.62*g*tu*(1-u),ayun:u}}
   if(t<z.t1+per){const u=ease((t-z.t1)/per);return{p:[z.x,0,z.z],yaw:z.yaw,pitch:-.36*g*(1-u),jinjit:0,ayun:null}}
   p=[z.x,0,z.z];yaw=z.yaw}return{p,yaw,pitch:0,jinjit:0,ayun:null}}
 /* hasil disimpan 120 pose per detik, mulai dari t0 */
 bake(t0,t1,ucap){this.susun();this.t0=t0;const r=this.r,N=Math.ceil((t1-t0)/DT)+2,tiap=1,hasil=[],o=this.o;this.K&&Object.values(this.K).forEach(L=>L.sort((a,b)=>a[0]-b[0]));
  const sBr=new Pegas(1,1.3,1,0),sW=new Pegas(1,1.75,1,0),sTg=new Pegas(1,2.0,1,0),sP0=new Pegas(3,5.5,.9,1.8),sP=new Pegas(3,o.fDuduk||2.1,.92,0),sPy=new Pegas(1,7,.9,1.2),sYaw=new Pegas(1,1.7,.95,0),sRoll=new Pegas(2,2.2,.8,0),sSp=new Pegas(3,1.75,.78,-.15),sK=new Pegas(3,2.3,.74,-.12),sMata=new Pegas(2,9,1,1),sMk=new Pegas(6,3.4,.95,.4),sSh=new Pegas(2,2.4,.7,0),sSr=new Pegas(3,1.5,.42,0),sKep=new Pegas(3,2.2,.5,0);
  const ST={};for(const s of[-1,1])ST[s]={p:new Pegas(3,o.fTangan||2.15,.74,-.25),d:new Pegas(6,2.5,.8,0),k:new Pegas(3,2,.9,0),j:new Pegas(19,3.6,.72,0),b:'santai',kn:0};
  let yawP=null,pv=null,kv=null;const q=new T.Quaternion(),E=new T.Euler();
  const sMr=new Pegas(3,o.fMiring||2.6,.85,0),sGl=new Pegas(1,1.9,.95,0);let hpos=null;for(let i=0;i<N;i++){const t=t0+i*DT,kl=this.kaki(-1,t),kr=this.kaki(1,t),K={'-1':kl,1:kr},A=ucap(t),nap=S(2*PI*t/(this.nilai('napasT',t,3.4))+this.seed)*.5+.5;
   /* --- panggul: tepat di antara kedua kaki, setinggi yang diizinkan kaki penumpu yang LURUS --- */
   const TG=.4925,PJ=.4042,bob=a=>a.ayun===null?1:1-.85*Math.min(ease(a.ayun/.22),ease((1-a.ayun)/.22)),wl=bob(kl),wr=bob(kr),jl=kl.ayun!==null||kr.ayun!==null;
   /* balik cara hitung: tengkurap + guling 180 = telentang */for(const[a]of(this.K.saklar||[]))if(t>=a&&t-DT<a&&sMr.y){const y=sYaw.y[0]-PI;sYaw.paksa([y]);yawP=y;sMr.paksa([-sMr.y[0],-sMr.y[1],sMr.y[2]]);sGl.paksa([sGl.y[0]-PI])}const gl=sGl.maju([this.nilai('guling',t,0)])[0];const mr=sMr.maju([...this.nilai('miring',t,[0,0]),this.nilai('kepIkut',t,.4)]).slice();const br=sBr.maju([this.nilai('berat',t,0)])[0],yt=kl.yaw+sudut(kr.yaw-kl.yaw)/2;yawP=yawP===null?yt:yawP+sudut(yt-yawP);const du0=this.nilai('duduk',t,null),dud=typeof du0==='function'?du0(t):du0,yw0=this.nilai('yawBadan',t,null);const yaw=sYaw.maju([yw0??yawP])[0],fx=S(yaw),fz=Math.cos(yaw);
   const ir=this.iring(t),wj=ir?ir.w:0,rx=fz,rz=-fx;let c0;{const m=ir?ir.p:[(kl.p[0]+kr.p[0])/2,(kl.p[2]+kr.p[2])/2],sm=(ir?ir.sisi:0)+br*.036;c0=[m[0]+rx*sm-fx*.006,0,m[1]+rz*sm-fz*.006]}
   const wD=sW.maju([dud?1:0])[0],dq=sP.maju(dud?(sP.akhir=dud):(wD>.02&&sP.akhir||[c0[0],TG,c0[2]]));const pel=V(mix(c0[0],dq[0],wD),0,mix(c0[2],dq[2],wD));
   const r0=sRoll.maju([-.05*br*(dud?0:1),0]),rr=[r0[0]+(ir?ir.roll:0),ir?ir.puntir*.15:0],pit=0;
   const qp=new T.Quaternion().setFromEuler(E.set(pit+mr[0],yaw+rr[1],rr[0]+mr[1],'YXZ')).multiply(new T.Quaternion().setFromAxisAngle(V(0,1,0),gl));
   /* tinggi: bandul terbalik yang mulus. Paling rendah saat kedua kaki terbuka, paling tinggi saat kaki penumpu tegak lurus */
   pel.y=mix(TG+sTg.maju([this.nilai('tinggi',t,0)])[0]-(ir?ir.turun:0),dq[1],wD);
   /* --- pandangan: mata dulu, kepala nyusul, dada paling belakang --- */
   const liat=this.nilai('lihat',t,null),lp=typeof liat==='function'?liat(t):liat;const kepP=hpos||V(pel.x,pel.y+.96,pel.z);let yL=0,xL=0;if(lp){const D=V(...lp).sub(kepP);yL=sudut(Math.atan2(D.x,D.z)-yaw);xL=-Math.atan2(D.y,Math.hypot(D.x,D.z))}
   const tN=Math.max(0,t-.0),tH=t-.07;const lb=this.nilai('lihat',tH,null),lh=typeof lb==='function'?lb(tH):lb;let yH=0,xH=0;if(lh){const D=V(...lh).sub(kepP);D.z+=(o.curi??1.25)*cl((Math.hypot(D.x,D.z)-.5)/1.2);yH=sudut(Math.atan2(D.x,D.z)-yaw);xH=-Math.atan2(D.y,Math.hypot(D.x,D.z))}
   const sp0=this.nilai('punggung',t,[0,0,0]),hd0=this.nilai('kepala',t,[0,0,0]);const maju=.05*wj;
   const sp=sSp.maju([sp0[0]+maju-.012*nap+.03*A,sp0[1]+cl(yH*.22,-.35,.35)-rr[1]*1.35,sp0[2]-rr[0]*1.5+.012*ns(t*.4,this.seed)]).slice();
   const mk=this.nilai('nod',t,0);const kp=sK.maju([hd0[0]+cl(xH*.75,-.5,.55)+.085*A+mk,hd0[1]+cl(yH*.74,-1.05,1.05),hd0[2]+.02*ns(t*.5,this.seed+4)]).slice();
   /* --- dada dan kepala di dunia --- */
   const P={pel:{p:pel,q:qp},sp:{x:sp[0],y:sp[1],z:sp[2]},napas:nap*2-1,kk:{},tg:{}};r.tulang(P);const qk=new T.Quaternion().setFromEuler(E.set(kp[0],yaw+kp[1],kp[2]-sp[2]*.25,'YXZ'));{const m=mr[2],Qy=new T.Quaternion().setFromAxisAngle(V(0,1,0),yaw),Qt=new T.Quaternion().setFromEuler(new T.Euler(mr[0]*m,0,mr[1]*m,'YXZ')).multiply(new T.Quaternion().setFromAxisAngle(V(0,1,0),gl));qk.premultiply(Qy.clone().invert()).premultiply(Qt).premultiply(Qy)}P.kep=qk;hpos=V(0,.33,0).applyQuaternion(qk).add(r.titik(0,1.12,0,V(0,0,0)));P.hp=hpos.clone();
   const mt=sMata.maju([cl(sudut(yL-kp[1])*1.0,-.46,.46),cl(-(xL-kp[0])*1.5,-.45,.45)]).slice();
   /* --- tangan --- */
   for(const s of[-1,1]){const kt=this.kunci(s<0?'ki':'ka',t)||[0,'gantung',{}],st=ST[s];let w,f,n,b,kut;const v=kt[1],opt=kt[2],um=t-kt[0];
    if(typeof v==='string'){const[a,ff,nn,bb,kk]=POSE[v];w=r.titik(s*a[0],a[1],a[2],V(0,0,0));const qd=r.arah(.95,q);f=V(s*ff[0],ff[1],ff[2]).applyQuaternion(qd);n=V(s*nn[0],nn[1],nn[2]).applyQuaternion(qd);kut=V(s*kk[0],kk[1],kk[2]).applyQuaternion(qd);b=bb;
     if(v==='gantung'){/* ayunan lengan berlawanan dengan kaki, dari irama yang sama */if(ir){const mj=-s*ir.ayun*.15;w.addScaledVector(V(fx,0,fz),mj);w.y+=Math.max(0,mj)*.3+Math.max(0,-mj)*.12}}else{w.y-=.045*A;w.addScaledVector(V(fx,0,fz),.03*A)}}
    else if(v.paha!=null){const L=r.J.lutut[s];const H=V(s*r.pg,0,0).applyQuaternion(qp).add(pel);const lt=st.lt||H;w=H.clone().lerp(lt,.8).add(V(s*.075,.1,-.03).applyQuaternion(qp));f=V(-s*.35,-.3,1).applyQuaternion(qp);n=V(0,-1,-.1);b='paha';kut=V(s*1.5,-.3,-.45).applyQuaternion(qp)}
    else{w=V(...(typeof v.w==='function'?v.w(t):v.w));f=V(...v.f);n=V(...v.n);b=v.b||'santai';kut=V(...(v.k||[s*.7,-1,-.3])).applyQuaternion(v.k?q.identity():qp)}
    const c=r.titik(0,.95,0,V(0,0,0)),qd=r.arah(.95,new T.Quaternion()),qi=qd.clone().invert(),lok=w.clone().sub(c).applyQuaternion(qi).toArray();if(st.kt!==kt&&st.akhir&&st.p.y)st.p.y=st.akhir.slice();st.kt=kt;const y=st.p.maju(lok).slice();const Y=V(...y).applyQuaternion(qd).add(c);
    /* pegang/tapak: makin lama makin tepat di titiknya */const tepat=typeof v!=='string'&&v.w?ease((um-.06)/(opt.d??.45)):0;if(tepat>0)Y.lerp(w,tepat);if(tepat>=1){st.p.paksa(lok)}st.akhir=Y.clone().sub(c).applyQuaternion(qi).toArray();
    const fl=f.clone().normalize().applyQuaternion(qi).toArray(),nl=n.clone().normalize().applyQuaternion(qi).toArray(),dd=st.d.maju([...fl,...nl]);const kv2=st.k.maju(kut.clone().normalize().applyQuaternion(qi).toArray());
    /* pergelangan tertinggal waktu tangan bergerak */const vl=V(...st.p.v),fd=V(dd[0],dd[1],dd[2]).addScaledVector(vl,-.09*(1-tepat));if(um>(opt.d||.22)*.6)st.b=b;
    const jr=[];for(let k=0;k<5;k++){const q0=this.kunci(s<0?'ki':'ka',t-.028*(k===4?.5:k)-.05)||[0,'gantung',{}],nm=typeof q0[1]==='string'?POSE[q0[1]][3]:(q0[1].b||(q0[1].paha!=null?'paha':'santai')),B=BENTUK[nm]||BENTUK.santai;if(k<4){for(let i=0;i<3;i++)jr[k*3+i]=B[k*3+i]+(.05*ns(t*.7+k*1.7,this.seed+s*9)+.1*(nm==='buka'||nm==='santai'?A:0)*-1)*(i?1:.7);jr[12+k]=B[12+k]*(1+(nm==='buka'?.5*A:0))}else for(let i=0;i<3;i++)jr[16+i]=B[16+i]}const jj=st.j.maju(jr).map((x,i)=>i<12?cl(x-(i%3?0:0),-.25,1.75):x);P.tg[s]={jari:jj,p:Y,f:fd.applyQuaternion(qd),n:V(dd[3],dd[4],dd[5]).applyQuaternion(qd),b:st.b,k:V(...kv2).applyQuaternion(qd)};P.kk[s]={p:V(...K[s].p),yaw:K[s].yaw,pitch:K[s].pitch,jinjit:K[s].jinjit||0,lutut:K[s].lutut};
    {const kk=K[s],H=V(s*r.pg,0,0).applyQuaternion(qp).add(pel),m=V(kk.p[0],kk.p[1]+.088,kk.p[2]),D=m.clone().sub(H),L=Math.min(D.length(),.4045),x=(r.LT**2-r.LS**2+L*L)/(2*L);D.normalize();const a=kk.lutut?V(...kk.lutut):V(S(kk.yaw)*.6,0,Math.cos(kk.yaw)*.6).add(V(0,0,1).applyQuaternion(qp)),pl=a.addScaledVector(D,-a.dot(D)).normalize();st.lt=H.addScaledVector(D,x).addScaledVector(pl,Math.sqrt(Math.max(0,r.LT**2-x*x)));this.lutut[s]=st.lt;this.bahu[s]=r.bahuIst(s)}}
   const sh=sSh.maju([this.nilai('bahu',t,0)+.008*nap,0]);P.bahu={'-1':sh[0],1:sh[0]};
   /* kain tertinggal */const now=[pel.x,pel.y,pel.z],vk=pv?now.map((x,j)=>(x-pv[j])/DT):[0,0,0];pv=now;const sr=sSr.maju([-vk[0]*.055,-vk[1]*.03,-vk[2]*.055]);P.seret=V(...sr);
   /* --- muka --- */const mkP=sMk.maju([this.nilai('senyum',t,.2),this.nilai('alis',t,0),this.nilai('alisNaik',t,0),this.nilai('kelopak',t,.1),this.nilai('melotot',t,0),0]);const kd=(this.K.kedip||[]).some(z=>t>=z[0]&&t<z[0]+.13),auto=(()=>{const z=t/2.9+this.seed*.37,f=Math.floor(z);return(z-f)*2.9<.12&&((f*7+this.seed)%3)!==1})();const kdv=(kd||auto)?1:0;
   P.f={smile:mkP[0],brow:mkP[1],lift:mkP[2]+.6*A,lid:mkP[3]+cl(mt[1]<0?-mt[1]*.25:0),pop:mkP[4],lx:mt[0],ly:mt[1],talk:A,big:A*.3,blink:kdv};
   if(i%tiap===0)hasil.push(P)}
  this.P=hasil;return hasil}}
