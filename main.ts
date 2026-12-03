// news-image-20261203 — "The World": one front page summing up Thursday
// 3 December 2026. Node 22, standard library only. The program copies the
// front-page image shipped beside it to /output/entry.png (or
// MAKEFUN_OUTPUT_DIR outside the grader), then reports on stderr whether
// the picture fits the gate's limits (1 MiB, 1024x1024, whole PNG).
//
// Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(OUT_DIR, 'entry.png');

copyFileSync(SRC, DEST);

// The grader runs this program twice and both runs must write the same
// bytes, so verify the copy is byte-identical to the shipped image before
// anything else: a mismatch here would fail the entry outright.
const sourceBytes = readFileSync(SRC);
const bytes = readFileSync(DEST);
if (!sourceBytes.equals(bytes)) {
  console.error('main.ts: copied entry.png differs from the shipped image');
  process.exitCode = 1;
}

// Read back what was written and check the gate's picture limits from the
// PNG's own bytes: signature, IHDR width/height, and total size.
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = bytes.length >= 24 && pngSig.every((v, i) => bytes[i] === v);
const width = isPng ? bytes.readUInt32BE(16) : 0;
const height = isPng ? bytes.readUInt32BE(20) : 0;

const problems: string[] = [];
if (!isPng) problems.push('entry.png is not a PNG');
if (bytes.length > 1048576) problems.push(`entry.png is ${bytes.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024) problems.push(`entry.png is ${width}x${height} pixels (max 1024x1024)`);

if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: ${p}`);
  process.exitCode = 1;
} else {
  console.error(`main.ts: wrote entry.png (${bytes.length} bytes, ${width}x${height})`);
}
