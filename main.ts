// news-image-20261205 entrypoint (Node 22, standard library only).
//
// The entry is the picture this repository ships: entry.png, a one-page
// newspaper front page summing up Saturday 5 December 2026's world news,
// drawn by generate.py from headlines verified against live news sources
// (see SOURCES.md). This program copies it to the grader's output
// directory, then checks the gate's limits on it and reports any breach on
// stderr, so a local run shows the problem before submission.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
const MAX_BYTES = 1_048_576;
const MAX_WIDTH = 1024;
const MAX_HEIGHT = 1024;

const here = new URL('.', import.meta.url);
const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

if (!existsSync(source)) {
  console.error(`main.ts: entry.png is missing from ${here.pathname}`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// The judge sees exactly the copied bytes, so confirm the copy is whole
// before checking its limits.
const original = readFileSync(source);
const copied = readFileSync(target);
if (!original.equals(copied)) {
  console.error('main.ts: the copied entry.png differs from the shipped one');
  process.exit(1);
}

// ---- Gate limits, checked on the copied file ---------------------------
// PNG: signature + IHDR gives width/height. JPEG: walk segments to the
// first frame header. Anything else is not a picture the gate takes.
function pictureSize(buf: Buffer): { width: number; height: number } | null {
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length >= 24 && pngSig.every((v, i) => buf[i] === v)
      && buf.subarray(12, 16).toString('latin1') === 'IHDR') {
    return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
  }
  if (buf.length < 3 || buf[0] !== 0xff || buf[1] !== 0xd8 || buf[2] !== 0xff) {
    return null;
  }
  let at = 2;
  while (at + 9 <= buf.length && buf[at] === 0xff) {
    const marker = buf[at + 1]!;
    if (marker === 0xff) { at += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) { at += 2; continue; }
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4
        && marker !== 0xc8 && marker !== 0xcc) {
      return { width: buf.readUInt16BE(at + 7), height: buf.readUInt16BE(at + 5) };
    }
    if (marker === 0xd9 || marker === 0xda) return null;
    at += 2 + buf.readUInt16BE(at + 2);
  }
  return null;
}

const bytes = readFileSync(target);
const size = pictureSize(bytes);
const problems: string[] = [];
if (bytes.length > MAX_BYTES) {
  problems.push(`entry.png is ${bytes.length.toLocaleString('en-US')} bytes (max ${MAX_BYTES.toLocaleString('en-US')})`);
}
if (size === null) {
  problems.push('entry.png is neither a PNG nor a JPEG whose size can be read');
} else if (size.width > MAX_WIDTH || size.height > MAX_HEIGHT) {
  problems.push(`entry.png is ${size.width}x${size.height} pixels (max ${MAX_WIDTH}x${MAX_HEIGHT})`);
}
if (problems.length > 0) {
  for (const problem of problems) console.error(`main.ts: ${problem}`);
  process.exit(1);
}
console.log(`main.ts: copied entry.png (${bytes.length} bytes, ${size!.width}x${size!.height}) to ${target}`);
