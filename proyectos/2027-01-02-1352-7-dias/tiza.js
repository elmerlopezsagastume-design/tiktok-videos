// Pizarra de tiza en vertical: letras de un solo trazo que se escriben solas, figuras que tiemblan un poco y grano fijo al pizarrón.
export const W=1080,H=1920,PI=Math.PI,TAU=PI*2,sin=Math.sin,cos=Math.cos;
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,lerp=(a,b,u)=>a+(b-a)*u,seg=(t,a,b)=>clamp((t-a)/(b-a)),eo=u=>1-(1-u)**3,eio=u=>u<.5?4*u*u*u:1-(-2*u+2)**3/2,ss=u=>{u=clamp(u);return u*u*(3-2*u)},back=u=>{u=clamp(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2};
export const hs=(i,s=0)=>{const n=sin(i*127.1+s*311.7+74.7)*43758.5453;return n-Math.floor(n)};
const n1=(x,s)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hs(i,s),hs(i+1,s),u)};
export const C={w:'#F4F1E6',y:'#FFD34D',o:'#FF8F66'};
// ---------- grano: qué puntos del pizarrón agarran tiza
const N=512;function pn(cells,sd){const o=new Float32Array(N*N),p=N/cells;for(let y=0;y<N;y++){const fy=y/p,iy=Math.floor(fy),uy=ss(fy-iy);for(let x=0;x<N;x++){const fx=x/p,ix=Math.floor(fx),ux=ss(fx-ix),g=(a,b)=>hs((a%cells)*57.3+(b%cells)*1.37,sd);o[y*N+x]=lerp(lerp(g(iy,ix),g(iy,ix+1),ux),lerp(g(iy+1,ix),g(iy+1,ix+1),ux),uy)}}return o}
const tile=(fn)=>{const c=new OffscreenCanvas(N,N),x=c.getContext('2d'),d=x.createImageData(N,N);for(let i=0;i<N*N;i++)fn(d.data,i);x.putImageData(d,0,0);return c};
const g1=pn(256,3),g2=pn(150,5),g3=pn(40,9);
export const GR=tile((d,i)=>{const v=g1[i]*.5+g2[i]*.38+g3[i]*.12;d[i*4+3]=255*(.12+.88*ss((v-.335)/.12))});
const SL=tile((d,i)=>{const v=(g1[i]*.6+g2[i]*.4);d[i*4]=d[i*4+1]=d[i*4+2]=v>.5?255:0;d[i*4+3]=Math.abs(v-.5)*46});
// ---------- salón: pared, marco, repisa, reloj (coordenadas de mundo; el pizarrón va de x -60 a 1140 y de y 58 a 1600)
const noise=(w,h,sd,rgb,a)=>{const o=new OffscreenCanvas(w,h),x=o.getContext('2d'),d=x.createImageData(w,h);for(let i=0;i<w*h;i++){d.data[i*4]=rgb[0];d.data[i*4+1]=rgb[1];d.data[i*4+2]=rgb[2];d.data[i*4+3]=hs(i,sd)*a*255}x.putImageData(d,0,0);return o};
const wood=(c,x,y,w,h,hz,sd,base='#7A5332')=>{c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.fillStyle=base;c.fillRect(x,y,w,h);for(let i=0;i<46;i++){c.strokeStyle=hs(i,sd)<.5?`rgba(44,24,10,${.06+hs(i,sd+1)*.14})`:`rgba(190,140,88,${.05+hs(i,sd+1)*.13})`;c.lineWidth=.8+hs(i,sd+2)*2.6;c.beginPath();for(let k=0;k<=24;k++){const q=(hz?y+hs(i,sd+3)*h:x+hs(i,sd+3)*w)+(n1(k*.6+i,sd)-.5)*7;hz?c.lineTo(x+w*k/24,q):c.lineTo(q,y+h*k/24)}c.stroke()}
 const g=hz?c.createLinearGradient(0,y,0,y+h):c.createLinearGradient(x,0,x+w,0);g.addColorStop(0,'rgba(255,225,180,.25)');g.addColorStop(.5,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.34)');c.fillStyle=g;c.fillRect(x,y,w,h);c.restore()};
export const slate=(()=>{const c=new OffscreenCanvas(1200,1542),x=c.getContext('2d');x.fillStyle='#163327';x.fillRect(0,0,1200,1542);x.imageSmoothingQuality='high';x.drawImage(noise(6,8,2,[44,86,66],.5),0,0,1200,1542);x.drawImage(noise(20,26,4,[8,22,16],.34),0,0,1200,1542);x.fillStyle=x.createPattern(SL,'repeat');x.fillRect(0,0,1200,1542);return c})();
const RX=-800,RY=-900,RW=2700,RH=3500;
const room=(()=>{const c=new OffscreenCanvas(RW,RH),x=c.getContext('2d');x.translate(-RX,-RY);x.imageSmoothingQuality='high';x.fillStyle='#C9BFA6';x.fillRect(RX,RY,RW,RH);x.drawImage(noise(24,30,8,[232,222,198],.5),RX,RY,RW,RH);x.fillStyle='#4E7A68';x.fillRect(RX,1860,RW,RH);x.drawImage(noise(20,8,9,[90,130,112],.4),RX,1860,RW,760);x.fillStyle='rgba(20,34,28,.55)';x.fillRect(RX,1852,RW,10);
 x.save();x.filter='blur(34px)';x.fillStyle='rgba(30,22,12,.5)';x.fillRect(-110,30,1340,1740);x.restore();
 wood(x,-122,-4,1324,62,true,1);wood(x,-122,1600,1324,58,true,2);wood(x,-122,58,62,1542,false,3);wood(x,1140,58,62,1542,false,4);wood(x,-150,1658,1380,30,true,5,'#94683F');wood(x,-150,1688,1380,34,true,6,'#6A4628');
 [[150,C.w,96],[262,C.w,58],[640,C.y,88],[760,C.o,70]].forEach(([a,col,l],k)=>{x.save();x.translate(a,1660);x.rotate((k%2?.05:-.04));x.fillStyle='rgba(0,0,0,.3)';x.fillRect(4,8,l,10);x.fillStyle=col;x.beginPath();x.roundRect(0,-9,l,20,7);x.fill();x.fillStyle='rgba(0,0,0,.16)';x.fillRect(0,4,l,7);x.restore()});
 const cx=540,cy=-270,r=150;x.fillStyle='rgba(30,22,12,.35)';x.beginPath();x.arc(cx+14,cy+18,r+14,0,TAU);x.fill();x.fillStyle='#2A2C2A';x.beginPath();x.arc(cx,cy,r+14,0,TAU);x.fill();x.fillStyle='#F4EFDF';x.beginPath();x.arc(cx,cy,r,0,TAU);x.fill();x.strokeStyle='#2A2C2A';x.lineCap='round';
 for(let i=0;i<12;i++){const a=i/12*TAU;x.lineWidth=i%3?5:10;x.beginPath();x.moveTo(cx+sin(a)*r*.8,cy-cos(a)*r*.8);x.lineTo(cx+sin(a)*r*.91,cy-cos(a)*r*.91);x.stroke()}
 for(const[a,l,w]of[[(7+52/60)/12*TAU,.5,12],[52/60*TAU,.74,7]]){x.lineWidth=w;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+sin(a)*r*l,cy-cos(a)*r*l);x.stroke()}return c})();
export const drawRoom=x=>x.drawImage(room,RX,RY);
// ---------- trazos
let c;export const use=x=>{c=x;c.lineCap=c.lineJoin='round'};export const ctx=()=>c;
let BO=0;export const boil=t=>{BO=Math.floor(t*6)%4};
export const P=(x,y,s,r,fn,sx=1)=>{if(!s)return;c.save();c.translate(x,y);if(r)c.rotate(r);c.scale(s*sx,s);fn();c.restore()};
export const spl=(p,cl=true,n=7)=>{const o=[],m=p.length,g=i=>cl?p[(i+m)%m]:p[clamp(i,0,m-1)];for(let i=0;i<(cl?m:m-1);i++){const[a,b,d,e]=[g(i-1),g(i),g(i+1),g(i+2)];for(let k=0;k<n;k++){const t=k/n,t2=t*t,t3=t2*t;o.push([0,1].map(j=>.5*(2*b[j]+(d[j]-a[j])*t+(2*a[j]-5*b[j]+4*d[j]-e[j])*t2+(3*b[j]-a[j]-3*d[j]+e[j])*t3)))}}o.push(cl?o[0].slice():p[m-1].slice());return o};
export const ell=(x,y,a,b=a,n=26,s=0,e=TAU)=>Array.from({length:n+1},(_,i)=>{const q=lerp(s,e,i/n);return[x+cos(q)*a,y+sin(q)*b]});
export const box=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]];
const len=p=>{let L=0;for(let i=1;i<p.length;i++)L+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return L};
const path=(p,L)=>{c.beginPath();c.moveTo(p[0][0],p[0][1]);let s=0;for(let i=1;i<p.length;i++){const d=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);if(s+d>L){const u=(L-s)/d;c.lineTo(lerp(p[i-1][0],p[i][0],u),lerp(p[i-1][1],p[i][1],u));return}c.lineTo(p[i][0],p[i][1]);s+=d}};
const jit=(p,a,sd)=>a?p.map(([x,y],i)=>[x+(hs(i%(p.length-1||1),sd+BO)-.5)*a,y+(hs(i%(p.length-1||1),sd+BO+40)-.5)*a]):p;
// ch: un trazo. u = cuánto se ha escrito. j = temblor de mano (solo figuras)
export const ch=(p,w=9,col='w',{u=1,j=1.6,sd=1,a=1}={})=>{if(u<=0)return;const q=jit(p,j,sd),L=u>=1?1e9:len(q)*u;const col2=C[col]||col;c.globalAlpha=.42*a;c.strokeStyle=col2;c.lineWidth=w*1.22;path(q,L);c.stroke();c.globalAlpha=a;c.lineWidth=w*.82;c.stroke();c.globalAlpha=1};
// figura rellena: limpia lo de atrás, pone tiza de lado y contorno
export const sol=(p,col='w',fa=.4,w=9,o={})=>{const q=jit(p,o.j??1.6,o.sd||1);c.save();c.globalCompositeOperation='destination-out';path(q,1e9);c.fill();c.restore();if(fa){c.globalAlpha=fa;c.fillStyle=C[col]||col;path(q,1e9);c.fill();c.globalAlpha=1}if(w)ch(p,w,o.lc||col,{j:o.j??1.6,sd:o.sd||1})};
export const cut=(p,w)=>{c.save();c.globalCompositeOperation='destination-out';c.lineWidth=w;path(p,1e9);c.stroke();c.restore()};
// ---------- letra EMS Readability (OFL), de un solo trazo
const F={};let CAP=680;
export async function font(u){const d=new DOMParser().parseFromString(new TextDecoder().decode(await(await fetch(u)).arrayBuffer()),'text/xml'),sv=document.createElementNS('http://www.w3.org/2000/svg','path');
 d.querySelectorAll('glyph').forEach(g=>{const k=g.getAttribute('unicode');if(!k)return;const S=[];for(const q of(g.getAttribute('d')||'').split(/(?=M)/)){if(!q.trim())continue;sv.setAttribute('d',q);const L=sv.getTotalLength(),n=Math.max(1,Math.ceil(L/22));S.push(Array.from({length:n+1},(_,i)=>{const z=sv.getPointAtLength(L*i/n);return[z.x,-z.y]}))}F[k]={S,a:+(g.getAttribute('horiz-adv-x')||420)}});CAP=-Math.min(...F.H.S.flat().map(q=>q[1]))}
export const tw=(s,cap)=>[...s].reduce((a,k)=>a+(F[k]||F[' ']||{a:300}).a,0)*cap/CAP;
// tx: escribe s con la línea base en y. u = avance de la escritura (0 a 1)
export const tx=(s,x,y,cap,o={})=>{const{u=1,col='w',al='c',mw=860,r=0,k=1,er=false}=o;if(u<=0||!k)return;let w=tw(s,cap);const z=Math.min(1,mw/w);cap*=z;w*=z;const f=cap/CAP,lw=o.w||Math.max(6,cap*.155);c.save();c.translate(x,y-cap/2);c.rotate(r);c.scale(k,k);let X=al=='c'?-w/2:al=='r'?-w:0;const A=[];[...s].forEach((h,i)=>{const g=F[h];if(!g){if(h!=' ')console.error('falta letra '+h);X+=300*f;return}const ty=(hs(i,s.length)-.5)*cap*.04;for(const q of g.S)A.push(q.map(([a,b])=>[X+a*f,b*f+cap/2+ty]));X+=g.a*f});
 let T=A.reduce((a,q)=>a+len(q)+14,0)*u;for(const q of A){if(T<=0)break;const L=len(q);if(er)cut(q,lw);else ch(q.length>1&&L>1?q:[q[0],[q[0][0]+.5,q[0][1]]],lw,col,{u:L?clamp(T/L):1,j:0});T-=L+14}c.restore();return w};
// ---------- cosas
export const egg=(x,y,s,lab,o={})=>P(x,y,s*(o.k??1),o.r||0,()=>{const p=spl([[0,-60],[34,-34],[46,8],[30,46],[0,56],[-30,46],[-46,8],[-34,-34]]);sol(p,'y',o.fa??.78,8,{sd:3+(x|0)%9,j:o.j??1.2});if(lab)tx(lab,0,30,lab.length>2?36:44,{er:true,w:lab.length>2?9:11,mw:76})});
export const hen=(x,y,s,t,o={})=>P(x,y,s,o.r||0,()=>{const f=o.f||'ok',tl=o.talk&&Math.floor(t*7)%2,q=o.sq||0,wk=o.walk;
 for(const k of[0,1]){const a=wk?sin(wk+k*PI)*.5:0;P(-8+k*48,-46,1,a,()=>{ch([[0,0],[0,44]],9,'o',{sd:k});ch([[-16,48],[0,42],[24,48]],8,'o',{sd:k+4})})}
 c.save();c.scale(1+q*.1,1-q*.1);
 const cb=[[46,-296],[42,-328],[60,-318],[72,-344],[86,-316],[106,-326],[106,-292]];sol(spl(cb),'o',.8,8,{sd:7});
 sol(spl([[-118,-150],[-176,-214],[-160,-250],[-118,-232],[-60,-180],[10,-196],[40,-250],[56,-300],[98,-308],[126,-272],[122,-224],[134,-150],[104,-70],[30,-36],[-50,-42],[-104,-88]]),'w',.64,11,{sd:11});
 if(o.bow){sol(spl([[30,-206],[84,-190],[130,-212],[136,-186],[84,-164],[26,-178]]),'o',.9,7,{sd:5});sol(spl([[30,-190],[-6,-210],[-14,-176]]),'o',.9,7,{sd:6})}
 if(tl||o.open){sol([[122,-276],[170,-280],[124,-258],[122,-276]],'o',.9,7);sol([[122,-252],[158,-236],[120,-236],[122,-252]],'o',.9,7)}else sol([[122,-276],[172,-254],[122,-236],[122,-276]],'o',.9,7);
 sol(spl([[118,-230],[132,-204],[116,-190],[104,-210]]),'o',.8,6);
 cut(ell(88,-264,19),4);c.save();c.globalCompositeOperation='destination-out';
 if(f=='feliz'||f=='duerme'){c.lineWidth=9;c.beginPath();c.arc(88,f=='feliz'?-254:-270,17,f=='feliz'?PI*1.1:PI*.1,f=='feliz'?PI*1.9:PI*.9);c.stroke()}else{const R=f=='wow'?17:(t%2.7)<.12?2:12;c.beginPath();c.ellipse(90,-262,12,R,0,0,TAU);c.fill();if(f=='wow'){c.lineWidth=7;c.beginPath();c.moveTo(68,-300);c.lineTo(96,-296);c.stroke()}}c.restore();
 if(f!='feliz'&&f!='duerme')ch([[86,-266],[87,-266]],6,'w',{j:0});
 P(18,-160,1,o.wing||0,()=>{sol(spl([[10,-26],[24,20],[-20,62],[-92,58],[-122,20],[-60,-22]]),'w',.3,9,{sd:21});ch([[-86,24],[-50,30]],7);ch([[-70,42],[-34,44]],7)});
 c.restore()},o.flip?-1:1);
export const fox=(x,y,s,t,o={})=>P(x,y,s,o.r||0,()=>{const wk=o.walk;
 P(112,-120,1,sin(t*4)*.12,()=>{sol(spl([[0,20],[60,16],[120,-40],[170,-130],[130,-130],[70,-90],[6,-34]]),'o',.62,9,{sd:3});sol(spl([[134,-62],[170,-130],[120,-124],[104,-92]]),'w',.8,7,{sd:4})});
 for(const k of[0,1,2,3]){const a=wk?sin(wk+k*PI*.9)*.6:0;P(-70+[0,40,130,172][k],-64,1,a,()=>{ch([[0,0],[0,40]],17,'o',{sd:k});ch([[0,44],[-12,60],[-16,61]],17,'w',{sd:k})})}
 sol(spl([[-104,-150],[-20,-164],[90,-160],[134,-112],[118,-60],[20,-48],[-84,-56],[-120,-100]]),'o',.62,10,{sd:9});
 P(-96,-168,1,(o.tilt||0)+sin(t*3)*.03,()=>{
  sol(spl([[-118,34],[-70,-16],[-62,-44],[-60,-112],[-22,-62],[16,-62],[52,-112],[58,-34],[46,20],[-6,52],[-70,54]],true,5),'o',.72,10,{sd:13});
  sol(spl([[-118,34],[-74,14],[-20,26],[10,44],[-40,56],[-80,54]]),'w',.8,6,{sd:14});sol(ell(-116,32,13,11,12),'#15261D',1,0);
  c.save();c.globalCompositeOperation='destination-out';c.lineWidth=9;for(const e of[-52,4]){c.beginPath();if(o.sad)c.arc(e,-6,13,PI*.1,PI*.9);else{c.moveTo(e-16,-24);c.lineTo(e+14,-18)}c.stroke();if(!o.sad){c.beginPath();c.ellipse(e-2,-10,8,10,0,0,TAU);c.fill()}}c.lineWidth=7;c.beginPath();if(o.sad)c.arc(-66,58,16,PI*1.15,PI*1.85);else c.arc(-60,32,22,PI*.1,PI*.8);c.stroke();c.restore()});
 if(o.sack)P(60,-176,1,sin(t*9)*.05,()=>{sol(spl([[-20,10],[-74,-50],[-60,-130],[-14,-150],[30,-148],[78,-110],[86,-40],[40,14]]),'w',.34,9,{sd:30});ch([[-16,-150],[-34,-184]],9);ch([[-2,-150],[14,-186]],9);tx('$',6,-34,70,{col:'y'})})},o.flip?-1:1);
export const basket=(x,y,s,n,t,o={})=>P(x,y,s,0,()=>{const R=[6,5,4,3,2,1];let m=0;const A=[];R.forEach((q,r)=>{for(let i=0;i<q;i++,m++)if(m<n)A.push([(i-(q-1)/2)*74+(hs(m,2)-.5)*14,-176-r*62])});A.reverse().forEach(([a,b],i)=>egg(a,b+sin(t*6+i)*(o.mv||0),.82,o.lab&&(A.length-i)%2?'$':'',{r:(hs(A.length-i,5)-.5)*.7}));
 const b=[[-236,-166],[236,-166],[176,0],[-176,0],[-236,-166]];sol(b,'w',.14,10,{sd:8});for(const q of[-118,-62])ch([[-228-(q+166)*-.33,q],[228+(q+166)*-.33,q]],8,'w',{sd:q,a:.9});for(let i=-4;i<5;i++)ch([[i*50,-160],[i*40,-6]],7,'w',{sd:i+9,a:.75});ch([[-250,-168],[250,-168]],17,'w',{sd:2})});
export const rays=(x,y,r0,r1,n,t,a,col='y')=>{if(t<a)return;const u=eo(seg(t,a,a+.4));for(let k=0;k<n;k++){const q=k/n*TAU+.1,z=1+.12*sin(t*9+k*2);ch([[x+cos(q)*r0,y+sin(q)*r0*.8],[x+cos(q)*lerp(r0,r1*z,u),y+sin(q)*lerp(r0,r1*z,u)*.8]],11,col,{sd:k})}};
export const arrow=(p,o={})=>{const q=spl(p,false,10),u=o.u??1;ch(q,o.w||11,o.col||'w',{u,j:.8});if(u>=1){const e=q[q.length-1],b=q[q.length-5],a=Math.atan2(e[1]-b[1],e[0]-b[0]),z=o.z||44;ch([[e[0]+cos(a+2.6)*z,e[1]+sin(a+2.6)*z],e,[e[0]+cos(a-2.6)*z,e[1]+sin(a-2.6)*z]],o.w||11,o.col||'w')}};
