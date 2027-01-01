#!/usr/bin/env node
// Records a short clip of a live website with Playwright and converts it to a
// looping GIF with ffmpeg. The GIF is kept under a byte limit by stepping down
// width, frame rate and color count until it fits.
//
// With --background the page capture is placed on a photo frame. The frame
// layout lives in preview-frame/config.json (shared with make_preview_frame.py)
// and the ffmpeg composite lives only here. --composite-only skips recording
// and frames an existing page-capture GIF (--capture) instead.
import { execFileSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i += 1) {
    const key = argv[i];
    if (!key.startsWith('--')) continue;
    const value = argv[i + 1];
    if (value === undefined || value.startsWith('--')) {
      args[key.slice(2)] = 'true';
    } else {
      args[key.slice(2)] = value;
      i += 1;
    }
  }
  return args;
}

function fail(message) {
  console.error(`capture_preview: ${message}`);
  process.exit(1);
}

const args = parseArgs(process.argv);
const url = args.url;
const outFile = path.resolve(args.out || 'dist/previews/preview.gif');
const maxBytes = Number(args['max-bytes'] || 4 * 1024 * 1024);
const targetDuration = Number(args.seconds || 12);
const background = args.background ? path.resolve(args.background) : null;
const compositeOnly = args['composite-only'] === 'true';
const captureFile = args.capture ? path.resolve(args.capture) : null;
const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const frameDir = args['frame-dir'] ? path.resolve(args['frame-dir']) : path.join(scriptDir, 'preview-frame');

// Shared frame layout: photo 1024x576, overlay 848x477 at (88, 49), ratio 1.21:1.
const configFile = fs.existsSync(path.join(frameDir, 'config.json'))
  ? path.join(frameDir, 'config.json')
  : path.join(scriptDir, 'preview-frame', 'config.json');
const frameConfig = JSON.parse(fs.readFileSync(configFile, 'utf8'));
const CANVAS = frameConfig.canvas;
const OVERLAY = frameConfig.overlay;

if (!Number.isFinite(maxBytes) || maxBytes <= 0) fail('bad --max-bytes');
if (compositeOnly && !captureFile) fail('missing --capture');
if (compositeOnly && !background) fail('missing --background');
if (compositeOnly && !fs.existsSync(captureFile)) fail(`capture GIF not found: ${captureFile}`);
if (!compositeOnly && !url) fail('missing --url');
if (background && !fs.existsSync(background)) fail(`background photo not found: ${background}`);
function layoutHash(file) {
  const text = fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
  return crypto.createHash('sha256').update(text, 'utf8').digest('hex');
}

if (background) {
  for (const f of ['mask.png', 'border.png', 'shadow.png']) {
    if (!fs.existsSync(path.join(frameDir, f))) fail(`frame asset not found: ${path.join(frameDir, f)}`);
  }
  // The frame images are tracked in git. Refuse to composite when they were
  // made from an older layout, so a config.json change cannot leave them stale.
  const hashFile = path.join(frameDir, 'layout.sha256');
  const want = layoutHash(configFile);
  const have = fs.existsSync(hashFile) ? fs.readFileSync(hashFile, 'utf8').trim() : '';
  if (have !== want) {
    fail(
      `frame images in ${frameDir} do not match ${path.basename(configFile)}. ` +
        'Rebuild them with: python3 .github/scripts/make_preview_frame.py --frames-only',
    );
  }
}

function stripOld() {
  if (fs.existsSync(outFile)) fs.rmSync(outFile, { force: true });
}

function probeDuration(gifPath, fallback) {
  try {
    const probed = execFileSync(
      'ffprobe',
      ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', gifPath],
      { encoding: 'utf8' },
    ).trim();
    const value = Number(probed);
    if (Number.isFinite(value) && value > 0) return value;
  } catch {
    // Use the fallback if ffprobe is not available.
  }
  return fallback;
}

// Composite a page-capture GIF onto the background photo with a rounded frame
// and shadow. Original photo colours: no blur, no darkening, dither off.
function compositeOnPhoto({ photo, capture, fallbackDuration }) {
  const duration = probeDuration(capture, fallbackDuration);
  const ladder = [
    { fps: 5, colors: 128 },
    { fps: 5, colors: 112 },
    { fps: 5, colors: 96 },
    { fps: 4, colors: 128 },
    { fps: 4, colors: 96 },
    { fps: 4, colors: 80 },
  ];
  for (const option of ladder) {
    const filter = [
      `[0:v]fps=${option.fps},scale=${CANVAS.w}:${CANVAS.h}:flags=lanczos,format=rgba[bg]`,
      '[2:v]format=rgba[sh]',
      '[bg][sh]overlay=0:0:format=auto[b1]',
      `[1:v]fps=${option.fps},scale=${OVERLAY.w}:${OVERLAY.h}:flags=lanczos,format=rgba[ov]`,
      '[4:v]format=gray[mk]',
      '[ov][mk]alphamerge[ovr]',
      `[b1][ovr]overlay=${OVERLAY.x}:${OVERLAY.y}:format=auto[b2]`,
      '[3:v]format=rgba[fr]',
      `[b2][fr]overlay=${OVERLAY.x}:${OVERLAY.y}:format=auto,split[a][b]`,
      `[a]palettegen=max_colors=${option.colors}:stats_mode=diff[p]`,
      '[b][p]paletteuse=dither=none',
    ].join(';');
    const still = ['-loop', '1', '-framerate', String(option.fps), '-t', duration.toFixed(3)];
    execFileSync(
      'ffmpeg',
      [
        '-y', '-loglevel', 'error',
        ...still, '-i', photo,
        '-i', capture,
        ...still, '-i', path.join(frameDir, 'shadow.png'),
        ...still, '-i', path.join(frameDir, 'border.png'),
        ...still, '-i', path.join(frameDir, 'mask.png'),
        '-filter_complex', filter,
        '-loop', '0', '-t', duration.toFixed(3),
        outFile,
      ],
      { stdio: 'inherit' },
    );
    const size = fs.statSync(outFile).size;
    if (size > 0 && size <= maxBytes) {
      console.log(
        `saved ${outFile} (${size} bytes, ${(size / 1024 / 1024).toFixed(2)} MB, ` +
          `${option.fps} fps, ${option.colors} colors, photo background ${path.basename(photo)})`,
      );
      return;
    }
    console.log(
      `too large at ${option.fps}fps/${option.colors} colors: ${size} bytes; trying a smaller setting`,
    );
  }
  stripOld();
  fail(`could not make a GIF under ${maxBytes} bytes`);
}

fs.mkdirSync(path.dirname(outFile), { recursive: true });

if (compositeOnly) {
  compositeOnPhoto({ photo: background, capture: captureFile, fallbackDuration: targetDuration });
  process.exit(0);
}

let chromium;
try {
  ({ chromium } = await import('playwright'));
} catch (error) {
  fail(`playwright is not installed. Run: npm install --no-save playwright (${error.message})`);
}

const videoDir = fs.mkdtempSync(path.join(os.tmpdir(), 'preview-video-'));

const CURSOR_SCRIPT = `
(() => {
  const move = (event) => {
    let dot = document.getElementById('__preview_cursor');
    if (!dot) {
      dot = document.createElement('div');
      dot.id = '__preview_cursor';
      dot.style.cssText = [
        'position:fixed', 'left:0', 'top:0', 'width:16px', 'height:16px',
        'margin:-8px 0 0 -8px', 'border-radius:50%',
        'background:rgba(255,255,255,0.9)',
        'box-shadow:0 0 0 1px rgba(0,0,0,0.55), 0 2px 6px rgba(0,0,0,0.45)',
        'pointer-events:none', 'z-index:2147483647',
        'transition:left 40ms linear, top 40ms linear'
      ].join(';');
      document.documentElement.appendChild(dot);
    }
    dot.style.left = event.clientX + 'px';
    dot.style.top = event.clientY + 'px';
  };
  window.addEventListener('mousemove', move, true);
})();
`;

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function moveMouse(page, x, y, steps = 24) {
  await page.mouse.move(x, y, { steps });
}

const browser = await chromium.launch({
  headless: true,
  args: ['--disable-dev-shm-usage', '--hide-scrollbars'],
});

let videoPath;
let trimStart = 0;

try {
  const context = await browser.newContext({
    viewport: { width: 1280, height: 720 },
    deviceScaleFactor: 1,
    reducedMotion: 'no-preference',
    recordVideo: { dir: videoDir, size: { width: 1280, height: 720 } },
  });
  await context.addInitScript(CURSOR_SCRIPT);
  const page = await context.newPage();
  const created = Date.now();

  const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  if (response && response.status() >= 400) {
    throw new Error(`site returned HTTP ${response.status()}`);
  }
  try {
    await page.waitForLoadState('networkidle', { timeout: 15000 });
  } catch {
    // Some sites keep connections open. Continue after the timeout.
  }
  await sleep(1200);
  const started = Date.now();
  trimStart = Math.max(0, (started - created) / 1000 - 0.2);

  // Generic tour: hover the header, scroll to the bottom of the page (up to
  // 8 screens), then scroll back to the top so the loop starts cleanly.
  await moveMouse(page, 420, 220);
  await sleep(450);
  const maxScroll = await page.evaluate(() =>
    Math.max(document.documentElement.scrollHeight, document.body.scrollHeight) - window.innerHeight,
  );
  const targetScroll = Math.max(0, Math.min(maxScroll, Math.round(720 * 8)));
  let scrolled = 0;
  let downSteps = 0;
  while (scrolled < targetScroll) {
    const step = Math.min(160, targetScroll - scrolled);
    await page.mouse.wheel(0, step);
    scrolled += step;
    downSteps += 1;
    await sleep(105);
    if (downSteps % 8 === 0) await sleep(450);
  }
  await sleep(750);
  await moveMouse(page, 820, 420);
  await sleep(350);
  let up = 0;
  while (up < targetScroll) {
    const step = Math.min(280, targetScroll - up);
    await page.mouse.wheel(0, -step);
    up += step;
    await sleep(55);
  }
  await sleep(500);
  await moveMouse(page, 960, 260);
  await sleep(300);

  const video = page.video();
  await page.close();
  videoPath = await video.path();
} finally {
  await browser.close();
}

if (!videoPath || !fs.existsSync(videoPath)) fail('no video was recorded');
console.log(`recorded video: ${videoPath} (trim start ${trimStart.toFixed(2)}s)`);

const duration = targetDuration;
let ladder = [
  { width: 720, fps: 12, colors: 128 },
  { width: 720, fps: 10, colors: 96 },
  { width: 640, fps: 10, colors: 96 },
  { width: 640, fps: 8, colors: 64 },
  { width: 560, fps: 8, colors: 64 },
  { width: 480, fps: 6, colors: 48 },
  { width: 420, fps: 6, colors: 32 },
];

if (background) {
  // Step 1: clean capture of the page, kept at good quality.
  // Step 2: place it on the original photo with a rounded frame and shadow.
  const plainFile = path.join(videoDir, 'overlay.gif');
  const plainFilter = [
    `fps=${frameConfig.plainCapture.fps}`,
    `scale=${OVERLAY.w}:${OVERLAY.h}:flags=lanczos`,
    'split[s0][s1]',
    `[s0]palettegen=max_colors=${frameConfig.plainCapture.colors}:stats_mode=diff[p]`,
    '[s1][p]paletteuse=dither=bayer:bayer_scale=3',
  ].join(',');
  execFileSync(
    'ffmpeg',
    ['-y', '-loglevel', 'error', '-ss', trimStart.toFixed(2), '-i', videoPath, '-t', String(duration), '-vf', plainFilter, '-loop', '0', plainFile],
    { stdio: 'inherit' },
  );

  try {
    compositeOnPhoto({ photo: background, capture: plainFile, fallbackDuration: duration });
  } finally {
    fs.rmSync(videoDir, { recursive: true, force: true });
  }
  process.exit(0);
}

let saved = false;
for (const option of ladder) {
  const filter = [
    `fps=${option.fps}`,
    `scale=${option.width}:-1:flags=lanczos`,
    'split[s0][s1]',
    `[s0]palettegen=max_colors=${option.colors}:stats_mode=diff[p]`,
    '[s1][p]paletteuse=dither=bayer:bayer_scale=3',
  ].join(',');

  execFileSync(
    'ffmpeg',
    [
      '-y',
      '-loglevel', 'error',
      '-ss', trimStart.toFixed(2),
      '-i', videoPath,
      '-t', String(duration),
      '-vf', filter,
      '-loop', '0',
      outFile,
    ],
    { stdio: 'inherit' },
  );

  const size = fs.statSync(outFile).size;
  if (size > 0 && size <= maxBytes) {
    console.log(
      `saved ${outFile} (${size} bytes, ${(size / 1024 / 1024).toFixed(2)} MB, ` +
        `${option.width}px, ${option.fps} fps, ${option.colors} colors)`,
    );
    saved = true;
    break;
  }
  console.log(
    `too large at ${option.width}px/${option.fps}fps/${option.colors} colors: ` +
      `${size} bytes; trying a smaller setting`,
  );
}

fs.rmSync(videoDir, { recursive: true, force: true });

if (!saved) {
  if (fs.existsSync(outFile)) fs.rmSync(outFile, { force: true });
  fail(`could not make a GIF under ${maxBytes} bytes`);
}
