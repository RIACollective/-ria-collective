/* Animated Frutiger Aero background: gold line bundles, glass ribbons, hexes and rising bubbles */
(()=>{
const cv=document.getElementById('bg'),x=cv.getContext('2d');
const still=matchMedia('(prefers-reduced-motion: reduce)');
let W=0,H=0,D=1,t=0,run=true;
const isDark=()=>{const th=document.documentElement.dataset.theme;return th?th==='dark':matchMedia('(prefers-color-scheme: dark)').matches};
let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const B=Array.from({length:12},()=>({x:rnd(),y:rnd(),r:8+rnd()*34,v:.00015+rnd()*.00035,w:rnd()*6.28}));
const size=()=>{D=Math.min(devicePixelRatio||1,1.5);W=innerWidth;H=innerHeight;cv.width=W*D;cv.height=H*D;x.setTransform(D,0,0,D,0,0)};
const ro=new ResizeObserver(size);ro.observe(document.documentElement);size();
const bundle=(y0,amp,f,sp,n,col,ph)=>{x.lineWidth=1;for(let i=0;i<n;i++){x.strokeStyle=col.replace('A',(0.12+0.5*(1-i/n)).toFixed(2));x.beginPath();for(let px=-20;px<=W+20;px+=14){const k=px/W;const y=y0*H+Math.sin(k*f*6.28+t*sp+i*.09+ph)*amp*H+Math.sin(k*3.1-t*sp*.6+i*.05)*amp*.5*H+i*3.2;px<0?x.moveTo(px,y):x.lineTo(px,y)}x.stroke()}};
const ribbon=(y0,amp,sp,th,c1,c2,ph)=>{const g=x.createLinearGradient(0,y0*H-th,0,y0*H+th*2);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g;x.beginPath();const pts=[];for(let px=-20;px<=W+20;px+=20){const k=px/W;pts.push([px,y0*H+Math.sin(k*5.2+t*sp+ph)*amp*H+k*k*H*.08])}pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));for(let i=pts.length-1;i>=0;i--){const p=pts[i];x.lineTo(p[0],p[1]+th*(0.6+0.4*Math.sin(p[0]/W*4+t*sp*1.3)))}x.closePath();x.fill()};
const hexes=dk=>{const s=26,hh=s*Math.sqrt(3);x.strokeStyle=dk?'rgba(227,163,116,.07)':'rgba(209,102,26,.09)';x.lineWidth=1;const off=(t*6)%(s*3);for(let r=0;r*hh*.5<H*.5;r++){const y=H*.55+r*hh*.5;for(let q=-1;q*s*3<W+s*3;q++){const cx=q*s*3+(r%2?s*1.5:0)-off;x.beginPath();for(let a=0;a<6;a++){const an=a*Math.PI/3;x.lineTo(cx+s*.55*Math.cos(an),y+s*.55*Math.sin(an))}x.closePath();x.stroke()}}};
const frame=()=>{
  const dk=isDark();
  const g=x.createLinearGradient(0,0,0,H);
  if(dk){g.addColorStop(0,'#170000');g.addColorStop(.6,'#1f0000');g.addColorStop(1,'#2b0000')}else{g.addColorStop(0,'#fffdf8');g.addColorStop(.55,'#faf0e8');g.addColorStop(1,'#ecc1a2')}
  x.fillStyle=g;x.fillRect(0,0,W,H);
  const sun=x.createRadialGradient(W*.82,H*.15,0,W*.82,H*.15,Math.max(W,H)*.55);sun.addColorStop(0,dk?'rgba(214,118,50,.28)':'rgba(233,181,144,.45)');sun.addColorStop(1,'rgba(220,138,79,0)');x.fillStyle=sun;x.fillRect(0,0,W,H);
  hexes(dk);
  ribbon(.62,.06,.25,H*.18,dk?'rgba(217,128,65,.30)':'rgba(229,170,127,.55)',dk?'rgba(84,0,0,.10)':'rgba(205,89,7,.25)',0);
  ribbon(.74,.05,-.2,H*.2,dk?'rgba(206,93,11,.35)':'rgba(209,102,26,.55)',dk?'rgba(56,0,0,.15)':'rgba(81,0,0,.30)',2);
  bundle(.30,.05,1.1,.35,22,dk?'rgba(227,163,116,A)':'rgba(209,102,26,A)',0);
  bundle(.55,.07,.8,-.28,26,dk?'rgba(214,119,51,A)':'rgba(158,52,0,A)',1.7);
  bundle(.82,.04,1.4,.22,18,dk?'rgba(237,194,163,A)':'rgba(255,255,255,A)',3.1);
  for(const b of B){b.y-=b.v*16;if(b.y<-.1){b.y=1.1;b.x=rnd()}const bx=(b.x+Math.sin(t*.4+b.w)*.02)*W,by=b.y*H;const rg=x.createRadialGradient(bx-b.r*.35,by-b.r*.4,b.r*.1,bx,by,b.r);rg.addColorStop(0,'rgba(255,255,255,.9)');rg.addColorStop(.45,dk?'rgba(230,171,129,.25)':'rgba(241,207,183,.35)');rg.addColorStop(1,dk?'rgba(209,101,24,.35)':'rgba(209,102,26,.35)');x.fillStyle=rg;x.beginPath();x.arc(bx,by,b.r,0,6.283);x.fill();x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=1;x.stroke()}
};
const loop=()=>{if(!run)return;t+=.016;frame();requestAnimationFrame(loop)};
const start=()=>{run=!still.matches&&!document.hidden;if(run)requestAnimationFrame(loop);else frame()};
document.addEventListener('visibilitychange',start);still.addEventListener('change',start);
new MutationObserver(()=>{if(!run)frame()}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
start();
})();
