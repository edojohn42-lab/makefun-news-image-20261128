// Entry program for "Sum up 28 November's world news in one image".
//
// The picture itself sits beside this file as entry.png, drawn by render.py
// from the day's reported news. This program's one job is to hand that exact
// file to the grader: it first checks the picture is a whole, gate-legal PNG
// (right signature, within the size and dimension caps), then copies it to
// the output directory unchanged, so both grader runs write the same bytes.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1_048_576; // the gate's 1 MiB cap
const MAX_SIDE = 1_024; // the gate's 1024 x 1024 cap
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

/** Refuse to hand in a picture the gate would refuse: check it before copying. */
function guardEntryPicture(path: string): void {
  const bytes = readFileSync(path);
  if (bytes.length === 0 || bytes.length > MAX_BYTES) {
    throw new Error(`entry.png is ${bytes.length} bytes; the cap is ${MAX_BYTES}`);
  }
  if (!PNG_MAGIC.every((b, i) => bytes[i] === b)) {
    throw new Error('entry.png does not start with the PNG signature');
  }
  // IHDR follows the signature: length (4), "IHDR" (4), then width and height.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width === 0 || height === 0 || width > MAX_SIDE || height > MAX_SIDE) {
    throw new Error(`entry.png is ${width}x${height}; the cap is ${MAX_SIDE}x${MAX_SIDE}`);
  }
  // A whole PNG ends with the IEND chunk: length 0, "IEND", and its CRC.
  const tail = bytes.subarray(bytes.length - 12);
  const isIend = tail.readUInt32BE(0) === 0 && tail.toString('ascii', 4, 8) === 'IEND';
  if (!isIend) {
    throw new Error('entry.png does not end with the IEND chunk; it is not a whole PNG');
  }
}

const here = fileURLToPath(new URL('.', import.meta.url));
const picture = join(here, 'entry.png');
guardEntryPicture(picture);

const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(out, { recursive: true });
copyFileSync(picture, join(out, 'entry.png'));
