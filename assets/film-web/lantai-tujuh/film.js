/* © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md */
import * as T from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';

export const W=720,H=1280,DUR=60;
const V=(x,y,z)=>new T.Vector3(x,y,z), cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,k)=>a+(b-a)*k;
const ease=k=>{k=cl(k);return k*k*(3-2*k)};
const rnd=(s=>()=>{s=(s*16807)%2147483647;return s/2147483647})(4242);

/* ---------- bahan ---------- */
const mat=(color,roughness=.75,o={})=>new T.MeshStandardMaterial({color,roughness,...o});
const glow=(color,k=1)=>new T.MeshBasicMaterial({color:new T.Color(color).multiplyScalar(k)});
function tex(w,h,draw,srgb=true){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);
  const t=new T.CanvasTexture(c);if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const noise=(w,n,lo,hi,r)=>{const t=tex(w,w,(g)=>{g.fillStyle=`rgb(${hi},${hi},${hi})`;g.fillRect(0,0,w,w);
  for(let i=0;i<n;i++){const v=lo+rnd()*(hi-lo)|0;g.fillStyle=`rgba(${v},${v},${v},.35)`;g.beginPath();g.ellipse(rnd()*w,rnd()*w,1+rnd()*r,1+rnd()*r*.6,rnd()*3,0,7);g.fill()}},false);
  t.wrapS=t.wrapT=T.RepeatWrapping;return t};
const soft=(n,cutoff)=>{const a=document.createElement('canvas');a.width=a.height=n;const q=a.getContext('2d');for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=rnd()*255|0;q.fillStyle=`rgb(${v},${v},${v})`;q.fillRect(x,y,1,1)}
  const t=tex(512,512,g=>{g.imageSmoothingQuality='high';g.drawImage(a,0,0,512,512);const d=g.getImageData(0,0,512,512);for(let i=0;i<d.data.length;i+=4){const v=d.data[i]/255,k=Math.min(1,Math.max(0,(v-cutoff)*5)),o=30+k*185;d.data[i]=d.data[i+1]=d.data[i+2]=o}g.putImageData(d,0,0)},false);t.wrapS=t.wrapT=T.MirroredRepeatWrapping;return t};
const weave=noise(256,5000,60,190,2.5), puddle=soft(26,.42), grit=noise(512,9000,40,220,2);
const cloth=c=>mat(c,.88,{bumpMap:weave,bumpScale:1.2});
const add=(p,g,m,x=0,y=0,z=0,s)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);if(s)o.scale.set(...(Array.isArray(s)?s:[s,s,s]));o.castShadow=o.receiveShadow=true;p.add(o);return o};
const box=(w,h,d)=>new T.BoxGeometry(w,h,d), rbox=(w,h,d,r=.02)=>new RoundedBoxGeometry(w,h,d,4,r), ball=(r,a=32)=>new T.SphereGeometry(r,a,a*.75|0), cyl=(a,b,h,n=24)=>new T.CylinderGeometry(a,b,h,n), cap=(r,h)=>new T.CapsuleGeometry(r,h,8,18);
const UP=V(0,1,0);
function between(m,a,b){const d=b.clone().sub(a),l=d.length();m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(UP,d.normalize());m.scale.y=l}

/* ---------- pemain ---------- */
function human(o){
  const g=new T.Group(),skin=mat(o.skin,.55),top=cloth(o.top),pants=cloth(o.pants||0x1b1e24),dark=mat(0x0c0a0a,.5);
  g.name=o.name;
  const lathe=new T.LatheGeometry([[.001,.76],[.17,.76],[.185,.86],[.175,1],[.205,1.18],[.2,1.3],[.13,1.39],[.075,1.43],[.001,1.44]].map(p=>new T.Vector2(...p)),36);
  const torso=add(g,lathe,top);torso.scale.z=.72;
  for(const s of[-1,1]){add(g,cap(.082,.62),pants,s*.095,.44,0);add(g,rbox(.13,.09,.28,.04),dark,s*.1,.045,.05)}
  if(o.band){const y=glow(0xe9ff5a,.55);const refl=mat(0xe4f24d,.35,{emissive:0xc8dc30,emissiveIntensity:.35});
    for(const yy of[1.0,1.13]){const r=add(g,new T.CylinderGeometry(.196+(yy-1)*.1,.192+(yy-1)*.1,.045,36,1,true),refl,0,yy,0);r.scale.z=.735;refl.side=T.DoubleSide}
    add(g,new T.TorusGeometry(.1,.03,12,28),top,0,1.41,.0,[1,.85,1]).rotation.x=Math.PI/2;
    add(g,box(.012,.6,.02),mat(0x9a9a92,.3,{metalness:.8}),0,1.08,.145)}
  if(o.hood){add(g,new T.TorusGeometry(.105,.042,12,28),top,0,1.4,-.03).rotation.x=Math.PI/2}
  if(o.coat){add(g,box(.03,.55,.02),mat(0xb9c4c4),0,1.1,.148);for(const s of[-1,1]){const l=add(g,rbox(.08,.24,.02,.008),top,s*.062,1.27,.142);l.rotation.z=s*.35}
    add(g,cap(.05,.02),cloth(0x2d6b70),0,1.34,.1,[1.1,1,.7])}
  if(o.uniform){for(const s of[-1,1]){add(g,rbox(.1,.02,.11,.008),mat(0x14181f),s*.15,1.375,0);add(g,rbox(.09,.1,.02,.008),top,s*.085,1.2,.145)}
    add(g,rbox(.075,.02,.012,.004),mat(0xd9d9d0,.4),.085,1.265,.152);add(g,box(.018,.34,.012),dark,0,1.2,.155)}
  add(g,cyl(.062,.075,.14),skin,0,1.44,.0);
  const h=new T.Group();h.position.set(0,1.6,.015);h.scale.setScalar(.158);g.add(h);
  {const hg=ball(1,72),a=hg.attributes.position,c=new Float32Array(a.count*3),base=new T.Color(o.skin),st=new T.Color(o.stubble||o.skin),tmp=new T.Color();for(let i=0;i<a.count;i++){let x=a.getX(i),y=a.getY(i),z=a.getZ(i);const d=ease(-y);tmp.copy(base).lerp(st,.8*ease((-y-.22)*5)*ease((z+.35)*3));if(y>-.5&&y<0&&z>0)tmp.lerp(new T.Color(0xc0402c),.16*Math.exp(-(((Math.abs(x)-.55)/.22)**2)-((y+.25)/.2)**2));c.set([tmp.r,tmp.g,tmp.b],i*3);
    x*=.9*(1-.2*d);z*=.97;if(y<0){y*=1.3;if(z>0)z+=.1*d*z}else y*=1.1;a.setXYZ(i,x,y,z)}hg.setAttribute('color',new T.BufferAttribute(c,3));hg.computeVertexNormals();const sm=mat(0xffffff,.55,{vertexColors:true});add(h,hg,sm)}
  add(h,ball(.155),skin,0,-.16,1.0,[.95,.85,1]);add(h,cap(.085,.3),skin,0,.06,.93).rotation.x=-.18;
  for(const s of[-1,1]){add(h,ball(.09),skin,s*.12,-.18,.95);add(h,ball(.2),skin,s*.9,-.05,-.05,[.45,1.1,.8])}
  const eyes=[],lids=[],brows=[],hm=mat(o.hair,.62);
  for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.345,.1,.77);h.add(e);
    add(e,ball(.19),mat(0xe9e4da,.22));const ir=new T.Group();e.add(ir);add(ir,ball(.1),mat(o.iris||0x2a1509,.12),0,0,.125,[1,1,.7]);add(ir,ball(.052),mat(0,.05),0,0,.17);add(ir,ball(.018,10),glow(0xffffff,1.2),.035,.045,.212);
    const lid=add(e,new T.SphereGeometry(.21,28,14,0,Math.PI*2,0,Math.PI*.5),skin);lids.push(lid);
    const low=add(e,new T.SphereGeometry(.206,28,14,0,Math.PI*2,0,Math.PI*.3),o.bags?mat(o.bags,.7):skin);low.rotation.x=Math.PI-.22;
    const b=add(h,cap(o.brow||.052,.27),hm,s*.36,.4,.86);b.rotation.set(0,s*.28,Math.PI/2);brows.push(b);eyes.push(ir)}
  const mo=add(h,ball(.2),mat(0x2a0607,.5),0,-.57,.885,[1.2,.12,.35]);
  const teeth=add(h,rbox(.26,.06,.05,.02),mat(0xe8e2d2,.3),0,-.53,.945);
  const lip=add(h,cap(.04,.27),mat(o.lip||0x8a4a3c,.5),0,-.66,.915);lip.rotation.z=Math.PI/2;const lipU=add(h,cap(.032,.27),lip.material,0,-.5,.95);lipU.rotation.z=Math.PI/2;const arc=add(h,new T.TorusGeometry(.3,.034,10,28,Math.PI*.76),lip.material,0,-.36,.955);arc.rotation.set(.3,0,Math.PI*1.12);const grin=add(h,new T.CircleGeometry(.27,28,Math.PI*1.1,Math.PI*.8),mat(0xe8e2d2,.35),0,-.375,.965);grin.rotation.x=.3;
  if(!o.cap){const c=add(h,new T.SphereGeometry(1.03,40,20,0,Math.PI*2,0,Math.PI*.5),hm,0,.1,-.09,[.94,1.1,1]);c.rotation.x=-.5;
    if(o.style!=='bun'){const messy=o.style==='messy',N=messy?120:150;for(let i=0;i<N;i++){const f=(i+.5)/N,th=i*2.39996,ph=Math.acos(1-f*1.02),d=V(Math.sin(ph)*Math.cos(th),Math.cos(ph),Math.sin(ph)*Math.sin(th));if(d.z>.45&&d.y<.62)continue;
      const L=messy?.2+rnd()*.17:.13+rnd()*.05,t=add(h,ball(1,10),hm,d.x*.96,d.y*1.12+.06,d.z*1.0-.06,[messy?.12:.11,messy?.08:.06,L]);const q=V(d.x*.4+(rnd()-.5)*(messy?1.3:.5),messy?.35*rnd():-.15,1-d.y*.2);q.addScaledVector(d,-q.dot(d)*(messy?.65:1)).normalize();t.quaternion.setFromUnitVectors(V(0,0,1),q)}
      if(messy)for(let i=0;i<7;i++){const t=add(h,ball(1,12),hm,-.5+i*.165,.68+.04*Math.sin(i*4),.68-.25*Math.abs(i-3)/3,[.1,.24+.07*Math.sin(i*7),.08]);t.rotation.set(-.35,0,.35+.12*(i%3))}}
    if(o.style==='short'||o.style==='messy')for(let i=0;i<34;i++){const a=rnd()*6.28,r=.25+rnd()*.65,f=o.style==='messy';const t=add(h,new T.ConeGeometry(.13,f?.5:.3,7),hm,Math.cos(a)*r*.85,1.0-r*r*.42+.08,Math.sin(a)*r*.85-.02);t.rotation.set(Math.sin(a)*r*1.3+(f?.5:.25),0,-Math.cos(a)*r*1.3)}
    if(o.style==='bun'){add(h,ball(.42),hm,0,.75,-.95);for(const s of[-1,1])add(h,cap(.13,.62),hm,s*.84,-.08,.08)}
    else for(const s of[-1,1])add(h,cap(.09,.25),hm,s*.85,.1,.22)}
  else{const cm=cloth(0x141a26);add(h,new T.CylinderGeometry(1.16,.98,.5,40),cm,0,.78,-.05);add(h,cyl(.98,.96,.2,40),mat(0x090b10,.4),0,.52,-.02);
    const v=add(h,cyl(.82,.86,.05,40),mat(0x08090c,.2),0,.45,.6,[1,1,.75]);v.rotation.x=.24;add(h,cyl(.17,.17,.05,6),mat(0xd8b24a,.25,{metalness:1}),0,.78,1.03).rotation.x=Math.PI/2-.15;
    for(const s of[-1,1])add(h,cap(.09,.3),hm,s*.86,.12,-.05)}
  if(o.stache){for(const s of[-1,1]){const m=add(h,cap(.075,.2),hm,s*.14,-.4,.92);m.rotation.z=s*1.2}}
  if(o.glasses){const f=mat(0x15191c,.3,{metalness:.6});for(const s of[-1,1]){add(h,new T.TorusGeometry(.25,.026,10,36),f,s*.345,.08,1.02);add(h,box(.03,.03,.95),f,s*.62+s*.12,.1,.55)}add(h,box(.2,.03,.03),f,0,.1,1.04)}
  if(o.wrinkle)for(const s of[-1,1]){const w=add(h,cap(.018,.26),mat(o.wrinkle,.8),s*.36,-.42,.79);w.rotation.z=s*.42}
  const arms={};
  for(const s of[-1,1]){const u=add(g,cyl(.062,.052,1),top),f=add(g,cyl(.053,.043,1),o.bare?skin:top),el=add(g,ball(.055),o.bare?skin:top),sh=add(g,ball(.075),top,s*.185,1.31,0);
    const hd=new T.Group();g.add(hd);add(hd,rbox(.075,.095,.036,.017),skin);const fi=[];for(let i=0;i<4;i++){const q=add(hd,cap(.0095,.05),skin,-.028+i*.0185,.075,.008);q.rotation.x=.5;fi.push(q)}const th=add(hd,cap(.011,.04),skin,s*-.045,.02,.015);th.rotation.z=s*.7;
    if(o.watch===s){const wr=new T.Group();g.add(wr);watch(wr);arms.wr=wr}
    if(o.band){const r=add(g,cyl(.06,.057,1),mat(0xe4f24d,.35,{emissive:0xc8dc30,emissiveIntensity:.3}));arms['r'+s]=r}
    arms[s]={u,f,el,hd,sh}}
  g.arm=(s,x,y,z,rot=[0,0,0],hint=[s*.25,-.35,-.25])=>{const A=arms[s],S=V(s*.185,1.31,0),P=V(x,y,z),L=.29,d=P.clone().sub(S),D=Math.min(d.length(),L*1.98);d.normalize();P.copy(S).addScaledVector(d,D);
    const n=V(...hint);n.addScaledVector(d,-n.dot(d)).normalize();const E=S.clone().addScaledVector(d,D/2).addScaledVector(n,Math.sqrt(L*L-D*D/4));
    between(A.u,S,E);between(A.f,E,P);A.el.position.copy(E);const q=P.clone().sub(E).normalize();A.hd.position.copy(P).addScaledVector(q,.035);A.hd.quaternion.setFromUnitVectors(UP,q).multiply(new T.Quaternion().setFromEuler(new T.Euler(...rot)));
    if(o.watch===s){arms.wr.position.copy(P).addScaledVector(q,-.035);arms.wr.quaternion.copy(A.hd.quaternion);const e=V(-.55,.35,.75).applyQuaternion(A.hd.quaternion.clone().invert());arms.wr.rotateY(Math.atan2(e.x,e.z))}
    if(arms['r'+s]){const r=arms['r'+s];between(r,E.clone().lerp(P,.3),E.clone().lerp(P,.45))}return A.hd};
  g.face=({talk=0,blink=0,lid=.25,brow=0,lift=0,smile=0,look=[0,0]})=>{mo.scale.y=.1+talk*.78;mo.scale.x=1.2-talk*.2+smile*.35;mo.position.y=-.57-talk*.05;teeth.visible=talk>.12;teeth.scale.set(1+smile*.3,1,1);teeth.position.y=-.53;lip.position.y=-.625-talk*.17;lipU.position.y=-.525+talk*.03;
    lip.scale.y=lipU.scale.y=1+smile*.3;const gr=smile>.5&&talk<.06;arc.visible=grin.visible=gr;grin.scale.setScalar(cl(smile*1.1));if(gr)teeth.visible=false;lip.visible=lipU.visible=mo.visible=!gr;for(let i=0;i<2;i++){const s=i?1:-1;lids[i].rotation.x=mix(-.95,.42,cl(lid+blink));eyes[i].rotation.set(-look[1],look[0],0);brows[i].rotation.z=Math.PI/2-s*brow;brows[i].position.y=.4+lift*.12-Math.abs(brow)*.05}};
  g.head=h;g.skin=skin;g.arm(-1,-.24,.8,.05);g.arm(1,.24,.8,.05);g.face({});return g}
function watch(p,k=1){const st=mat(0xc9ccd0,.22,{metalness:1});const b=add(p,new T.CylinderGeometry(.05*k,.05*k,.026*k,30,1,true),mat(0x15100d,.6,{side:T.DoubleSide}));b.scale.z=.85;
  const c=new T.Group();c.position.set(0,0,.05*k);c.rotation.x=Math.PI/2;p.add(c);add(c,cyl(.028*k,.03*k,.012*k,36),st);
  const f=add(c,cyl(.025*k,.025*k,.002*k,36),new T.MeshStandardMaterial({roughness:.3,map:tex(256,256,(g)=>{g.fillStyle='#f1ecdf';g.fillRect(0,0,256,256);g.translate(128,128);g.rotate(Math.PI/2);g.strokeStyle='#111';for(let i=0;i<12;i++){g.save();g.rotate(i*Math.PI/6);g.lineWidth=i%3?5:11;g.beginPath();g.moveTo(0,-108);g.lineTo(0,-86);g.stroke();g.restore()}
    g.lineCap='round';const l=(a,r,w,c)=>{g.save();g.rotate(a);g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(0,14);g.lineTo(0,-r);g.stroke();g.restore()};l(Math.PI*1.5,56,12,'#111');l(0,88,8,'#111');l(2.2,90,3,'#c8101c')})}),0,.007*k,0);return f}
const cast={
  R:()=>human({name:'Raka',skin:0xa86f4c,top:0x39402c,hair:0x17120f,style:'short',stubble:0x7b5341,bags:0x7f4c3b,band:1,brow:.066,watch:0}),
  S:()=>human({name:'Sinta',skin:0xc08a66,top:0xb9c6c4,hair:0x0e0b0d,style:'bun',glasses:1,coat:1,lip:0x9a3038,brow:.036}),
  D:()=>human({name:'Darmo',skin:0x87553a,top:0xa9a48c,hair:0x6d6a66,cap:1,stache:1,uniform:1,wrinkle:0x5d3826,brow:.06}),
  G:()=>human({name:'Galang',skin:0xb37a55,top:0x8e939c,hair:0x0b0a0c,style:'messy',bare:1,watch:-1,brow:.05,pants:0x2a3444}),
  B:()=>human({name:'Bima',skin:0xa86f4c,top:0xb3121c,hair:0x120e0e,style:'messy',hood:1})};

/* ---------- properti ---------- */
function phone(p,draw,k=1){const g=new T.Group();p.add(g);add(g,rbox(.074*k,.155*k,.009*k,.004*k),mat(0x0b0b0d,.25,{metalness:.5}));
  const m=new T.MeshBasicMaterial({map:tex(512,1080,draw)});m.color.setScalar(1.05);const s=add(g,new T.PlaneGeometry(.068*k,.146*k),m,0,0,.0052*k);s.castShadow=false;return g}
const callUI=(name,sub,a,b)=>(g,w,h)=>{const q=g.createLinearGradient(0,0,w,h);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle='#fff';g.textAlign='center';g.font='600 92px "Barlow",Arial';g.fillText(name,w/2,300);g.font='400 40px "Barlow",Arial';g.globalAlpha=.8;g.fillText(sub,w/2,370);g.globalAlpha=1;
  g.fillStyle='rgba(255,255,255,.16)';g.beginPath();g.arc(w/2,560,110,0,7);g.fill();g.fillStyle='#fff';g.font='700 110px "Barlow",Arial';g.fillText(name[0],w/2,600);
  for(const[x,c]of[[130,'#e5262f'],[w-130,'#27b456']]){g.fillStyle=c;g.beginPath();g.arc(x,900,66,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=15;g.lineCap='round';g.beginPath();g.arc(x,925,36,Math.PI*1.15,Math.PI*1.85);g.stroke()}};
function rain(sc,n=700,w=14,h=12,d=14,o=.33){const P=new Float32Array(n*6),b=[];for(let i=0;i<n;i++)b.push([(rnd()-.5)*w,rnd()*h,(rnd()-.5)*d,9+rnd()*5]);
  const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));const l=new T.LineSegments(g,new T.LineBasicMaterial({color:0xa9bfd6,transparent:true,opacity:o,depthWrite:false}));l.frustumCulled=false;sc.add(l);
  return t=>{b.forEach((q,i)=>{const y=((q[1]-t*q[3])%h+h)%h;P.set([q[0]+y*.05,y,q[2],q[0]+y*.05+.016,y+.3,q[2]],i*6)});g.attributes.position.needsUpdate=true}}
function spot(sc,c,i,p,to,ang=.6,pen=.6,shadow=true){const l=new T.SpotLight(c,i,40,ang,pen,1.7);l.position.set(...p);l.target.position.set(...to);sc.add(l,l.target);if(shadow){l.castShadow=true;l.shadow.mapSize.set(1024,1024);l.shadow.bias=-.0006;l.shadow.normalBias=.012;l.shadow.radius=5}return l}
const point=(sc,c,i,x,y,z,d=14)=>{const l=new T.PointLight(c,i,d,1.8);l.position.set(x,y,z);sc.add(l);return l};
const scene=(bg,near,far,env=.12)=>{const s=new T.Scene();s.background=new T.Color(bg);s.fog=new T.Fog(bg,near,far);s.environment=ENV;s.environmentIntensity=env;return s};
let ENV;
function facade(floors,cols,lit){return tex(cols*64,floors*80,(g,w,h)=>{g.fillStyle='#4c4a50';g.fillRect(0,0,w,h);for(let f=0;f<floors;f++){g.fillStyle='#37353b';g.fillRect(0,f*80+72,w,8);for(let c=0;c<cols;c++){const on=rnd()<lit;g.fillStyle=on?['#ffd08a','#cfe3ff','#ffb766'][rnd()*3|0]:'#121722';g.fillRect(c*64+14,f*80+18,36,42);g.fillStyle='#2a282d';g.fillRect(c*64+30,f*80+18,3,42);if(on){g.fillStyle='rgba(60,30,10,.35)';g.fillRect(c*64+14,f*80+18,12+rnd()*14,42)}}}})}
function tower(p,x,z,w,floors,d,lit=.22){const t=facade(floors,Math.round(w/1.3),lit),h=floors*1.55;const m=mat(0xffffff,.9,{map:t,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.32});return add(p,box(w,h,d),[m,m,mat(0x222226),mat(0x222226),m,m],x,h/2,z)}
function sheetBody(p,arm=true){const c=cloth(0xa9b6ba);const shape=[[0,.17,-.78,.15,.17,.17],[0,.13,-.36,.29,.17,.36],[0,.12,.1,.25,.14,.36],[.09,.1,.62,.13,.11,.46],[-.09,.1,.62,.13,.11,.46],[0,.16,1.0,.18,.16,.1]];
  const g=new T.PlaneGeometry(1.02,2.4,90,180);g.rotateX(-Math.PI/2);const a=g.attributes.position;for(let i=0;i<a.count;i++){const x=a.getX(i),z=a.getZ(i);let y=0;for(const[sx,sy,sz,rx,ry,rz]of shape){const q=((x-sx)/rx)**2+((z-sz)/rz)**2;y=Math.max(y,(sy+ry)*Math.exp(-q*.75)*.95)}
    y+=Math.sin(x*42+z*7+Math.sin(z*9)*2)*.006+Math.sin(z*30+x*16)*.004;if(Math.abs(x)>.43)y-=(Math.abs(x)-.43)*2.6;a.setXYZ(i,x*(Math.abs(x)>.43?.95:1),y+.012,z)}g.computeVertexNormals();c.side=T.DoubleSide;add(p,g,c)}

/* ---------- set ---------- */
function build(){
  const X={};
  {const s=X.street=scene(0x0a0e16,5,34,.14);const gr=add(s,new T.PlaneGeometry(60,60),mat(0x23262c,1,{roughnessMap:puddle,bumpMap:grit,bumpScale:1.5,metalness:.25}));gr.rotation.x=-Math.PI/2;puddle.repeat.set(9,9);
    tower(s,0,-9,11,7,6,.3);tower(s,-13,-15,9,11,7);tower(s,12,-17,9,13,7);
    const body=new T.Group();body.position.set(.5,0,-1.7);body.rotation.y=1.15;body.scale.set(1,.9,1);s.add(body);sheetBody(body);
    const sl=add(body,cap(.05,.26),cloth(0xb3121c),-.56,.05,-.12);sl.rotation.set(Math.PI/2,0,.3);
    const tape=tex(1024,48,(g)=>{g.fillStyle='#f3cf1d';g.fillRect(0,0,1024,48);g.fillStyle='#111';g.font='700 32px Arial';g.fillText('GARIS POLISI  ///  DILARANG MELINTAS  ///  GARIS POLISI  ///',12,36)});
    for(const[x,z,r]of[[-.2,-3.6,0],[2.6,-1.7,-Math.PI/2+.1]]){const m=add(s,new T.PlaneGeometry(5.4,.12),mat(0xffffff,.5,{map:tape,side:T.DoubleSide,emissive:0xffffff,emissiveMap:tape,emissiveIntensity:.18}),x,.92,z);m.rotation.y=r}
    for(const[x,z]of[[-2.9,-3.6],[2.5,-3.6],[2.75,1]])add(s,cyl(.03,.03,1.05),mat(0xd8d8d8,.4),x,.52,z);
    const car=new T.Group();car.position.set(-2.4,0,-5);car.rotation.y=.5;s.add(car);const cb=mat(0xdfe5ea,.2,{metalness:.4});add(car,rbox(3.6,.62,1.6,.16),cb,0,.62,0);add(car,rbox(1.9,.56,1.4,.2),mat(0x0c1118,.08,{metalness:.7}),-.1,1.1,0);add(car,box(3.62,.16,1.62),mat(0x17325e,.4),0,.62,0);
    for(const x of[-1.15,1.15])for(const z of[-.72,.72])add(car,cyl(.33,.33,.24),mat(0x070708),x,.33,z).rotation.x=Math.PI/2;for(const z of[-.5,.5])add(car,ball(.12),glow(0xfff2d0,3),1.78,.66,z,[.4,1,1]);
    const a=glow(0xff1522),b=glow(0x1d55ff);add(car,rbox(.3,.14,.4,.05),a,-.1,1.44,-.3);add(car,rbox(.3,.14,.4,.05),b,-.1,1.44,.3);
    const pr=point(s,0xff1826,30,-2.4,2,-4.6),pb=point(s,0x2a5cff,30,-1.8,2,-4.4);
    s.add(new T.HemisphereLight(0x3d5578,0x0b0b10,.9));const k=spot(s,0xffc98c,160,[3.6,6,1.2],[.3,0,-1.5],.55,.8);add(s,cyl(.05,.07,6),mat(0x16181c),4.2,3,1);
    spot(s,0x8fb4ff,60,[-3,5,-6],[0,1,0],.6,.9,false);
    const R=cast.R();R.position.set(-.75,0,.15);R.rotation.y=Math.PI-.45;s.add(R);const r=rain(s,1100);
    X.streetU=t=>{r(t);const f=Math.sin(t*9);a.color.setRGB(f>0?5:.5,.05,.08);b.color.setRGB(.05,.2,f<0?6:.6);pr.intensity=f>0?42:2;pb.intensity=f<0?55:3;R.head.rotation.set(.1,.0,0)}}
  {const s=X.ktp=scene(0x07090d,1,5,.25);const gr=add(s,new T.PlaneGeometry(6,6),mat(0x2b2e34,1,{roughnessMap:puddle,bumpMap:grit,bumpScale:4,metalness:.2}));gr.rotation.x=-Math.PI/2;
    const c=new T.Group();c.position.set(0,.022,0);c.rotation.set(0,.1,0);s.add(c);const P=cast.G();P.position.set(0,0,0);
    const face=(g,w,h)=>{const q=g.createLinearGradient(0,0,w,h);q.addColorStop(0,'#9fd0e6');q.addColorStop(1,'#cfe6ea');g.fillStyle=q;g.fillRect(0,0,w,h);g.strokeStyle='rgba(30,90,130,.18)';for(let i=0;i<30;i++){g.beginPath();for(let x=0;x<=w;x+=16)g.lineTo(x,i*24+Math.sin(x/70+i)*16);g.stroke()}
      g.fillStyle='#132033';g.font='700 48px Barlow,Arial';g.textAlign='center';g.fillText('KARTU IDENTITAS',w/2,66);g.font='400 26px Barlow,Arial';g.fillText('Properti film, bukan dokumen resmi',w/2,104);g.textAlign='left';
      [['Nama','GALANG'],['Lahir','12 Maret 1999'],['Alamat','Rusun Melati, lt. 7'],['Tangan','Kidal']].forEach(([a,b],i)=>{g.font='400 32px Barlow,Arial';g.fillText(a,54,196+i*92);g.font='700 '+(i?42:66)+'px Barlow,Arial';g.fillText(b,200,200+i*92)});
      g.fillStyle='#b81b25';g.fillRect(w-318,150,264,350);g.fillStyle='#b37a55';g.beginPath();g.ellipse(w-186,318,68,88,0,0,7);g.fill();g.fillRect(w-214,380,56,60);g.fillStyle='#d5d8dd';g.beginPath();g.ellipse(w-186,506,112,86,0,Math.PI,0);g.fill();g.fillStyle='#0f0c0e';g.beginPath();g.ellipse(w-186,262,78,58,0,Math.PI,0);g.fill();for(let i=0;i<9;i++){g.beginPath();g.moveTo(w-268+i*18,262);g.lineTo(w-262+i*18,196+(i%3)*10);g.lineTo(w-240+i*18,262);g.fill()}
      g.fillStyle='#120c0a';for(const x of[-28,28]){g.beginPath();g.ellipse(w-186+x,314,9,7,0,0,7);g.fill();g.fillRect(w-204+x,292,36,7)}g.lineWidth=6;g.strokeStyle='#7c3b2f';g.beginPath();g.arc(w-186,346,26,.4,2.7);g.stroke()};
    const m=add(c,rbox(.86,.54,.012,.006),mat(0xeef2f3,.25));m.rotation.x=-Math.PI/2;const f=add(c,new T.PlaneGeometry(.84,.525),mat(0xffffff,.22,{map:tex(1024,640,face)}),0,.0075,0);f.rotation.x=-Math.PI/2;
    const jk=add(s,new T.PlaneGeometry(1.7,.9,60,40),cloth(0xb3121c),.1,.03,-.86);{const a=jk.geometry.attributes.position;for(let i=0;i<a.count;i++)a.setZ(i,.05+Math.sin(a.getX(i)*9+a.getY(i)*5)*.045+Math.sin(a.getY(i)*17)*.025);jk.geometry.computeVertexNormals();jk.rotation.x=-Math.PI/2+.05}
    for(let i=0;i<60;i++)add(s,ball(.006+rnd()*.012,12),mat(0xcfe4ff,.02,{transparent:true,opacity:.55}),(rnd()-.5)*.9,.035,(rnd()-.5)*.55,[1,.45,1]);
    const mk=add(s,rbox(.2,.24,.02,.008),mat(0xf0c81c,.5,{map:tex(128,160,(g)=>{g.fillStyle='#f3cf1d';g.fillRect(0,0,128,160);g.fillStyle='#111';g.font='700 130px Arial';g.textAlign='center';g.fillText('7',64,126)})}),-.36,.12,-.4);mk.rotation.set(-.35,.3,0);
    spot(s,0xfff0d8,5.5,[-.9,1.9,.9],[0,0,0],.45,.8);const p=point(s,0xff1826,1.5,1.3,.7,-.6),q=point(s,0x2a5cff,1.5,-1.3,.6,-.4);X.ktpU=t=>{const f=Math.sin(t*9);p.intensity=f>0?3.5:.1;q.intensity=f<0?4.5:.1}}
  {const s=X.morgue=scene(0x0a1517,3,11,.2);const tile=tex(512,512,(g)=>{g.fillStyle='#2f6467';g.fillRect(0,0,512,512);for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=rnd()*18;g.fillStyle=`rgb(${96+v},${148+v},${146+v})`;g.fillRect(x*64+2,y*64+2,60,60)}});tile.wrapS=tile.wrapT=T.RepeatWrapping;tile.repeat.set(4,2.4);
    add(s,new T.PlaneGeometry(9,5),mat(0xffffff,.35,{map:tile}),0,2.5,-2.6);const fl=add(s,new T.PlaneGeometry(9,9),mat(0x39474a,.3));fl.rotation.x=-Math.PI/2;
    const st=mat(0xaeb8bb,.3,{metalness:.9});for(let i=0;i<4;i++)for(let j=0;j<2;j++){add(s,rbox(.92,.8,.08,.03),st,-1.5+i*1,.75+j*.88,-2.55);add(s,rbox(.24,.04,.06,.015),mat(0x222a2c,.3,{metalness:.8}),-1.5+i*1,.75+j*.88,-2.48)}
    add(s,rbox(2.6,.06,.98,.025),st,0,.86,0);add(s,cyl(.09,.16,.84),st,0,.42,0);
    const b=new T.Group();b.position.set(0,.9,0);b.rotation.y=-Math.PI/2;s.add(b);sheetBody(b);
    /* tangan kiri jenazah: jam di sisi yang salah */
    const hd=new T.Group();hd.position.set(-.16,.945,.45);hd.rotation.set(0,Math.PI-.1,0);s.add(hd);const sk=mat(0x9b7a69,.65);const fa=add(hd,cyl(.036,.046,.3),sk,-.14,0,0);fa.rotation.z=Math.PI/2;const slv=add(hd,cyl(.062,.066,.17),cloth(0xb3121c),-.28,.004,0);slv.rotation.z=Math.PI/2;const pal=add(hd,rbox(.11,.034,.088,.016),sk,.062,-.004,0);for(let i=0;i<4;i++){const q=add(hd,cap(.0115,.062-Math.abs(i-1.4)*.007),sk,.15,-.012,-.033+i*.022);q.rotation.set(0,0,Math.PI/2-.22)}const th=add(hd,cap(.0125,.05),sk,.055,-.006,.06);th.rotation.set(-1.05,0,1.1);
    const w=new T.Group();w.position.set(-.035,.001,0);w.rotation.set(-Math.PI/2,0,Math.PI/2);hd.add(w);const wi=new T.Group();w.add(wi);watch(wi,.92);
    const lamp=add(s,cyl(.34,.42,.12,40),mat(0xd8dedf,.3),.1,2.45,.2);add(s,cyl(.36,.36,.02,40),glow(0xe9fbff,2.4),.1,2.38,.2);
    spot(s,0xdff6ff,9,[.1,2.36,.25],[.1,.8,.2],.85,.7);s.add(new T.HemisphereLight(0x7fb4b8,0x122022,.55));const rim=spot(s,0x69d4d0,16,[-2.2,2.6,-1.6],[.3,1.4,-.4],.6,.9,false);
    const D=cast.S();D.position.set(.32,0,-.78);s.add(D);
    /* kantong bukti */
    const bag=new T.Group();bag.position.set(.05,.93,.98);bag.rotation.set(0,.14,0);const bagP=new T.Group();s.add(bagP);bagP.add(bag);add(bagP,rbox(.75,.03,.56,.015),mat(0x1d2a2d,.45,{metalness:.3}),.05,.905,.98);add(bagP,cyl(.02,.02,.9),st,.05,.45,.98);const ph=phone(bag,callUI('Abang','Panggilan masuk','#7c0f1a','#24060c'),1.35);ph.rotation.x=-Math.PI/2;ph.position.y=.012;
    const pl=new T.Group();bag.add(pl);const pg=new T.PlaneGeometry(.27,.36,40,50);{const a=pg.attributes.position;for(let i=0;i<a.count;i++){const x=a.getX(i),y=a.getY(i);a.setZ(i,.026+Math.sin(x*60+y*23)*.0035+Math.sin(y*52-x*31)*.003)}pg.computeVertexNormals()}
    const pm=add(pl,pg,new T.MeshPhysicalMaterial({color:0xdfeef2,roughness:.08,transparent:true,opacity:.1,clearcoat:.6,depthWrite:false}));pm.rotation.x=-Math.PI/2;pm.castShadow=false;
    const lb=add(bag,new T.PlaneGeometry(.27,.06),mat(0xffffff,.6,{map:tex(512,114,(g)=>{g.fillStyle='#c8141f';g.fillRect(0,0,512,114);g.fillStyle='#fff';g.font='700 54px Barlow,Arial';g.fillText('BARANG BUKTI  07',28,76)})}),0,.031,-.155);lb.rotation.x=-Math.PI/2;
    const pl2=point(s,0xff3040,0,.05,1.16,.95,3);
    X.morgueU=(t,m)=>{bagP.visible=!!m.bag;pl2.intensity=m.bag?.12+.06*Math.sin(t*7):0;D.visible=!m.bag;rim.intensity=m.bag?4:22;if(m.bag){const z=(t-m.b0)%1;const v=z>.15&&z<.5?1:0;ph.position.x=v*Math.sin(t*170)*.0025;ph.rotation.z=v*Math.sin(t*140)*.02}
      D.head.rotation.set(.12+.03*Math.sin(t*1.3),.12*Math.sin(t*.8),0);D.face({talk:m.S||0,lid:.42,blink:m.blink,brow:-.08,look:[0,-.05]});D.arm(-1,-.2,1.08,.32,[0,0,0]);D.arm(1,.24,1.02+.03*Math.sin(t*2),.34)}}
  {const s=X.pos=scene(0x0c0d10,3,13,.12);const wall=mat(0x5b6b58,.9,{bumpMap:grit,bumpScale:1});add(s,box(4,.95,.1),wall,0,.475,-1.1);add(s,box(4,.8,.1),wall,0,2.7,-1.1);add(s,box(.9,1.6,.1),wall,-1.55,1.6,-1.1);add(s,box(.9,1.6,.1),wall,1.55,1.6,-1.1);add(s,box(.1,3.2,4),wall,-1.75,1.6,.8);
    const fr=mat(0x2a2320,.7);add(s,box(2.3,.06,.16),fr,0,.95,-1.08);add(s,box(2.3,.06,.16),fr,0,2.32,-1.08);add(s,box(.05,1.4,.12),fr,0,1.63,-1.08).visible=false;
    const gl=add(s,new T.PlaneGeometry(2.2,1.35),new T.MeshPhysicalMaterial({color:0x9fc4dd,transparent:true,opacity:.08,roughness:.05,depthWrite:false}),0,1.63,-1.05);gl.castShadow=false;gl.receiveShadow=false;gl.visible=false;
    const clk=new T.Group();clk.position.set(.93,2.62,-1.02);s.add(clk);add(clk,cyl(.2,.2,.05,40),fr).rotation.x=Math.PI/2;add(clk,new T.CircleGeometry(.175,40),mat(0xffffff,.5,{emissive:0xffffff,emissiveIntensity:.25,map:tex(256,256,(g)=>{g.fillStyle='#f4efdf';g.fillRect(0,0,256,256);g.translate(128,128);g.fillStyle='#111';g.font='700 30px Arial';g.textAlign='center';for(let i=1;i<13;i++)g.fillText(i,Math.sin(i*Math.PI/6)*98,-Math.cos(i*Math.PI/6)*98+11);g.lineCap='round';g.strokeStyle='#111';for(const[a,r,w]of[[11*Math.PI/6,54,11],[0,82,7]]){g.lineWidth=w;g.beginPath();g.moveTo(0,0);g.lineTo(Math.sin(a)*r,-Math.cos(a)*r);g.stroke()}})}),0,0,.03);
    add(s,rbox(2.4,.06,.8,.02),mat(0x4a3120,.6),0,.86,.62);const mug=add(s,cyl(.045,.04,.1),mat(0xc22a2a,.3),-.5,.94,.75);
    const mon=new T.Group();mon.position.set(.62,1.1,.6);mon.rotation.y=-2.55;s.add(mon);add(mon,rbox(.56,.42,.05,.02),mat(0x101114,.4),0,.05,0);add(mon,cyl(.03,.08,.2),mat(0x101114),0,-.15,-.03);
    spot(s,0xffcf8e,11,[.1,2.9,.9],[0,1,0],.8,.8);s.add(new T.HemisphereLight(0x53607a,0x17110c,.5));const scr=point(s,0x9fd8c8,0,.35,1.25,.55,3);
    const og=add(s,new T.PlaneGeometry(20,14),mat(0x1c1f25,.35));og.rotation.x=-Math.PI/2;og.position.set(0,-.02,-8);tower(s,-3,-10,8,7,3,.35);tower(s,5,-12,8,9,3,.35);const ol=spot(s,0xbcd3ff,60,[.9,2.6,-.2],[0,1.4,-2],.8,.8);
    const D=cast.D();D.position.set(-.12,0,.08);s.add(D);const G=cast.G();s.add(G);const rg=new T.Group();rg.position.z=-7.2;s.add(rg);const r=rain(rg,600,10,6,11);
    X.posU=(t,m)=>{r(t);G.visible=m.pass!=null;if(G.visible){const k=m.pass;G.position.set(mix(-.72,.16,k),.02+.02*Math.abs(Math.sin(k*16)),-1.95);const lookIn=ease((k-.38)*4);G.rotation.y=mix(Math.PI/2,.05,lookIn*.75);G.head.rotation.set(.03,mix(0,-.35,lookIn),0);G.face({lid:.22,smile:lookIn,lift:.3,look:[-.05,0]});G.arm(1,.24,.85,.1*Math.sin(k*16));G.arm(-1,mix(-.24,-.33,lookIn),mix(.85,1.52,lookIn),.2,[0,0,.15*Math.sin(t*9)])}
      D.position.x=m.pass!=null?-.75:-.12;scr.intensity=m.mon?2.6+.5*Math.sin(t*31):0;ol.intensity=m.pass!=null?22:8;
      const j=.012*Math.sin(t*27)+.01*Math.sin(t*41);D.head.rotation.set(m.mon?.16:.0+j,(m.look||0)+j,.03*Math.sin(t*3));D.face({talk:m.D||0,lid:.0,blink:m.blink,brow:.28,lift:1.1,look:[(m.look||0)*.5+.05*Math.sin(t*5),m.mon?-.25:0]});
      D.arm(-1,-.2+j,1.18+.05*Math.sin(t*6),.36);D.arm(1,.22+j,1.14+.05*Math.sin(t*5+1),.36)}}
  {const s=X.dark=scene(0x090a0e,2,9,.1);add(s,new T.PlaneGeometry(9,6),mat(0x2f3438,.9,{bumpMap:grit,bumpScale:2}),0,2,-1.6);
    const bl=new T.Group();s.add(bl);for(let i=0;i<9;i++)add(bl,box(1.5,.05,.02),mat(0x0a0a0a),1.25,1.35+i*.13,1.25).rotation.x=.5;bl.rotation.y=.35;
    const key=spot(s,0xffb873,60,[2.6,2.5,2.2],[0,1.5,0],.5,.5),rim=spot(s,0x5c8dff,40,[-1.6,2.3,-1.2],[0,1.5,0],.6,.8,false),fill=point(s,0x7790b5,1.2,-1.2,1.6,1.6,5),under=point(s,0x9ac7ff,0,0,1.18,.55,2.5);
    const R=cast.R();s.add(R);const ph=phone(s,callUI('Bima','Memanggil...','#24506e','#0c1b2a')),pg=phone(s,callUI('Galang','Panggilan masuk','#a81420','#2a070c'));
    X.darkU=(t,m)=>{const c=m.mode;ph.visible=c==='call';pg.visible=c==='ring';R.head.visible=c!=='call';bl.visible=c!=='reveal'&&c!=='shock'&&c!=='bima';
      key.color.set(c==='reveal'?0xff3a30:c==='bima'?0xbfe9ee:0xffb873);key.intensity=c==='reveal'?70:c==='bima'?46:c==='ring'?16:60;rim.intensity=c==='reveal'?55:c==='bima'?16:c==='call'?7:40;fill.intensity=c==='reveal'?.25:1.2;under.intensity=c==='call'?1.2:c==='ring'||c==='shock'?1.6:0;under.color.set(c==='ring'?0xff4a55:0x9ac7ff);
      const f={normal:{lid:.42,brow:-.18},call:{lid:.5,brow:.12,look:[0,-.45]},reveal:{lid:mix(.5,.34,m.k),brow:-.42,smile:.35*ease(m.k*2-1)},ring:{lid:.12,brow:.1},shock:{lid:-.05,brow:.3,lift:1.1},bima:{lid:-.12+.1*Math.sin(t*3),brow:.42,lift:.9}}[c];
      R.face({talk:m.R||0,blink:c==='reveal'||c==='bima'?0:m.blink,...f});const sh=c==='shock'||c==='bima'?.014*Math.sin(t*37)+.01*Math.sin(t*23):0;
      R.head.rotation.set(c==='call'?.24:c==='reveal'?mix(.3,.1,ease(m.k*1.6)):sh,c==='reveal'?mix(-.5,0,ease(m.k*1.8)):sh,c==='reveal'?.05:0);
      if(c==='call'){const h=R.arm(1,.09,1.3,.34,[0,0,0],[.5,-.6,0]);ph.position.copy(h.position).add(V(-.01,.075,-.028));ph.rotation.set(-.42,Math.PI*0+.12+Math.PI,0,'YXZ');R.arm(-1,-.24,.8,.05)}
      else if(c==='shock'||c==='bima'){R.arm(1,.185,1.55,.09,[0,0,0],[.7,-.6,.1]);R.arm(-1,-.24,.8,.05)}else{R.arm(1,.24,.8,.05);R.arm(-1,-.24,.8,.05)}
      if(c==='shock'||c==='bima'){ph.visible=true;ph.position.set(.182,1.585,.045);ph.rotation.set(-.12,Math.PI/2,0,'YXZ')}
      if(c==='ring'){const z=(t-m.r0-.2)%.72,v=t>m.r0+.2&&z<.42?1:0;const h=R.arm(1,.05,1.3,.36,[0,0,0],[.6,-.5,0]);pg.position.set(.05+v*Math.sin(t*180)*.003,1.375,.41);pg.rotation.set(-.12,.08,v*Math.sin(t*150)*.02)}}}
  {const s=X.roof=scene(0x0d1420,7,60,.14);const fl=add(s,new T.PlaneGeometry(12,10),mat(0x3a3d42,1,{roughnessMap:puddle,bumpMap:grit,bumpScale:2,metalness:.2}));fl.rotation.x=-Math.PI/2;fl.position.set(0,0,2.4);
    add(s,box(12,.42,.28),mat(0x595a5c,.9,{bumpMap:grit,bumpScale:2}),0,.21,-2.5);const city=new T.Group();city.position.y=-15;s.add(city);for(let i=0;i<16;i++){tower(city,-26+i*3.6,-14-rnd()*22,3.4,7+(rnd()*9|0),3,.42)}
    const tk=add(s,cyl(.7,.7,1.5,30),mat(0xd2622a,.5),2.7,1.35,-.9);for(const x of[2.3,3.1])add(s,box(.08,.7,.9),mat(0x33363a),x,.35,-.9);add(s,cyl(.03,.03,3),mat(0x33363a),-2.6,1.5,-1.8);add(s,ball(.07),glow(0xff2430,5),-2.6,3.05,-1.8);point(s,0xff2430,7,-2.6,3,-1.6,7);
    const moon=spot(s,0x9dbdff,150,[-4,7,-4],[0,.8,-1],.6,.8),front=spot(s,0xffc27a,40,[3,3.6,3.4],[0,1,-1.4],.6,.8);s.add(new T.HemisphereLight(0x5b7aa8,0x14151a,1));
    const R=cast.R(),B=cast.B(),G=cast.G();s.add(R,B,G);const u=new T.Group();s.add(u);add(u,new T.SphereGeometry(.72,8,10,0,Math.PI*2,0,Math.PI*.36),mat(0xb3121c,.5,{side:T.DoubleSide,flatShading:true}),0,-.38,0);add(u,cyl(.01,.01,1.15),mat(0xc6c9cd,.3,{metalness:1}),0,-.24,0);const ph=phone(s,callUI('Detektif','Tersambung','#1d3e57','#09131d'));const r=rain(s,1000,12,10,12,.4);
    X.roofU=(t,m)=>{r(t);const push=m.push!=null;R.visible=B.visible=push;G.visible=u.visible=ph.visible=!push;moon.intensity=m.flash?mix(150,900,m.flash):150;front.intensity=push?14:36;
      if(push){const k=m.push,w=ease(k/.45),p=ease((k-.45)/.14),f=cl((k-.58)/.42);B.position.set(0,-f*f*9+(f>0?.3*Math.sin(Math.min(1,f*3)*Math.PI):0),-2.0-p*.35-f*1.5);B.rotation.set(-p*.35-f*1.3,Math.PI,0,'YXZ');B.arm(1,mix(.24,.5,p),mix(.8,1.5,p),mix(.05,.2,p));B.arm(-1,mix(-.24,-.5,p),mix(.8,1.45,p),mix(.05,.2,p));
        R.position.set(.05,0,mix(.6,-1.3,w)-p*.12);R.rotation.y=Math.PI;R.arm(1,.13,mix(.85,1.28,ease((k-.3)/.2)),mix(.05,.55,p));R.arm(-1,-.13,mix(.85,1.28,ease((k-.3)/.2)),mix(.05,.55,p));R.head.rotation.x=f>0?.35:0}
      else{G.position.set(0,0,-1.2);G.rotation.y=-.12;G.head.rotation.set(.05,.05+.05*Math.sin(t*.9),.05);G.face({talk:m.G||0,lid:.36,blink:m.blink,smile:.55,brow:-.12,look:[0,.02]});
        G.arm(1,.19,1.55,.08,[0,0,0],[.7,-.6,.1]);ph.position.set(.183,1.585,.05).applyAxisAngle(UP,-.12).add(G.position);ph.rotation.set(-.12,Math.PI/2-.12,0,'YXZ');const hh=G.arm(-1,-.23,1.24,.27,[0,0,0],[-.4,-.7,0]);u.position.copy(hh.position).applyAxisAngle(UP,-.12).add(G.position);u.position.x+=.0;u.position.y+=.68;u.position.z+=.03}}}
  return X}

/* ---------- film ---------- */
const CAP={r4:'Orang mati... senyum.',r5:'Adik gue, Bima, dari semalam nggak angkat telepon.',d4:'Loh, kok jaketnya kayak jaket Bapak?',r6:'Harusnya Bapak nggak lihat itu.',g2:'Yang lu lihat cuma jaket gue.',g3:'Coba telepon Bima sekali lagi.',s1:'Jam tangannya di kiri, Detektif.'};
export const TINT={R:'#f4f1ea',S:'#8fe6e0',D:'#ffd98a',G:'#ff6a70'};
export async function createFilm(canvas,data){
  await Promise.all(['700 40px "Barlow Condensed"','800 40px "Barlow Condensed"','700 40px Barlow','400 40px Barlow'].map(f=>document.fonts.load(f).catch(()=>0)));
  const ren=new T.WebGLRenderer({canvas,antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});ren.setPixelRatio(1);ren.setSize(W,H,false);ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=1.25;
  ENV=new T.PMREMGenerator(ren).fromScene(new RoomEnvironment(),.04).texture;
  const X=build(),C=Object.fromEntries(data.cues.map(c=>[c.id,c])),cam=new T.PerspectiveCamera(38,W/H,.02,120);
  const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4}),comp=new EffectComposer(ren,rt);comp.setPixelRatio(1);comp.setSize(W,H);
  const rp=new RenderPass(X.street,cam),bloom=new UnrealBloomPass(new T.Vector2(W/2,H/2),.42,.6,.92);comp.addPass(rp);comp.addPass(bloom);comp.addPass(new OutputPass());
  const oc=document.createElement('canvas');oc.width=W;oc.height=H;const g=oc.getContext('2d'),ot=new T.CanvasTexture(oc);ot.colorSpace=T.NoColorSpace;ot.generateMipmaps=false;ot.minFilter=T.LinearFilter;ot.premultiplyAlpha=false;
  const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},o:{value:ot},t:{value:0},cctv:{value:0},fade:{value:1},hit:{value:0}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`varying vec2 v;uniform sampler2D tDiffuse,o;uniform float t,cctv,fade,hit;float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    void main(){vec2 u=v;vec2 c=u-.5;if(cctv>.5){u=.5+c*(.94+.22*dot(c,c));u.x+=(h(vec2(floor(u.y*90.),floor(t*12.)))-.5)*.006*step(.93,h(vec2(floor(t*12.),floor(u.y*14.))))*8.;}
    float ca=.0009+.006*hit+.002*cctv;vec3 k=vec3(texture2D(tDiffuse,u+c*ca*2.).r,texture2D(tDiffuse,u).g,texture2D(tDiffuse,u-c*ca*2.).b);
    if(cctv>.5){float l=dot(k,vec3(.3,.59,.11));k=mix(vec3(l)*vec3(.86,1.08,.95),k,.55)*1.35;k*=.82+.18*sin(v.y*900.);k+=(h(v*700.+fract(t))-.5)*.14;}
    k*=1.-dot(c,c)*1.05;k+=(h(v*vec2(720.,1280.)*.013+fract(t*7.3))-.5)*.045;k+=hit*.25;k*=fade;vec4 s=texture2D(o,v);gl_FragColor=vec4(mix(k,s.rgb,s.a),1.);}`});
  fin.uniforms.o.value=ot;comp.addPass(fin);
  const cut=[[0,'jalan'],[C.r3.a-.15,'ktp'],[C.s1.a-.3,'mayat'],[C.s2.a-.05,'jam'],[C.s3.a-.1,'mayat2'],[C.d1.a-.15,'pos'],[C.d2.a-.03,'lewat'],[C.r4.a-.3,'raka'],[C.r5.a-.3,'telepon'],[C.d3.a-.15,'cctv'],[C.d4.a-.15,'curiga'],[C.d4.b+.2,'topeng'],[C.r7.a-.15,'dorong'],[data.ring,'ring'],[C.g1.a-.2,'galang'],[C.r8.a-.12,'kaget'],[C.g2.a-.15,'galang2'],[C.g3.a-.15,'galang3'],[data.bag,'bukti'],[C.r9.a-.45,'bima'],[C.r9.b+.3,'tamat']].map(([a,n],i,q)=>({a,n,b:i<q.length-1?q[i+1][0]:DUR}));
  const look=(p,q,f)=>{cam.position.set(...p);cam.fov=f;cam.updateProjectionMatrix();cam.up.set(0,1,0);cam.lookAt(...q)},L3=(a,b,k)=>a.map((x,i)=>mix(x,b[i],k));
  function wrap(s,max){const o=[''];for(const w of s.split(' ')){const n=(o[o.length-1]+' '+w).trim();if(g.measureText(n).width>max&&o[o.length-1])o.push(w);else o[o.length-1]=n}return o}
  function overlay(t,n){g.clearRect(0,0,W,H);g.textAlign='center';g.lineJoin='round';
    if(n==='cctv'){g.textAlign='left';g.font='700 34px "Barlow Condensed",Arial';g.fillStyle='#fff';g.fillText('CAM 07  ATAP',44,150);g.fillText('21:00:'+String(40+(t*3|0)%20).padStart(2,'0'),44,190);if(t*2%2<1.2){g.fillStyle='#ff2a35';g.beginPath();g.arc(W-130,139,11,0,7);g.fill()}g.fillStyle='#fff';g.fillText('REC',W-108,150);g.textAlign='center'}
    const c=data.cues.filter(c=>t>=c.a-.05&&t<c.b+.22).pop();if(c&&n!=='tamat'){g.font='800 58px "Barlow Condensed",Arial Narrow,Arial';const s=wrap(CAP[c.id]||c.text,590);s.forEach((l,i)=>{const y=1010+(i-(s.length-1)/2)*64;g.lineWidth=12;g.strokeStyle='rgba(8,6,8,.92)';g.strokeText(l,W/2,y);g.fillStyle=TINT[c.who];g.fillText(l,W/2,y)})}
    if(n==='tamat'){const a=C.r9.b+.3,k=cl((t-a-.35)/.5),q=cl((t-a-1.3)/.6);g.globalAlpha=k;g.fillStyle='#d3152a';g.font='800 190px "Barlow Condensed",Arial Narrow,Arial';g.fillText('GALANG',W/2,650);g.globalAlpha=q;g.fillStyle='#f4f1ea';g.font='700 46px "Barlow Condensed",Arial';g.fillText('masih hidup.',W/2,722);g.globalAlpha=1}
    ot.needsUpdate=true}
  function render(t){t=cl(t,0,DUR-.001);const s=cut.find(q=>t>=q.a&&t<q.b),k=(t-s.a)/(s.b-s.a),n=s.n;const cue=data.cues.find(c=>t>=c.a-.03&&t<c.b+.08),mv=data.mouth[Math.min(data.mouth.length-1,t*30|0)]||0,m={blink:Math.pow(Math.max(0,Math.sin(t*1.7+1)),60)};if(cue)m[cue.who]=mv;
    const sx=.004*Math.sin(t*1.9)+.003*Math.sin(t*3.1),sy=.004*Math.sin(t*2.3);let cc=0,hit=Math.max(0,1-(t-s.a)*7)*(['topeng','dorong','galang','bukti'].includes(n)?1:0),fade=1;
    if(n==='jalan'){X.streetU(t);rp.scene=X.street;const e=ease(k*1.3);look(L3([1.3,7.2,5.8],[.75,1.9,3.7],e),L3([0,6.2,-6],[.12,.72,-1.7],e),46);fade=cl(t*2)}
    else if(n==='ktp'){X.ktpU(t);rp.scene=X.ktp;look(L3([.1,2.25,1.1],[.0,1.95,.75],ease(k)),[0,.02,.04],36)}
    else if(n==='mayat'||n==='mayat2'){X.morgueU(t,m);rp.scene=X.morgue;const b=n==='mayat2';look(b?L3([.5,1.62,.75],[.44,1.62,.55],k):L3([.75,1.75,2.35],[.6,1.65,1.85],ease(k)),b?[.33,1.53,-.75]:[.22,1.2,-.4],b?34:42)}
    else if(n==='jam'){X.morgueU(t,m);rp.scene=X.morgue;look(L3([-.02,1.5,1.05],[-.1,1.36,.82],ease(k)),[-.14,.93,.45],30)}
    else if(n==='pos'){X.posU(t,m);rp.scene=X.pos;look(L3([.32,1.62,1.75],[.1,1.62,1.2],ease(k*1.6)),[-.1,1.52,0],38)}
    else if(n==='lewat'){m.pass=cl(k*.9+.05);m.look=2.6;X.posU(t,m);rp.scene=X.pos;look(L3([.2,1.62,1.3],[.12,1.64,.0],ease(k*1.2)),[.05,1.58,-2],40)}
    else if(n==='raka'){m.mode='normal';X.darkU(t,m);rp.scene=X.dark;look(L3([.34,1.63,1.15],[.26,1.62,.95],k),[.0,1.55,0],33)}
    else if(n==='telepon'){m.mode='call';X.darkU(t,m);rp.scene=X.dark;look(L3([-.1,1.74,.0],[-.06,1.68,.07],k),[.07,1.37,.36],42)}
    else if(n==='cctv'){m.push=cl(k*1.02);X.roofU(t,m);rp.scene=X.roof;look([2.0,3.7,2.5],[-.05,.75,-1.6],44);cc=1}
    else if(n==='curiga'){m.mon=1;m.look=mix(.55,.05,ease((k-.35)*3));X.posU(t,m);rp.scene=X.pos;look(L3([.1,1.6,1.12],[.02,1.6,.88],ease(k)),[-.1,1.55,0],36)}
    else if(n==='topeng'){m.mode='reveal';m.k=k;X.darkU(t,m);rp.scene=X.dark;look(L3([.0,1.42,1.95],[.0,1.6,.8],ease(k)),L3([0,1.32,0],[0,1.57,0],ease(k)),36)}
    else if(n==='dorong'){m.push=cl(.2+k*.85);m.flash=Math.max(0,1-(t-s.a)*2.2);X.roofU(t,m);rp.scene=X.roof;look(L3([-1.9,.75,.9],[-1.5,.95,.2],k),[.1,1.0,-2.0],48)}
    else if(n==='ring'){m.mode='ring';m.r0=data.ring;X.darkU(t,m);rp.scene=X.dark;look(L3([.12,1.5,1.12],[.08,1.46,.9],ease(k)),[.04,1.40,.35],36)}
    else if(n.startsWith('galang')){X.roofU(t,m);rp.scene=X.roof;if(n==='galang')look(L3([.7,1.35,2.6],[.45,1.45,1.25],ease(k)),[0,1.42,-1.2],42);else if(n==='galang2')look(L3([-.75,1.34,-.3],[-.62,1.36,-.35],k),[-.13,1.3,-1.02],44);else look(L3([.1,1.62,.05],[.03,1.61,-.28],ease(k)),[0,1.55,-1.2],36)}
    else if(n==='kaget'){m.mode='shock';X.darkU(t,m);rp.scene=X.dark;look([-.16+sx*3,1.6+sy*3,.98-k*.12],[.02,1.57,0],36)}
    else if(n==='bukti'){m.bag=1;m.b0=data.bag;X.morgueU(t,m);rp.scene=X.morgue;const e=ease(k*1.1);look(L3([.3,1.72,2.1],[.07,1.56,1.4],e),L3([0,1.0,.4],[.05,.93,.93],e),40)}
    else{m.mode='bima';X.darkU(t,m);rp.scene=X.dark;look(L3([.02,1.6,.95],[0,1.6,.72],ease(k)),[0,1.57,0],36);if(n==='tamat')fade=0}
    cam.position.x+=sx;cam.position.y+=sy;fin.uniforms.t.value=t;fin.uniforms.cctv.value=cc;fin.uniforms.hit.value=hit;fin.uniforms.fade.value=fade;overlay(t,n);comp.render()}
  return{render,cut}}
