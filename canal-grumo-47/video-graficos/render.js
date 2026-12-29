// node render.js parte desde hasta salida.mp4   |   node render.js fotos carpeta
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const a=process.argv.slice(2),b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>{console.error('ERROR',e.message);process.exitCode=1});await p.goto('file://'+path.join(__dirname,'escenas.html'));await p.waitForFunction('window.listo===1');
const f=(t,q=.92)=>p.evaluate(([t,q])=>{renderAt(t);return document.getElementById('c').toDataURL('image/jpeg',q).slice(23)},[t,q]);
if(a[0]=='fotos'){const I=await p.evaluate('INICIOS');for(let i=0;i<I.length;i++){const d=(I[i+1]||185)-I[i];for(const[k,q]of[['a',.35],['b',.88]])fs.writeFileSync(`${a[1]}/${String(i).padStart(2,'0')}${k}.jpg`,Buffer.from(await f(I[i]+d*q,.8),'base64'))}}
else{const F=30,n0=Math.round(a[1]*F),n1=Math.round(a[2]*F),ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-pix_fmt','yuv420p',a[3]],{stdio:['pipe','inherit','inherit']});
for(let i=n0;i<n1;i++)if(!ff.stdin.write(Buffer.from(await f(i/F),'base64')))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close()})()
