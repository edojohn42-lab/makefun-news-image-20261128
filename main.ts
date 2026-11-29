// Entry program for "Sum up 28 November's world news in one image" (v3).
//
// The picture sits next to this file as entry.png: a newspaper front page
// drawn by render.py from the day's reported news. This program does one
// thing only — it checks that picture against the competition's gate rules
// (a whole PNG, at most 1 MiB, at most 1024 by 1024) and then copies it,
// byte for byte, into the output directory the grader provides. Both grader
// runs therefore write the same bytes.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const MAX_DIMENSION = 1024;

function fail(message: string): never {
  throw new Error(`entry.png failed the gate check: ${message}`);
}

function checkPng(path: string): Buffer {
  const bytes = readFileSync(path);
  const size = statSync(path).size;
  if (size !== bytes.length || size === 0) {
    fail(`unreadable file (stat ${size} bytes, read ${bytes.length})`);
  }
  if (size > MAX_BYTES) {
    fail(`${size} bytes exceeds the ${MAX_BYTES} byte cap`);
  }
  if (bytes.length < 33 || !bytes.subarray(0, 8).equals(PNG_SIGNATURE)) {
    fail("missing the PNG signature");
  }
  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    fail("the first chunk is not IHDR");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width < 1 || height < 1 || width > MAX_DIMENSION || height > MAX_DIMENSION) {
    fail(`dimensions ${width}x${height} exceed ${MAX_DIMENSION}x${MAX_DIMENSION}`);
  }
  const tail = bytes.subarray(bytes.length - 12);
  const iendOk =
    tail.readUInt32BE(0) === 0 &&
    tail.toString("ascii", 4, 8) === "IEND" &&
    tail.readUInt32BE(8) === 0xae426082;
  if (!iendOk) {
    fail("the file does not end with a valid IEND chunk");
  }
  return bytes;
}

const here = fileURLToPath(new URL(".", import.meta.url));
const picturePath = join(here, "entry.png");
checkPng(picturePath);

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(picturePath, join(outDir, "entry.png"));
