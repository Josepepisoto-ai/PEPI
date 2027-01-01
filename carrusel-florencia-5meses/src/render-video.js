// Placa 4: renderiza el overlay transparente y lo compone sobre el video con ffmpeg.
// Uso: node carrusel-florencia-5meses/src/render-video.js
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await page.goto('file://' + path.join(__dirname, 'overlay.html'));
  await page.evaluate(() => document.fonts.ready);
  const ovl = path.join(__dirname, 'overlay.png');
  await (await page.$('#video')).screenshot({ path: ovl, omitBackground: true });
  await browser.close();
  const out = path.join(__dirname, '..', 'slide-04.mp4');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-stream_loop', '1', '-i', path.join(__dirname, 'fotos', 'video.mov'), '-i', ovl,
    '-filter_complex', '[0:v]fps=30,scale=1080:1920,crop=1080:1350:0:140,setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p',
    '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-movflags', '+faststart', out]);
  console.log(out);
})();
