/* © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md */
import {T,V,cl,mix,ease,siluet,lapis,S} from './mesin.js';import {bangun} from './set.js';import {BIKIN} from './karakter.js';import {rig} from './rangka.js';import {Aktor} from './lakon.js';import DATA from './data.js';
export const FPS=60,DUR=17.6;
export const SUARA=[['D09',2.4],['D10',4.6],['D13',7.25],['D12',13.0]];
export function buat(canvas,{w=1920,h=1080}={}){
 const ren=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});ren.setPixelRatio(1);ren.setSize(w,h,false);ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=1.02;
 const X=bangun(ren),sc=X.Z,P=X.P,cam=new T.PerspectiveCamera(30,16/9,.03,60),D=Object.fromEntries(DATA.dialog.map(d=>[d.id,d]));
 const W=(id,i)=>SUARA.find(s=>s[0]===id)[1]+D[id].kata[i]-D[id].mulai,ucap=n=>t=>{for(const[id,m]of SUARA){const d=D[id];if(d.siapa!==n)continue;const x=(t-m)*24;if(x>=0&&x<d.mulut.length-1){const i=Math.floor(x);return mix(d.mulut[i],d.mulut[i+1],x-i)}}return 0};
 const G={},R={},A={};for(const n of['ojol','asih']){G[n]=BIKIN[n]();lapis(G[n]);sc.add(G[n]);R[n]=rig(G[n])}
 for(const o of[X.mejaZ,X.kursiO,X.kursiA,P.polos,P.hpA])lapis(o);sc.add(P.polos,P.hpA);P.hpA.position.set(.78,.536,.02);P.hpA.rotation.set(-Math.PI/2,0,.35);X.pintuZ.forEach((d,i)=>d.position.z=.05+(i?1:-1)*1.1);X.kursiA.position.set(1.62,0,-.7);
 const kA=()=>[1.38,1.38,.0],kO=t=>{const p=A.ojol?.P?.[Math.min(A.ojol.P.length-1,Math.round(t*FPS))];return p?[p.pel.p.x,p.pel.p.y+.95,p.pel.p.z]:[-1.4,1.4,.3]};
 /* ==== BANG OJOL ==== */
 const o=A.ojol=new Aktor(R.ojol,{seed:3,awal:{'-1':[-2.95,.375,1.571],1:[-3.05,.225,1.571]}});
 o.jalan(.05,[-3,.3],[-1.42,.3],1.15,{n:4,T:.46});
 o.k('lihat',0,[-1.2,1.05,.3]).k('lihat',.7,kA).k('senyum',0,.15).k('senyum',1.0,.7).k('alisNaik',.9,.5).k('alisNaik',1.6,.1);
 o.k('punggung',0,[0,0,0]).k('punggung',2.38,[.42,0,0]).k('punggung',2.98,[.0,0,0]).k('kepala',2.38,[.3,0,0]).k('kepala',2.98,[0,0,0]).k('kelopak',2.45,.5).k('kelopak',2.95,.1);
 o.k('ki',0,'gantung').k('ka',0,'gantung').k('ki',W('D09',1)-.3,'sodor').k('kepala',W('D09',1),[0,0,.14]).k('ki',4.35,'gantung').k('kepala',4.4,[0,0,0]);
 o.k('nod',5.0,.16).k('nod',5.16,0).k('berat',4.6,.45).k('berat',7.1,-.35);
 o.k('lihat',6.35,[-.7,.45,.95]).k('lihat',7.0,kA);
 o.k('ki',W('D13',1)-.28,'diri').k('punggung',W('D13',1)-.2,[-.1,0,0]).k('alisNaik',W('D13',1)-.2,1).k('melotot',W('D13',1)-.15,.35).k('melotot',W('D13',2),.0).k('lihat',W('D13',2)-.1,[2.6,1.5,-1.0]).k('punggung',W('D13',2),[0,.12,.05]).k('lihat',W('D13',4)-.05,kA).k('ki',W('D13',3),'jelas').k('kepala',W('D13',4),[.05,0,-.14]).k('ka',W('D13',4)-.1,'tengkuk').k('senyum',W('D13',4),.85).k('kelopak',W('D13',4),.3).k('ki',9.35,'gantung').k('ka',10.05,'gantung').k('kepala',9.9,[0,0,0]).k('punggung',9.7,[0,0,0]).k('kelopak',9.9,.1).k('alisNaik',9.7,.1);
 o.k('lihat',9.75,[-.55,.3,1.0]).langkah(-1,9.95,10.42,-1.12,.50,1.25).langkah(1,10.33,10.79,-.86,.36,1.2).langkah(-1,10.70,11.12,-.70,.36,.95).langkah(1,11.02,11.42,-.68,-.05,.98).langkah(-1,11.36,11.72,-.72,.13,.9);
 o.k('lihat',10.75,[-1.2,.15,.75]).k('ka',11.35,{w:[-.33,.552,-.2],f:[1,-.07,-.1],n:[0,-1,0],b:'meja',k:[.2,-1,-.8]},{d:.6});
 o.k('punggung',11.68,[.6,0,0]).k('kepala',11.68,[-.18,0,0]).k('duduk',11.8,[-.95,.40,-.115]).k('duduk',12.1,[-.98,.325,-.12]).k('yawBadan',11.75,1.12).k('ki',11.75,{paha:1}).k('punggung',12.28,[.0,0,0]).k('kepala',12.3,[0,0,0]).k('ka',12.5,{paha:1}).k('bahu',12.15,.035).k('bahu',12.7,-.012).k('lihat',12.45,kA).k('kelopak',12.4,.4).k('kelopak',12.85,.1).k('senyum',12.4,.6);
 const B0=[.02,.52,.06],B1=[-.2,.52,.03];const BT=t=>{const k=ease((t-15.05)/.75);return B0.map((v,i)=>mix(v,B1[i],k))},pg=(_,s)=>({w:t=>{const b=BT(t);return[b[0]-.16,b[1]+.085,b[2]-s*.165]},f:[1,-.12,s*.22],n:[0,-.05,s],b:'pegang',k:[-.3,-1,-s*.9]});
 o.k('lihat',W('D12',2),[B0[0],.6,B0[2]]).k('senyum',W('D12',3),.9).k('alisNaik',W('D12',2),.7).k('alisNaik',14.9,.2).k('ki',13.72,{w:[-.62,.74,.2],f:[1,.05,0],n:[0,-1,-.4],b:'santai'},{d:.7}).k('ka',13.8,{w:[-.6,.74,-.16],f:[1,.05,0],n:[0,-1,.4],b:'santai'},{d:.7}).k('ki',14.22,pg(B0,-1),{d:.62}).k('ka',14.28,pg(B0,1),{d:.62}).k('punggung',14.0,[.36,0,0]).k('kepala',14.05,[.02,0,0]);
 o.k('punggung',15.05,[.1,0,0]).k('punggung',15.7,[.26,0,0]).k('kepala',15.7,[.12,0,0]).k('kelopak',15.75,.75).k('bahu',15.75,.03).k('bahu',16.3,-.01).k('kelopak',16.35,.1).k('punggung',16.3,[.04,0,0]).k('kepala',16.3,[0,0,.1]).k('lihat',16.2,kA).k('nod',16.75,.17).k('nod',16.93,0).k('senyum',16.2,1);
 /* ==== BU ASIH ==== */
 const a=A.asih=new Aktor(R.asih,{seed:8,awal:{'-1':[1.33,.07,-1.0],1:[1.37,-.10,-.75]}});
 a.k('ka',0,'jinjing').k('ki',0,'titip').k('lihat',0,[.4,.75,.1]).k('lihat',.95,kO).k('bahu',.95,.03).k('bahu',1.4,-.01).k('senyum',0,.2).k('senyum',1.05,.75).k('alisNaik',.95,.7).k('alisNaik',1.8,.1).k('berat',0,.4).k('berat',2.0,-.4).k('punggung',.95,[-.05,0,0]).k('punggung',1.6,[0,0,0]);
 a.k('nod',3.1,.14).k('nod',3.3,0);
 a.k('nod',W('D10',0),.18).k('nod',W('D10',0)+.17,0).k('kepala',W('D10',1),[0,0,.1]);
 a.k('ki',W('D10',2)-.3,'panggil').k('ki',W('D10',2)+.0,'panggil2').k('ki',W('D10',2)+.22,'panggil').k('ki',W('D10',2)+.42,'panggil2').k('ki',Math.max(W('D10',2)+.68,W('D10',4)-.22),'persil').k('punggung',W('D10',4)-.2,[.12,.12,0]).k('lihat',W('D10',4)-.15,[-.6,.5,0]).k('lihat',W('D10',5)+.45,kO).k('ki',7.05,'titip').k('punggung',7.0,[0,0,0]).k('kepala',7.0,[0,0,0]).k('berat',4.5,.5).k('berat',9.2,-.45);
 a.k('senyum',8.0,.95).k('nod',9.45,.13).k('nod',9.63,0).k('kepala',8.6,[0,0,-.1]).k('kepala',10.3,[0,0,0]).k('alisNaik',7.7,.5).k('alisNaik',8.8,.1);
 a.k('nod',W('D12',0),.17).k('nod',W('D12',0)+.18,0).k('ki',W('D12',2)-.32,'persil').k('punggung',W('D12',2)-.3,[.2,.1,0]).k('lihat',W('D12',2)-.25,[.0,.6,.05]).k('lihat',W('D12',4),kO).k('kepala',W('D12',4),[0,0,.12]).k('ki',15.3,'diri').k('punggung',15.2,[.03,0,0]).k('senyum',15.4,1).k('ki',16.7,'titip').k('berat',12.6,.4);
 o.bake(DUR,FPS,ucap('ojol'));a.bake(DUR,FPS,ucap('asih'));
 const KAM=[[0,6.95,34,[-1.15,1.45,5.1],[-.95,1.05,-.1],[-.25,1.42,4.95],[-.12,1.05,-.1],3.2],[6.95,9.9,52,[-.35,1.4,3.75],[-1.12,1.14,.1],[-.4,1.4,3.5],[-1.15,1.16,.1],3],[9.9,12.9,36,[-.2,1.3,4.7],[-.35,.86,-.1],[-.15,1.3,4.5],[-.32,.84,-.1],3],[12.9,99,42,[.45,1.4,4.8],[.15,1.04,-.1],[.3,1.38,4.5],[.02,1.03,-.1],4.5]];
 const F={ren,X,cam,W:w,H:h,A,R};F.render=(f,{lihat}={})=>{f=Math.max(0,Math.min(Math.round(DUR*FPS)-1,Math.round(f)));const t=f/FPS;for(const n in A)R[n].pasang(A[n].P[f]);
  /* kotak ikut dua tangan */const b=BT(t);P.polos.position.set(...b);P.polos.rotation.y=.1;
  ren.info.render.frame++;siluet(ren,sc);const k=KAM.find(k=>t<k[1]),u=ease((t-k[0])/k[7]),p=k[3].map((v,i)=>mix(v,k[5][i],u)),l=k[4].map((v,i)=>mix(v,k[6][i],u));cam.fov=2*Math.atan(10.125/k[2])*180/Math.PI;cam.position.set(...(lihat?.[0]||p));cam.lookAt(...(lihat?.[1]||l));cam.updateProjectionMatrix();ren.info.render.frame++;ren.render(sc,cam);return t};
 return F}
