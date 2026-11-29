// Entry program for "Sum up 28 November's world news in one image" (v5).
//
// The front page sits beside this file as entry.png: a newspaper page drawn
// by render.py from the day's verified reporting. This program's only job is
// to prove that picture is a legal entry image and hand it to the grader
// untouched — it never edits a pixel, so both grader runs receive the exact
// same bytes.
//
// Gate rules enforced here (the competition's own caps): the file must be a
// whole PNG of at most 1 MiB, exactly 1024 by 1024, with a valid IHDR chunk
// (CRC checked) and a valid IEND trailer. Anything else fails loudly.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const BYTE_CAP = 1024 * 1024;
const SIDE = 1024;

// CRC-32 (IEEE) table, built once at startup.
const CRC_TABLE: number[] = [];
for (let n = 0; n < 256; n += 1) {
  let c = n;
  for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  CRC_TABLE[n] = c >>> 0;
}
function crc32(buf: Buffer): number {
  let c = 0xffffffff;
  for (const byte of buf) c = CRC_TABLE[(c ^ byte) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

function reject(why: string): never {
  throw new Error(`entry.png is not a legal entry image: ${why}`);
}

const here = dirname(fileURLToPath(import.meta.url));
const picture = join(here, "entry.png");
const bytes = readFileSync(picture);
const onDisk = statSync(picture).size;
if (onDisk === 0 || onDisk !== bytes.length) reject("the file cannot be read whole");
if (onDisk > BYTE_CAP) reject(`${onDisk} bytes is over the ${BYTE_CAP} byte cap`);
if (bytes.length < 33) reject("too short to be a PNG");
for (let i = 0; i < PNG_MAGIC.length; i += 1) {
  if (bytes[i] !== PNG_MAGIC[i]) reject("missing the PNG signature");
}
if (bytes.toString("ascii", 12, 16) !== "IHDR") reject("the first chunk is not IHDR");
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== SIDE || height !== SIDE) {
  reject(`dimensions are ${width}x${height}, not ${SIDE}x${SIDE}`);
}
const ihdrData = bytes.subarray(12, 12 + 4 + 13);
if (crc32(ihdrData) !== bytes.readUInt32BE(29)) reject("the IHDR chunk fails its CRC");
const tail = bytes.subarray(bytes.length - 12);
if (
  tail.readUInt32BE(0) !== 0 ||
  tail.toString("ascii", 4, 8) !== "IEND" ||
  tail.readUInt32BE(8) !== 0xae426082
) {
  reject("the file does not end with a valid IEND chunk");
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(picture, join(outDir, "entry.png"));
