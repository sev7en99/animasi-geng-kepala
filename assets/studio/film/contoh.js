/* © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md */
// CONTOH STUDIO: 1 set, 3 sudut kamera, gestur nempel ke kata. Salin berkas ini untuk film baru.
import {benda} from './benda.js';
export const warna=false; // true = berwarna, false = noir (cuma MERAH yang merah)
export const adegan=A=>{const{a,b,w,M,G1,MERAH,lapuk,papanT,Scn,lampu,berkas,debu,PM,main,akt,pk,ketik,CU,S,PI,ease,ns,mix,add,grp,rbox,T,emo}=A,Q=benda(A);
 /* 1. waktu: a(id)=awal baris, b(id)=akhir baris, w(id,k)=saat kata ke-k (mulai 0) */
 const tKetuk=b('n1')+.15,tBuka=a('c1')-.35,tU=a('u1')-.25,tC=a('c2')-.35,tJud=b('c2')+.8,LAMA=tJud+3.2;
 main({C:'codet',U:'ujang'});
 /* 2. set */
 const Z=Scn(0x07080b,7,20),dd=debu(Z,300,[3,3.4,3]);{const l=add(Z,new T.PlaneGeometry(16,16),M(0x4a4a4a,.8,{map:papanT(9,2,2)}),0,0,0);l.rotation.x=-PI/2;add(Z,rbox(5,4.6,.12,.01),M(0x8a8a8a,.95,{map:lapuk('#8a8a8a','rgba(0,0,0,.35)',50)}),-3.1,2.3,-1);add(Z,rbox(5,4.6,.12,.01),M(0x8a8a8a,.95,{map:lapuk('#8a8a8a','rgba(0,0,0,.35)',50)}),3.1,2.3,-1);add(Z,rbox(1.3,2.0,.12,.01),M(0x8a8a8a,.95),0,3.6,-1)}
 const pintu=grp(Z,-.6,0,-1);add(pintu,rbox(1.2,2.6,.07,.01),M(0x5a4a3a,.7,{map:papanT(4,1,1)}),.6,1.3,0);const luar=add(Z,new T.PlaneGeometry(9,6),G1(1.6),0,2,-5);
 const kotak=grp(Z);add(kotak,rbox(.34,.26,.26,.015),M(0xa88a5c,.9));add(kotak,rbox(.35,.04,.27,.01),MERAH,0,.02,0);
 const lk=lampu(Z,20,[2.2,4.2,3.6],[0,1,0],.45,.6),bk=berkas(Z,[1.6,4.6,1.5],[-.4,0,0],.1,1.6,.13),rim=lampu(Z,46,[0,3.2,-4.6],[0,1,0],.5,.6);Z.add(new T.HemisphereLight(0xffffff,0x222222,.10));
 /* 3. lakon: akt(huruf,x,z,arah). k(saluran,detik,nilai): L/R pose tangan, lihat titik pandang, kepala, punggung, nod, bahu, jalan */
 const bab=[{n:'kamar',t0:0,t1:tJud+.1,Z,buat(){
  const U=akt('U',-.62,.75,.75);emo(U,-9,'biasa');U.k('L',-9,'gantung').k('R',-9,'titip').k('lihat',-9,[1,1.2,4]);emo(U,tKetuk,'kaget');U.k('bahu',tKetuk,.08).k('R',tKetuk,'dada').k('lihat',tKetuk+.12,[0,1.4,-1]).k('bahu',tKetuk+.7,.02);
  emo(U,tU,'bingung_komedi');U.k('lihat',tU,[.55,1.4,-.1]).k('L',w('u1',1)-.1,'jelas').k('kepala',w('u1',1),[0,.2,0]).k('kepala',w('u1',1)+.25,[0,-.2,0]).k('kepala',w('u1',1)+.5,[0,0,0]).k('R',w('u1',3)-.1,'tengkuk');emo(U,w('c2',2),'takut');U.k('L',w('c2',2),'dada').k('punggung',w('c2',2),[-.10,0,0]);
  const C=akt('C',.42,-.55,-.35);emo(C,-9,'serius');C.k('L',-9,{w:t=>[.52,.78,-.12],f:[-.6,.1,.8],n:[-1,0,0],b:'pegang',k:[.9,-.8,-.3]}).k('R',-9,{w:t=>[.20,.78,-.10],f:[.6,.1,.8],n:[1,0,0],b:'pegang',k:[-.9,-.8,-.3]}).k('lihat',-9,[-.62,1.4,.75]);emo(C,tC,'ngeri');C.k('lihat',tC,[1.8,1.5,1.4]).k('punggung',tC+.1,[.12,0,0]).k('lihat',w('c2',3),[-.62,1.4,.75]).k('nod',w('c2',5),.08);
  return{U,C}}}];
 /* 4. kamera: [mulai, t=>pk(t,mulai,[posisi,lihat],[posisi akhir,lihat akhir],lensa,lama)] */
 const K=[[0,t=>pk(t,0,[[1.2,1.7,7.4],[-.1,1.35,0]],[[.5,1.6,6.2],[-.1,1.35,0]],38,tBuka)],
  [tBuka,t=>pk(t,tBuka,[[-.3,1.2,5.4],[.1,1.45,-.4]],[[-.1,1.25,4.8],[.1,1.45,-.4]],37,tU-tBuka)],
  [tU,t=>pk(t,tU,[[1.0,1.5,4.9],[-.35,1.3,.4]],[[.7,1.45,4.4],[-.35,1.3,.4]],36,tC-tU)],
  [tC,t=>pk(t,tC,[[-.5,1.35,3.9],[.35,1.35,-.4]],[[-.2,1.35,2.9],[.38,1.38,-.4]],34,tJud-tC)]];
 const dunia=(t,n,Z,B,ked)=>{dd.g(t);bk.material.uniforms.t.value=t;pintu.rotation.y=-1.9*ease((t-tBuka)/.55)*-1;lk.intensity=18*ked;const adaC=t>tBuka;PM.C.g.visible=adaC;kotak.visible=adaC;kotak.position.set(.36,.78,.02);kotak.rotation.y=-.3;luar.material.color.setScalar(t<tBuka?.2:1.6)};
 const atas=(t,n)=>ketik('PUKUL 02.13',300,72,t,.4,tBuka-.05);
 return{LAMA,WAKTU:{tKetuk,tBuka,tU,tC,tJud,LAMA},bab,K,tJud,dunia,atas,goyang:[[tKetuk,.05,8],[tKetuk+.3,.05,8]],tebal:['Paket.','takut.'],judul:['PAKET','SIAPA?',['Contoh bawaan skill Geng Kepala','Karakter & animasi: @Ikona_Oni (Telegram)']]}};
