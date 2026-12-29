/* © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md */
// MESIN: jalur gerak mutlak, pose badan dan pose bayangan, proyeksi siluet ke dinding.
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {T};
export const FPS=24,V=(x,y,z)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,S=Math.sin,PI=Math.PI,ease=k=>{k=cl(k);return k*k*(3-2*k)};
const acak=n=>{const x=S(n*127.1+311.7)*43758.5453;return(x-Math.floor(x))*2-1};
export const ns=(t,s=0)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return mix(acak(i+s*57),acak(i+1+s*57),u)};
const NRM=v=>{const l=Math.hypot(...v)||1;return v.map(a=>a/l)},L3=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k);
export const mat=(c,r=.55,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,...o}),glow=(c,k=1)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k)});
export function tex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
export const add=(p,g,m,x=0,y=0,z=0,s)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);if(s)o.scale.set(...(Array.isArray(s)?s:[s,s,s]));o.castShadow=o.receiveShadow=true;p.add(o);return o};
export const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
export const ball=(r,a=32)=>new T.SphereGeometry(r,a,a*.75|0),cap=(r,h)=>new T.CapsuleGeometry(r,h,8,18),cyl=(a,b,h,n=36)=>new T.CylinderGeometry(a,b,h,n),rbox=(w,h,d,r=.02)=>new RoundedBoxGeometry(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01));
export const spot=(s,c,i,p,to,a=.7,sh=true)=>{const l=new T.SpotLight(c,i,40,a,.8,1.5);l.position.set(...p);l.target.position.set(...to);s.add(l,l.target);if(sh){l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.0006;l.shadow.normalBias=.015;l.shadow.radius=5}return l};
export const point=(s,c,i,x,y,z,d=12)=>{const l=new T.PointLight(c,i,d,1.6);l.position.set(x,y,z);s.add(l);return l};

/* ---- jalur: tiap kunci [mulai, nilai, lama, {b: bayangan mendahului (detik), s:'o'|'b' khusus badan/bayangan}] ---- */
const J={};let khusus=null;const TEPAT=new Set(['ketuk','ketukUdara','mulut','mulutA','suap','bawa','gantung','jinjing']);
export const hanya=(s,f)=>{khusus=s;f();khusus=null};
export const K=(n,ch,t,v,d=.5,o={})=>{((J[n]??={})[ch]??=[]).push([t,v,d,{...(khusus?{s:khusus}:{}),lentur:(ch==='l'||ch==='r')&&typeof v==='string'&&!TEPAT.has(v)&&d>.12,...o}])};
export const KK=(n,t,o,d=.5,x)=>{for(const k in o)K(n,k,t,o[k],d,x)};
export const siapkan=()=>{for(const n in J)for(const c in J[n])J[n][c].sort((a,b)=>a[0]-b[0])};
const jalur=(n,ch,t,bay,def,conv)=>{const L=J[n]?.[ch];if(!L)return def;let v=null;for(const[t0,x,d,o]of L){if(o.s&&o.s!==(bay?'b':'o'))continue;const st=t0-(bay?o.b||0:0);if(t<st-1e-6){if(v!==null||def!==null)continue}const y=conv?conv(x):x;if(v===null||d===0){v=y;continue}const u0=(t-st)/d+1e-9,k=ease(u0)+(o.lentur?.07*S(PI*cl((u0-.7)/.75)):0);if(conv?.lerp){v=conv.lerp(v,y,k);if(o.naik&&v.p)v.p[1]+=o.naik*S(PI*cl(u0))}else v=Array.isArray(y)&&typeof y[0]==='number'?L3(v,y,k):typeof y==='number'?mix(v,y,k):(k>=.5?y:v)}return v??def};
export const nilai=(n,ch,t,def,bay=false)=>jalur(n,ch,t,bay,def);
export const jalurDunia=(n,ch,t,f)=>{const c=v=>f(v);c.lerp=(a,b,k)=>L3(a,b,k);return jalur(n,ch,t,false,null,c)};

/* [posisi pergelangan, arah jari, arah telapak, bentuk, siku]; x positif = menjauh dari badan */
const TG={
 /* diam */gantung:[[.3,.61,.09],[.04,-1,.2],[-1,0,.2],'santai'],bawa:[[.31,.66,.14],[.04,-1,.12],[-1,0,.1],'kepal'],pinggang:[[.27,.71,.06],[-.75,-.5,.4],[-.5,.1,-.8],'santai',[1,-.2,-.6]],
 jinjing:[[.1,.74,.32],[0,-1,.1],[-1,0,.1],'kepal'],titip:[[.13,.71,.33],[-.95,-.2,.1],[0,.35,-1],'santai'],remas:[[.09,.78,.33],[-.9,.25,.15],[-.1,.1,-1],'santai'],tarik:[[.42,.74,-.18],[.2,-1,-.2],[-1,0,.1],'kepal'],
 /* menyerahkan, menjelaskan */sodor:[[.2,.9,.48],[-.05,.05,1],[-.15,1,-.05],'buka'],jelas:[[.31,.93,.36],[.35,.12,.95],[-.2,1,-.1],'buka'],lepas:[[.45,.95,.26],[.9,.1,.45],[0,1,.25],'buka'],ankat:[[.4,1.0,.3],[.8,.25,.45],[-.1,1,.2],'buka'],
 /* menunjuk */diri:[[.15,.9,.275],[-1,.3,.03],[0,.05,-1],'rata',[1,-.7,-.1]],perut:[[.17,.7,.29],[-1,-.05,0],[0,0,-1],'rata',[1,-.4,-.2]],tunjuk:[[.2,1.0,.47],[-.02,.06,1],[-.35,-1,0],'tunjuk'],satu:[[.31,1.02,.36],[0,1,.12],[-.15,0,1],'tunjuk'],dua:[[.31,1.02,.38],[.04,1,.1],[0,0,1],'dua'],belakang:[[.4,1.06,.08],[.5,.35,-.6],[-.5,.4,.3],'jempol'],
 /* menahan */stop:[[.22,.98,.44],[.02,1,.18],[0,-.15,1],'buka'],tekan:[[.24,.86,.44],[-.05,.1,1],[0,-1,.1],'buka'],goyang:[[.24,.99,.42],[.05,1,.12],[-.05,0,1],'buka'],panggil:[[.24,.98,.46],[0,-.35,1],[0,-1,-.35],'santai'],
 /* perasaan */mohon:[[.03,.93,.38],[-.03,1,.12],[-1,0,0],'rata'],bisik:[[.2,1.06,.42],[-.12,1,.1],[-.9,0,-.45],'rata'],pipi:[[.25,1.12,.3],[-.1,1,-.05],[-.8,0,-.6],'buka'],jempol:[[.24,.96,.45],[-1,.02,.15],[0,.05,-1],'jempol'],tengkuk:[[.36,1.13,-.12],[-.6,.7,-.35],[-.6,0,.8],'santai',[1,-.1,-.3]],
 hp:[[.13,.93,.41],[-.12,1,-.12],[-.12,.3,-1],'santai'],saku:[[.24,.64,.16],[-.3,-1,.1],[-1,0,-.2],'santai'],stang:[[.27,.88,.46],[-.2,-.2,1],[0,-1,.1],'kepal'],
 mulutA:[[.02,1.15,.42],[-1,.0,.0],[0,.05,-1],'rata',[1,-.12,.25]],mulut:[[.125,1.155,.425],[-1,.0,.0],[0,.05,-1],'rata',[1,-.12,.25]],suap:[[.17,1.12,.62],[-.6,.5,-.5],[-.3,.2,-1],'kepal',[1,-.5,.1]],ketuk:[[.525,1.545,-.02],[-.28,1,.05],[-1,0,0],'kepal',[1,-.35,-.35]],ketukUdara:[[.63,1.5,.02],[-.2,1,.05],[-1,0,0],'kepal',[1,-.35,-.35]],dekatHelm:[[.56,1.22,.16],[-.1,1,.1],[-1,0,.1],'santai',[1,-.4,-.3]]};
const _M=new T.Matrix4(),_N=new T.Matrix4(),_Q=new T.Quaternion(),_E=new T.Euler();
const matAktor=q=>{_M.compose(V(q.pos[0],0,q.pos[1]),_Q.setFromEuler(_E.set(0,q.turn,0)),V(1,1,1));_N.compose(V(q.ws||0,q.y||0,0),_Q.setFromEuler(_E.set(q.rx,q.ry||0,q.rz)),V(1,1,1));return _M.clone().multiply(_N)};
const LEBAR={lela:.08},FASE={ojol:1.3,asih:4.1,lela:7.7};
export let MULUT=()=>0;export const setMulut=f=>MULUT=f;

/* pose mutlak satu pemain pada detik t; bay = pose untuk siluet.
   Badan ikut tangan: bahu maju dan condong ke arah tangan yang bekerja, kepala menahan pandangan, kaki tetap di ubin. */
export function pose(n,t,bay=false){const N=(c,d)=>jalur(n,c,t,bay,d),sd=FASE[n],A=MULUT(n,t);
  const pos=N('pos',[0,0]).slice(),turn=N('turn',0),sit=N('sit',0),diam=N('diam',0),hd=1-diam;
  const v=.05,p2=jalur(n,'pos',t-v,bay,pos),sp=Math.hypot(pos[0]-p2[0],pos[1]-p2[1])/v,amp=sit>.2?0:cl(sp/.8),ph=(pos[0]*S(turn)+pos[1]*Math.cos(turn))/.3*PI;
  const brt=ns(t*.33,sd)*hd*(1-sit),q={pos,turn,ry:0,rx:N('rx',0)+.05*amp+.022*A*hd,rz:N('rz',0)-.03*brt+amp*.035*S(ph),ws:.034*brt,y:-.13*sit+amp*.022*Math.abs(S(ph))+N('y',0)-.012*Math.abs(brt)};
  const HX=N('hx',0)+hd*(.025*ns(t*.6+5,sd)+.12*A),HY=N('hy',0)+hd*.06*ns(t*.45+9,sd),HZ=N('hz',0)+hd*(.03*ns(t*.55+3,sd)+.03*brt);
  const s0=N('twist',1),lb=LEBAR[n]||0;let a,b,Mi,b0={p:[.13,.93,.41],f:[-.12,1,-.12],n:[-.12,.3,-1]};
  const tangan=(s,Hd,Ri)=>{const kpl=(v,p)=>{const u=V(...v);if(p)u.y-=1.42;u.applyMatrix4(Hd);if(p)u.y+=1.42;return u.toArray()},cv=h=>{
      if(h==='mulut'||h==='mulutA'||h==='suap'||h==='bisik'){const[a,f,m,b,k]=TG[h];return{p:kpl([s*a[0],a[1],a[2]],1),f:kpl([s*f[0],f[1],f[2]]),n:kpl([s*m[0],m[1],m[2]]),b,k:k?[s*k[0],k[1],k[2]]:[s*.8,-.9,-.2]}}
      if(typeof h==='string'){const[a,f,m,b,k]=TG[h]||(()=>{throw Error('tangan '+h)})(),w=lb*cl(Math.abs(a[0])/.2);return{p:[s*(a[0]+w),a[1],a[2]+lb*(a[2]>.2?.6:0)],f:[s*f[0],f[1],f[2]],n:[s*m[0],m[1],m[2]],b,k:k?[s*k[0],k[1],k[2]]:[s*.75,-.9,-.4]}}
      if(h.relHp){const o=h.relHp,X=V(...b0.f),Z=V(...b0.n);Z.addScaledVector(X,-Z.dot(X)).normalize();const Y=X.clone(),Xx=V().crossVectors(Y,Z),c=V(...b0.p).addScaledVector(Y,.15).addScaledVector(Z,.085).addScaledVector(Xx,o[0]).addScaledVector(Y,o[1]).addScaledVector(Z,o[2]);return{p:c.toArray(),f:Xx.clone().multiplyScalar(.95).addScaledVector(Z,-.3).toArray(),n:Z.clone().negate().toArray(),b:'tunjuk',k:[-.6,-.9,-.2]}}
      if(h.p)return{p:h.p,f:h.f||[0,-1,.2],n:h.n||[-s,0,0],b:h.b||'santai',k:h.k||[s*.7,-.9,-.45]};
      const d=(a,z)=>V(...(a||z)).applyMatrix4(Ri).toArray();return{p:V(...h.w).applyMatrix4(Mi).toArray(),f:d(h.f,[s*.1,-.1,1]),n:d(h.n,[0,-1,0]),b:h.b||'santai',k:h.k||[s*.75,-.9,-.4]}};
    cv.lerp=(a,b,k)=>{const D=Math.hypot(...a.p.map((x,i)=>x-b.p[i])),k1=cl(k),u=S(PI*k1)*Math.min(.08,D*.17),p=L3(a.p,b.p,k);p[2]+=u;p[0]+=s*u*.5;return{p,f:NRM(L3(a.f,b.f,k)),n:NRM(L3(a.n,b.n,k1)),b:k>=.45?b.b:a.b,k:L3(a.k,b.k,k1)}};
    const h=jalur(n,s<0?'l':'r',t,bay,null,cv)||cv('gantung'),ln=hd*N(s<0?'tenangL':'tenangR',1),up=cl((h.p[1]-.7)/.2);return{...h,p:[h.p[0]+.006*ln*ns(t*.8+s*4,sd),h.p[1]+(.005*S(t*1.7+sd)-.055*A*up)*ln+(amp?.03*amp*S(ph+(s<0?PI:0)):0)*ln,h.p[2]+(.006*ns(t*.7,sd+2)+.035*A*up)*ln+(amp?.12*amp*S(ph+(s<0?0:PI)):0)*ln]}};
  const setel=()=>{Mi=matAktor(q).invert();q.hx=HX-q.rx*.45;q.hy=HY-q.ry*.85;q.hz=HZ-q.rz*.5;const Hd=new T.Matrix4().makeRotationFromEuler(new T.Euler(q.hx,q.hy,q.hz)),Ri=new T.Matrix4().extractRotation(Mi);b=tangan(1,Hd,Ri);b0=b;a=tangan(-1,Hd,Ri)};
  setel();const ker=h=>cl((h.p[1]-.66)/.2)*cl((h.p[2]-.12)/.25);q.ry=s0*hd*.2*(ker(a)-ker(b))+N('ry',0);q.rz+=s0*hd*.03*(ker(a)-ker(b));q.rx+=s0*hd*.025*(ker(a)+ker(b));setel();
  q.l=a.p;q.r=b.p;q.lh={f:a.f,n:a.n,b:a.b,siku:a.k};q.rh={f:b.f,n:b.n,b:b.b,siku:b.k};
  q.sh=N('sh',0)+.009*S(t*1.7+sd)*(hd*.8+.2);
  /* kaki dihitung di lantai dulu, lalu dibawa ke badan, jadi badan miring nggak menyeret sepatu */
  const Ni=new T.Matrix4().compose(V(q.ws||0,q.y||0,0),new T.Quaternion().setFromEuler(new T.Euler(q.rx,q.ry,q.rz)),V(1,1,1)).invert();
  const kaki=s=>{const f=ph+(s>0?PI:0),st=[s*.115,.04+amp*.1*Math.max(0,Math.cos(f)),.03+amp*.17*S(f)],du=[s*.1,.04,.34];return V(...L3(st,du,sit)).applyMatrix4(Ni).toArray()};
  q.tegak=new T.Quaternion().setFromEuler(new T.Euler(q.rx,q.ry,q.rz)).invert();q.fl=kaki(-1);q.fr=kaki(1);const jk=N('jangkar',0);if(jk){const p=V(jk[0],.04,jk[2]).applyMatrix4(Mi).toArray();q.fl=p}q.fl[1]+=N('angkat',0);q.kn=.05*sit;
  const T0=Math.floor(t/3.1+sd),bl=(t/3.1+sd-T0)*3.1-.6-1.4*Math.abs(acak(T0+sd*9)),kd=N('kedip',1);
  q.f={smile:N('smile',.15),lid:N('lid',.1),pop:N('pop',0),brow:N('brow',0)+.12*A*hd,lift:N('lift',0)+.5*A*hd,lx:N('lx',0)+.07*ns(Math.floor(t*.8+sd),sd),ly:N('ly',0),talk:A,big:A*.3,blink:kd&&bl>0&&bl<.15?1:0};
  q.t=t;q.talk=A;return q}
export const mulutDunia=(q,m=.45)=>{const u=V(0,-.2,m).applyEuler(new T.Euler(q.hx,q.hy,q.hz));u.y+=1.42;return u.applyMatrix4(matAktor(q)).toArray()};
export const pasang=(o,q,turn)=>{o.position.set(q.pos[0],0,q.pos[1]);o.rotation.set(0,turn??q.turn,0);const{pos,turn:_,...p}=q;o.set(p)};
export const titik=(q,l)=>V(...l).applyMatrix4(matAktor(q));

/* dinding penerima siluet */
export const LAMPU=V(-4.6,.32,4.3),RT=new T.WebGLRenderTarget(2048,1024,{samples:4}),kamL=new T.PerspectiveCamera(25,2,.5,12);kamL.position.copy(LAMPU);kamL.lookAt(1.0,1.3,-1.3);kamL.layers.set(1);kamL.updateMatrixWorld();kamL.updateProjectionMatrix();
const PV=new T.Matrix4().multiplyMatrices(kamL.projectionMatrix,kamL.matrixWorldInverse),uM={value:RT.texture},uP={value:PV},uK={value:.74};
export const dinding=m=>{m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uM,uP,uK});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vDn;').replace('#include <begin_vertex>','#include <begin_vertex>\nvDn=(modelMatrix*vec4(position,1.)).xyz;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vDn;uniform sampler2D uM;uniform mat4 uP;uniform float uK;').replace('#include <opaque_fragment>','vec4 q=uP*vec4(vDn,1.);vec2 u=q.xy/q.w*.5+.5;float sb=0.;for(int i=0;i<16;i++){float a=float(i)*2.39996,r=sqrt((float(i)+.5)/16.)*.0030;sb+=texture2D(uM,u+vec2(cos(a),2.*sin(a))*r).r;}sb/=16.;if(u.x<.0||u.x>1.||u.y<0.||u.y>1.)sb=0.;outgoingLight*=mix(vec3(1.),vec3(.2,.17,.2),sb*uK*1.2);\n#include <opaque_fragment>')};return m};
const hit=new T.MeshBasicMaterial({color:0xffffff,side:T.DoubleSide}),BG=new T.Color(0);
export function siluet(ren,sc){const b=sc.background,e=sc.environment,f=sc.fog;sc.background=BG;sc.environment=null;sc.fog=null;sc.overrideMaterial=hit;const tm=ren.toneMapping,sh=ren.shadowMap.enabled;ren.toneMapping=T.NoToneMapping;ren.shadowMap.enabled=false;ren.setRenderTarget(RT);ren.clear();ren.info.render.frame++;ren.render(sc,kamL);ren.info.render.frame++;ren.setRenderTarget(null);ren.toneMapping=tm;ren.shadowMap.enabled=sh;sc.overrideMaterial=null;sc.background=b;sc.environment=e;sc.fog=f}
export const lapis=o=>o.traverse(m=>{if(m.isMesh&&m.material.depthWrite!==false)m.layers.enable(1)});
export const putarBay=(q,phi)=>Math.atan2(LAMPU.x-q.pos[0],LAMPU.z-q.pos[1])+phi;
