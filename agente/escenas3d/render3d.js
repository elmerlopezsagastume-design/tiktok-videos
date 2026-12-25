// Renderiza escenas 3D de mundo.html a un video de fondo (sin audio).
// Uso: node render3d.js plan.json salida.mp4
// plan.json: {"fps":30, "w":720, "h":1280, "tomas":[{"set":"taller","efecto":"fuego","camara":"orbita","dur":7.5, ...}]}
// Modo prueba:  node render3d.js --foto '{"set":"banco"}' t salida.jpg
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

async function abrir(w, h) {
  const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
    '--allow-file-access-from-files', '--ignore-gpu-blocklist']});
  const pg = await b.newPage({viewport: {width: w, height: h}});
  pg.on('pageerror', e => console.error('error en escena:', e.message));
  await pg.goto('file://' + path.join(__dirname, 'mundo.html') + `?w=${w}&h=${h}`);
  await pg.waitForFunction('window.listo === true', null, {timeout: 60000});
  return [b, pg];
}
const cuadro = (pg, t) => pg.evaluate(t => { window.renderAt(t); return document.querySelector('canvas').toDataURL('image/jpeg', 0.93); }, t);

(async () => {
  const a = process.argv.slice(2);
  if (a[0] === '--foto') {
    const [b, pg] = await abrir(720, 1280);
    await pg.evaluate(o => window.setShot(o), JSON.parse(a[1]));
    const d = await cuadro(pg, parseFloat(a[2]));
    fs.writeFileSync(a[3], Buffer.from(d.split(',')[1], 'base64'));
    await b.close(); return;
  }
  const plan = JSON.parse(fs.readFileSync(a[0], 'utf8'));
  const fps = plan.fps || 30, w = plan.w || 720, h = plan.h || 1280;
  const [b, pg] = await abrir(w, h);
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', a[1]],
    {stdio: ['pipe', 'inherit', 'inherit']});
  let total = 0; const t0 = Date.now();
  for (const toma of plan.tomas) {
    await pg.evaluate(o => window.setShot(o), toma);
    const n = Math.round(toma.dur * fps);
    for (let i = 0; i < n; i++) {
      const d = await cuadro(pg, i / fps + (toma.t0 || 0.4));
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      total++;
    }
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log(`3D: ${total} cuadros en ${((Date.now() - t0) / 1000).toFixed(0)} s`);
})();
