// desenho da bonequinha e utilitarios (extraido de ../ar_noite_toda/anim.html)
const cv=document.getElementById('c');let ctx=cv.getContext('2d');const Wd=1080,Hd=1920,V0=DATA.v0,W=DATA.words;
const T=i=>W[i].t+V0, clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), lerp=(a,b,k)=>a+(b-a)*k;
const eo=k=>1-Math.pow(1-clamp(k),3), eio=k=>{k=clamp(k);return k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2};
const back=k=>{k=clamp(k);const c=2.2;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const pop=(t,t0,d=.28)=>t<t0?0:back((t-t0)/d);
const OUT='#2b1a12',F='"Inter","Inter Black",sans-serif';
window.SFX=[];const sfxSeen=new Set();function sfx(kind,t0){const k=kind+t0.toFixed(3);if(!sfxSeen.has(k)){sfxSeen.add(k);SFX.push({k:kind,t:+t0.toFixed(3)})}}
function rr(x,y,w,h,r){ctx.beginPath();ctx.roundRect(x,y,w,h,r)}
function fs(fill,stroke,lw=6){if(fill){ctx.fillStyle=fill;ctx.fill()}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=lw;ctx.lineJoin='round';ctx.stroke()}}
function txt(s,x,y,size,fill,o={}){ctx.save();ctx.font=`${o.w||900} ${size}px ${F}`;ctx.textAlign=o.al||'center';ctx.textBaseline='middle';if(o.st){ctx.strokeStyle=o.st;ctx.lineWidth=o.lw||size*.22;ctx.lineJoin='round';ctx.strokeText(s,x,y)}ctx.fillStyle=fill;ctx.fillText(s,x,y);ctx.restore()}
function tw(s,size){ctx.save();ctx.font=`900 ${size}px ${F}`;const w=ctx.measureText(s).width;ctx.restore();return w}
// etiqueta que "pula" na tela no instante t0
function chip(t,t0,s,x,y,bg,o={}){const p=pop(t,t0);if(p<=0)return;sfx(o.sfx||'pop',t0);const size=o.size||46,fg=o.fg||'#fff',w=tw(s,size)+size*1.1,h=size*1.75;
  ctx.save();ctx.translate(x,y);ctx.rotate((o.rot||0)+(1-clamp((t-t0)/.3))*-.08);ctx.scale(p,p);
  ctx.shadowColor='rgba(0,0,0,.28)';ctx.shadowBlur=0;ctx.shadowOffsetY=8;rr(-w/2,-h/2,w,h,h*.28);fs(bg,null);ctx.shadowColor='transparent';rr(-w/2,-h/2,w,h,h*.28);fs(null,OUT,6);
  txt(s,0,3,size,fg);ctx.restore()}
function check(x,y,s,c='#fff'){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.moveTo(-14,0);ctx.lineTo(-4,11);ctx.lineTo(16,-13);ctx.strokeStyle=c;ctx.lineWidth=8;ctx.lineCap='round';ctx.lineJoin='round';ctx.stroke();ctx.restore()}
function chipCheck(t,t0,s,x,y,o={}){const size=o.size||50;const p=pop(t,t0);if(p<=0)return;chip(t,t0,'    '+s,x,y,'#22a05a',{...o,size,sfx:'ding'});const w=tw('    '+s,size)+size*1.1;ctx.save();ctx.translate(x,y);ctx.scale(p,p);check(-w/2+size*.95,2,size/34);ctx.restore()}
function badgeNum(t,t0,n,x,y){const p=pop(t,t0,.35);if(p<=0)return;sfx('boom',t0);ctx.save();ctx.translate(x,y);ctx.scale(p,p);ctx.rotate(-.08);ctx.beginPath();ctx.arc(0,0,92,0,7);fs('#ffcf2e',OUT,8);txt(n,0,6,128,OUT);ctx.restore()}

// ---------- cenario ----------
function room(t,night,o={}){
  const wall=night?'#8d93a6':'#e9d2ad', stripe=night?'#878da1':'#e3caa2';
  ctx.fillStyle=wall;ctx.fillRect(-60,-60,Wd+120,1440);ctx.fillStyle=stripe;for(let x=-60;x<Wd+60;x+=90)ctx.fillRect(x,-60,45,1440);
  // piso
  ctx.fillStyle=night?'#93603f':'#c48550';ctx.fillRect(-60,1380,Wd+120,620);ctx.strokeStyle=night?'#7b4f33':'#a96f41';ctx.lineWidth=5;
  for(let i=1;i<6;i++){const y=1380+i*i*18+i*40;ctx.beginPath();ctx.moveTo(-60,y);ctx.lineTo(Wd+60,y);ctx.stroke()}
  for(let i=0;i<8;i++){const x=i*170-40+(i%2)*60;ctx.beginPath();ctx.moveTo(x,1380+((i*37)%3)*58+((i*37)%3)**2*18);ctx.lineTo(x-20,1380+(((i*37)%3)+1)*58+(((i*37)%3)+1)**2*18);ctx.stroke()}
  ctx.fillStyle=night?'#6b4a36':'#8a5a34';ctx.fillRect(-60,1362,Wd+120,26);
  if(o.window!==false) windowW(t,o.wx??70,o.wy??860,night);
}
function windowW(t,x,y,night){ctx.save();rr(x,y,230,210,10);fs(night?'#1e2a4d':'#8fd3f4',null);ctx.clip();
  if(night){ctx.fillStyle='#f7f1c8';ctx.beginPath();ctx.arc(x+150,y+80,38,0,7);ctx.fill();ctx.fillStyle='#1e2a4d';ctx.beginPath();ctx.arc(x+134,y+70,34,0,7);ctx.fill();
    ctx.fillStyle='#fff';[[40,50],[80,150],[190,160],[60,100],[200,40]].forEach(([a,b],i)=>{ctx.globalAlpha=.5+.5*Math.sin(t*3+i*2);ctx.beginPath();ctx.arc(x+a,y+b,4,0,7);ctx.fill()});ctx.globalAlpha=1}
  else{ctx.fillStyle='#fff';const cx=x+((t*14)%330)-60;[[0,0,30],[34,8,24],[-30,10,22]].forEach(([a,b,r])=>{ctx.beginPath();ctx.arc(cx+a,y+70+b,r,0,7);ctx.fill()});ctx.fillStyle='#ffd84a';ctx.beginPath();ctx.arc(x+185,y+45,26,0,7);ctx.fill()}
  ctx.restore();rr(x,y,230,210,10);fs(null,night?'#d9dce6':'#fff',16);rr(x,y,230,210,10);fs(null,OUT,5);ctx.fillStyle=night?'#d9dce6':'#fff';ctx.fillRect(x+109,y,12,210);ctx.fillRect(x,y+99,230,12)}
// ar-condicionado split. o: s escala, on, temp, cor do visor, shake, open(filtro), dirt
function ac(t,x,y,o={}){const s=o.s||1,w=400,h=130;ctx.save();ctx.translate(x+(o.shake?Math.sin(t*70)*o.shake:0),y+(o.shake?Math.cos(t*55)*o.shake*.6:0));ctx.scale(s,s);
  if(o.on){ctx.save();ctx.lineCap='round';for(let i=0;i<5;i++){const xx=-150+i*75,ph=t*(o.speed||2.2)+i*.9,al=.75;ctx.strokeStyle=`rgba(190,232,255,${al})`;ctx.lineWidth=11;ctx.beginPath();for(let k=0;k<=20;k++){const yy=h/2+16+k*((o.len||230)/20),dx=Math.sin(ph*2-k*.45)*16*(k/20+.3);k?ctx.lineTo(xx+dx,yy):ctx.moveTo(xx+dx,yy)}ctx.globalAlpha=1;ctx.stroke()}ctx.restore()}
  ctx.shadowColor='rgba(0,0,0,.22)';ctx.shadowOffsetY=10;rr(-w/2,-h/2,w,h,26);fs('#fbfbf8',null);ctx.shadowColor='transparent';rr(-w/2,-h/2,w,h,26);fs(null,OUT,6);
  ctx.fillStyle='#e3e6ea';rr(-w/2+18,h/2-40,w-36,22,10);ctx.fill();ctx.strokeStyle='#b9bec6';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-w/2+26,h/2-29);ctx.lineTo(w/2-26,h/2-29);ctx.stroke();
  ctx.strokeStyle='#d5d9de';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-w/2+20,-h/2+34);ctx.lineTo(w/2-20,-h/2+34);ctx.stroke();
  if(o.open){ // tampa aberta mostrando o filtro
    rr(-w/2+26,-h/2+44,w-52,62,8);fs('#cfd6dc',OUT,4);ctx.save();rr(-w/2+26,-h/2+44,w-52,62,8);ctx.clip();ctx.strokeStyle='#9aa4ad';ctx.lineWidth=2;for(let i=0;i<30;i++){ctx.beginPath();ctx.moveTo(-w/2+26+i*12,-h/2+44);ctx.lineTo(-w/2+26+i*12,-h/2+106);ctx.stroke()}for(let j=0;j<5;j++){ctx.beginPath();ctx.moveTo(-w/2+26,-h/2+44+j*12);ctx.lineTo(w/2-26,-h/2+44+j*12);ctx.stroke()}
    const d=clamp(o.dirt||0);if(d>0){for(let i=0;i<46;i++){const a=(i*97.3)%348,b=(i*53.7)%62,r=10+((i*31)%16);ctx.globalAlpha=clamp(d*1.6-(i/46)*.6)*.85;ctx.fillStyle=i%3?'#6e5a3c':'#8a7450';ctx.beginPath();ctx.arc(-w/2+26+a,-h/2+44+b,r,0,7);ctx.fill()}ctx.globalAlpha=1}ctx.restore()}
  // visor
  rr(w/2-96,-h/2+44,70,36,8);fs('#1d2330',null);ctx.fillStyle=o.on?(o.led||'#4be37a'):'#e2483b';ctx.beginPath();ctx.arc(w/2-116,-h/2+62,7,0,7);ctx.fill();
  if(o.temp)txt(o.temp,w/2-61,-h/2+63,26,o.tc||'#7fe3ff');
  ctx.restore()}
function snow(t,x,y,w,h,n=16){ctx.save();ctx.strokeStyle='#fff';ctx.lineWidth=4;ctx.lineCap='round';for(let i=0;i<n;i++){const px=x+((i*127.1)%w)+Math.sin(t*2+i)*14,py=y+((t*90+i*71.3)%h),r=8+(i%3)*3;ctx.globalAlpha=.9*(1-((t*90+i*71.3)%h)/h*.6);for(let a=0;a<3;a++){const an=a*Math.PI/3+t+i;ctx.beginPath();ctx.moveTo(px-Math.cos(an)*r,py-Math.sin(an)*r);ctx.lineTo(px+Math.cos(an)*r,py+Math.sin(an)*r);ctx.stroke()}}ctx.restore()}
function bed(t,x,y,o={}){ // x,y = canto inferior esquerdo; cabeceira a direita
  ctx.save();ctx.translate(x,y);rr(380,-250,70,250,14);fs('#8a5630',OUT,6);rr(-10,-70,440,70,10);fs('#a0673a',OUT,6);rr(0,-130,420,70,18);fs('#fdfdfb',OUT,6);
  rr(290,-168,120,54,22);fs('#fff',OUT,6);
  if(o.head){ctx.save();ctx.translate(345,-150+(o.sit?-o.sit*120:0));if(!o.sit)ctx.rotate(.12);girlHead(t,{s:.62,sleep:o.sleep,hot:o.hot,mouth:o.sleep?0:.25,smile:o.smile});ctx.restore()}
  if(o.sit){ctx.save();ctx.translate(345,-118);rr(-44,-o.sit*70,88,o.sit*70+20,20);fs('#b3122b',OUT,6);ctx.restore()}
  rr(-6,-128,300,92,18);fs('#3f77c9',OUT,6);ctx.strokeStyle='#2f5fa8';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(40,-128);ctx.quadraticCurveTo(70,-90,50,-40);ctx.moveTo(170,-128);ctx.quadraticCurveTo(200,-90,180,-40);ctx.stroke();
  rr(-10,-12,20,26,4);fs('#6b4022',OUT,5);rr(410,-12,20,26,4);fs('#6b4022',OUT,5);ctx.restore()}
function zzz(t,x,y){for(let i=0;i<3;i++){const k=((t*.6+i/3)%1);ctx.globalAlpha=1-k;txt('z',x+k*70+i*8,y-k*120,34+k*40,'#fff',{st:OUT,lw:8})}ctx.globalAlpha=1}
// ---------- personagem (moca de cabelo cacheado, polo vermelha) ----------
function curls(r,front){const N=front?9:26;for(let i=0;i<N;i++){let a,d,rad;if(front){a=Math.PI*(1.12+.76*i/(N-1));d=r*.93;rad=r*.3}else{a=Math.PI*(.02+.96*i/(N-1))+Math.PI;const ring=i%2;a=Math.PI*(-.18+1.36*(i/(N-1)))+Math.PI;d=r*(ring?1.12:1.3);rad=r*(ring?.36:.3)}
    const cx=Math.cos(a)*d,cy=Math.sin(a)*d*(front?1:1.05)+(front?0:r*.25);ctx.beginPath();ctx.arc(cx,cy,rad,0,7);fs(i%3==1?'#a8672c':'#5a3418',OUT,front?4:5)}
  if(!front){for(let i=0;i<8;i++){const sd=i<4?-1:1,k=(i%4);ctx.beginPath();ctx.arc(sd*r*(1.08+.06*(k%2)),r*(.35+k*.36),r*.34,0,7);fs(k%2?'#a8672c':'#5a3418',OUT,5)}}}
function girlHead(t,o={}){const s=o.s||1,r=72;ctx.save();ctx.scale(s,s);curls(r,false);
  ctx.beginPath();ctx.arc(0,0,r,0,7);fs('#f3cba8',OUT,6);curls(r,true);
  const blink=o.sleep?1:((t*1.0+.3)%3.4<.12?1:0),ex=26,ey=4;
  ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.lineCap='round';
  for(const sd of[-1,1]){if(blink){ctx.beginPath();ctx.arc(sd*ex,ey+2,10,.15*Math.PI,.85*Math.PI);ctx.stroke()}else{ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(sd*ex,ey,13,o.wide?17:14,0,0,7);ctx.fill();ctx.stroke();ctx.fillStyle=OUT;ctx.beginPath();ctx.arc(sd*ex+(o.lx||0)*5,ey+2+(o.ly||0)*4,7,0,7);ctx.fill();ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(sd*ex+(o.lx||0)*5+3,ey-1+(o.ly||0)*4,2.5,0,7);ctx.fill()}
    ctx.beginPath();const by=ey-24-(o.wide?6:0)+(o.hot?4:0);ctx.moveTo(sd*(ex-12),by+(o.hot?-5:2));ctx.quadraticCurveTo(sd*ex,by-6,sd*(ex+12),by+(o.hot?5:1));ctx.stroke()}
  ctx.fillStyle='rgba(226,88,88,.35)';for(const sd of[-1,1]){ctx.beginPath();ctx.ellipse(sd*44,30,12,7,0,0,7);ctx.fill()}
  const m=o.mouth||0;ctx.fillStyle='#b3122b';ctx.strokeStyle=OUT;ctx.lineWidth=4;if(o.hot){ctx.beginPath();ctx.ellipse(0,40,13,9+m*6,0,0,7);ctx.fill();ctx.stroke()}else if(m>.12){const d=10+m*24;ctx.beginPath();ctx.moveTo(-21,33);ctx.quadraticCurveTo(0,33+d*2,21,33);ctx.quadraticCurveTo(0,30,-21,33);ctx.closePath();ctx.fillStyle='#5e0c18';ctx.fill();ctx.save();ctx.clip();ctx.fillStyle='#fff';ctx.fillRect(-16,30,32,8);ctx.fillStyle='#e8747c';ctx.beginPath();ctx.ellipse(0,33+d*.95,11,6,0,0,7);ctx.fill();ctx.restore();ctx.strokeStyle='#b3122b';ctx.lineWidth=5;ctx.stroke()}else{ctx.beginPath();ctx.moveTo(-17,34);ctx.quadraticCurveTo(0,o.smile===false?34:50,17,34);ctx.strokeStyle='#b3122b';ctx.lineWidth=7;ctx.stroke()}
  if(o.hot){ctx.fillStyle='#7fd0ff';ctx.strokeStyle=OUT;ctx.lineWidth=3;for(let i=0;i<3;i++){const k=((t*1.2+i*.37)%1),dx=[-58,60,-30][i],dy=-30+k*70;ctx.globalAlpha=1-k*.7;ctx.beginPath();ctx.moveTo(dx,dy-12);ctx.quadraticCurveTo(dx+9,dy+4,dx,dy+8);ctx.quadraticCurveTo(dx-9,dy+4,dx,dy-12);ctx.fill();ctx.stroke()}ctx.globalAlpha=1}
  ctx.restore()}
const POSE={idle:[.12,.25,.12,.25],point:[.12,.25,2.15,.1],pointUp:[.12,.25,2.75,.05],cheer:[2.7,.2,2.7,.2],shock:[1.9,.9,1.9,.9],think:[.12,.25,.9,2.1],shrug:[1.0,1.3,1.0,1.3],hip:[.5,-1.6,2.3,.1]};
function girl(t,x,y,o={}){const s=o.s||1,pA=POSE[o.pose||'idle'],pB=POSE[o.from||o.pose||'idle'],k=eo(o.k??1),ang=pA.map((a,i)=>lerp(pB[i],a,k));
  const bob=Math.sin(t*3.2)*4,talk=speaking(t)?(.35+.65*Math.abs(Math.sin(t*17))):0,jump=o.jump?-Math.abs(Math.sin(t*7))*26*o.jump:0;
  ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='rgba(0,0,0,.2)';ctx.beginPath();ctx.ellipse(0,4,74,15,0,0,7);ctx.fill();ctx.translate(0,jump);
  for(const sd of[-1,1]){rr(sd*26-19,-100,38,96,14);fs('#1b1b22',OUT,6);rr(sd*28-24,-16,52,24,12);fs('#fff',OUT,5)}
  ctx.translate(0,bob);
  const arm=(sd,a1,a2,back)=>{const wav=o.wave?Math.sin(t*9)*.25:0;a1+=Math.sin(t*2.2+sd)*.04+(sd>0?wav:-wav*.0);const sx=sd*46,sy=-196,L=50,ex=sx+sd*Math.sin(a1)*L,ey=sy+Math.cos(a1)*L,a3=a1+a2,hx=ex+sd*Math.sin(a3)*L,hy=ey+Math.cos(a3)*L;
    ctx.lineCap='round';ctx.strokeStyle=OUT;ctx.lineWidth=40;ctx.beginPath();ctx.moveTo(sx,sy);ctx.lineTo(ex,ey);ctx.lineTo(hx,hy);ctx.stroke();ctx.strokeStyle='#f3cba8';ctx.lineWidth=28;ctx.beginPath();ctx.moveTo(ex,ey);ctx.lineTo(hx,hy);ctx.stroke();ctx.strokeStyle='#b3122b';ctx.lineWidth=30;ctx.beginPath();ctx.moveTo(sx,sy);ctx.lineTo(lerp(sx,ex,.8),lerp(sy,ey,.8));ctx.stroke();
    ctx.beginPath();ctx.arc(hx,hy,19,0,7);fs('#f3cba8',OUT,5)};
  arm(-1,ang[0],ang[1]);
  rr(-52,-216,104,128,30);fs('#b3122b',OUT,6);ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(-22,-216);ctx.lineTo(0,-186);ctx.lineTo(22,-216);ctx.closePath();ctx.fillStyle='#f3cba8';ctx.fill();ctx.strokeStyle=OUT;ctx.lineWidth=5;ctx.stroke();
  ctx.beginPath();ctx.moveTo(-30,-218);ctx.lineTo(-6,-180);ctx.moveTo(30,-218);ctx.lineTo(6,-180);ctx.strokeStyle='#8f0e22';ctx.lineWidth=7;ctx.stroke();
  arm(1,ang[2],ang[3]);
  ctx.translate(0,-292+bob*.4);ctx.rotate(Math.sin(t*1.7)*.03+(o.tilt||0));girlHead(t,{mouth:o.quiet?0:talk,wide:o.wide,hot:o.hot,lx:o.lx??.6,ly:o.ly||0,smile:o.smile});
  ctx.restore()}
function speaking(t){for(let i=0;i<W.length;i++){const a=W[i].t+V0;if(t<a)return false;if(t<a+W[i].d+.04)return true}return false}
