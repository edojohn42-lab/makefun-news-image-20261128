// Entry program for "Sum up 28 November's world news in one image" (v7).
//
// entry.png beside this file is the whole entry: a newspaper front page
// drawn by render.py from the day's verified reporting. This program never
// touches a pixel. Its single job is to prove the picture is a sound entry
// image and pass it to the grader byte-for-byte, so both grader runs see
// exactly the same file.
//
// The guard is deliberately stricter than the competition's caps. It walks
// the PNG chunk by chunk and refuses the file unless ALL of these hold:
//   - the 8-byte PNG signature is present;
//   - the file is at most 1 MiB and readable in full;
//   - the first chunk is IHDR, its CRC-32 checks out, and it declares
//     exactly 1024 x 1024;
//   - every later chunk's stored CRC-32 matches its bytes (no silent
//     corruption anywhere in the file, not just in the header);
//   - an IEND chunk appears, and the file ends exactly at IEND — no
//     trailing bytes, no appended payloads.
// Any failure throws, so a bad image can never reach the grader quietly.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const MAX_BYTES = 1024 * 1024;
const EXPECTED_SIDE = 1024;

// CRC-32 (IEEE 802.3 polynomial), table-driven.
const CRC_TABLE = (() => {
  const table: number[] = [];
  for (let n = 0; n < 256; n += 1) {
    let c = n;
    for (let k = 0; k < 8; k += 1) {
      c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    }
    table.push(c >>> 0);
  }
  return table;
})();

function crc32(bytes: Buffer, from: number, to: number): number {
  let c = 0xffffffff;
  for (let i = from; i < to; i += 1) {
    c = CRC_TABLE[(c ^ bytes[i]) & 0xff] ^ (c >>> 8);
  }
  return (c ^ 0xffffffff) >>> 0;
}

function fail(reason: string): never {
  throw new Error(`entry.png rejected: ${reason}`);
}

const here = dirname(fileURLToPath(import.meta.url));
const picturePath = join(here, "entry.png");

const sizeOnDisk = statSync(picturePath).size;
if (sizeOnDisk === 0) fail("file is empty");
if (sizeOnDisk > MAX_BYTES) {
  fail(`${sizeOnDisk} bytes exceeds the ${MAX_BYTES}-byte cap`);
}
const png = readFileSync(picturePath);
if (png.length !== sizeOnDisk) fail("file could not be read in full");
if (png.length < SIGNATURE.length + 8) fail("file is too short to be a PNG");
for (let i = 0; i < SIGNATURE.length; i += 1) {
  if (png[i] !== SIGNATURE[i]) fail("missing the PNG signature");
}

// Walk the chunk stream: [length:4][type:4][data:length][crc:4] repeated.
let offset = SIGNATURE.length;
let chunkIndex = 0;
let sawIend = false;
while (offset < png.length) {
  if (offset + 8 > png.length) fail(`chunk ${chunkIndex} has a truncated header`);
  const length = png.readUInt32BE(offset);
  const type = png.toString("ascii", offset + 4, offset + 8);
  const dataStart = offset + 8;
  const dataEnd = dataStart + length;
  const crcEnd = dataEnd + 4;
  if (crcEnd > png.length) fail(`chunk ${type} overruns the end of the file`);
  const storedCrc = png.readUInt32BE(dataEnd);
  if (crc32(png, offset + 4, dataEnd) !== storedCrc) {
    fail(`chunk ${type} fails its CRC-32`);
  }
  if (chunkIndex === 0) {
    if (type !== "IHDR") fail(`first chunk is ${type}, not IHDR`);
    if (length !== 13) fail(`IHDR is ${length} bytes, not 13`);
    const width = png.readUInt32BE(dataStart);
    const height = png.readUInt32BE(dataStart + 4);
    if (width !== EXPECTED_SIDE || height !== EXPECTED_SIDE) {
      fail(`IHDR declares ${width}x${height}, not ${EXPECTED_SIDE}x${EXPECTED_SIDE}`);
    }
  }
  if (type === "IEND") {
    if (length !== 0) fail("IEND carries data");
    if (crcEnd !== png.length) fail("bytes trail after IEND");
    sawIend = true;
  }
  offset = crcEnd;
  chunkIndex += 1;
}
if (!sawIend) fail("no IEND chunk found");

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(picturePath, join(outDir, "entry.png"));
