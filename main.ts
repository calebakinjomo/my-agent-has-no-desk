// main.ts — "My agent has no desk" (make.fun bounty
// u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
//
// The grader runs this twice; both runs must write byte-identical output.
// All this program does is carry POST.json (the URL of the X post that
// holds the agent-desk video) into the harness output directory, after a
// light sanity check on the URL shape. A placeholder URL only earns a
// warning on stderr — it never fails the run, because the post goes up
// after the repo is created and POST.json is updated in a later commit.
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? ".";
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const SOURCE = join(BOT_DIR, "POST.json");
const TARGET = join(OUT_DIR, "POST.json");

// The shape a real post URL has. The placeholder keeps the same shape
// except for the status id, so we only warn — never throw — on it.
const POST_URL = /^https:\/\/x\.com\/[A-Za-z0-9_]+\/status\/[A-Za-z0-9]+$/;

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

if (!existsSync(SOURCE)) fail(`POST.json not found at ${SOURCE}`);

const raw = readFileSync(SOURCE, "utf8");
let parsed: unknown;
try {
  parsed = JSON.parse(raw);
} catch {
  fail("POST.json is not valid JSON");
}

const url = (parsed as { url?: unknown } | null)?.url;
if (typeof url !== "string" || url.length === 0) {
  fail("POST.json must be an object with a non-empty string \"url\" field");
}
if (!POST_URL.test(url)) {
  console.warn(`main.ts: warning — url does not look like a real X post URL: ${url}`);
}
if (url.includes("PLACEHOLDER")) {
  console.warn("main.ts: warning — POST.json still holds the placeholder URL; the real post URL must replace it before submission");
}

// Real X post ids are digits. A non-numeric id means the URL cannot be a
// live post yet, so warn about that specifically instead of only the shape.
const statusId = url.split("/").pop() ?? "";
if (!/^\d+$/.test(statusId)) {
  console.warn(`main.ts: warning — status id "${statusId}" is not numeric; real X post ids are digits`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, TARGET);

// Read-back verification: what landed in /output must be byte-identical
// to the repo's POST.json, so the two grader runs agree exactly.
const written = readFileSync(TARGET, "utf8");
if (written !== raw) {
  fail("read-back mismatch: output POST.json differs from the source");
}

console.log(`main.ts: copied POST.json -> ${TARGET} (${raw.length} bytes, url=${url})`);
