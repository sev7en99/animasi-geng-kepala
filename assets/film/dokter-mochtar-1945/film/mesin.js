/* © 2026 @Ikona_Oni (Telegram). Hak cipta dilindungi. Lihat HAK-CIPTA.md */
// ALAT: fungsi kecil yang dipakai semua berkas film.
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {T};
export const V=(x,y,z)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,S=Math.sin,PI=Math.PI,ease=k=>{k=cl(k);return k*k*(3-2*k)};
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

