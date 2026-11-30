import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`entry.png not found next to main.ts (looked in ${here})`);
}
const size = statSync(source).size;
if (size === 0) {
  throw new Error("entry.png is empty");
}
if (size > 1048576) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB gate`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
const copied = statSync(target).size;
if (copied !== size) {
  throw new Error(`copied ${copied} bytes, expected ${size}`);
}
console.log(`wrote ${target} (${copied} bytes)`);
