import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

export const SHARED_ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
export const SFX_ROOT = join(SHARED_ROOT, "assets", "sfx");
export const CATALOG_PATH = join(SFX_ROOT, "catalog.json");
export const AUDIO_EXT = /\.(wav|mp3|ogg|oga|ogx|flac|m4a|aif|aiff)$/i;

const RATE = 16000;
const WIN = 160;

export function analyzeAudio(file) {
  return new Promise((ok, fail) => {
    const ff = spawn("ffmpeg", ["-v", "error", "-i", file, "-ac", "1", "-ar", String(RATE), "-f", "f32le", "-"]);
    const chunks = [];
    let err = "";
    ff.stdout.on("data", (c) => chunks.push(c));
    ff.stderr.on("data", (c) => (err += c));
    ff.on("error", fail);
    ff.on("close", (code) => {
      if (code !== 0) return fail(new Error(`ffmpeg ${code}: ${err.trim().slice(0, 200)}`));
      const buf = Buffer.concat(chunks);
      const n = Math.floor(buf.length / 4);
      const env = [];
      let peakAbs = 0;
      for (let i = 0; i < n; i += WIN) {
        let sum = 0;
        const end = Math.min(n, i + WIN);
        for (let j = i; j < end; j++) {
          const v = buf.readFloatLE(j * 4);
          sum += v * v;
          const a = Math.abs(v);
          if (a > peakAbs) peakAbs = a;
        }
        env.push(Math.sqrt(sum / Math.max(1, end - i)));
      }
      const duration = n / RATE;
      if (!env.length || peakAbs === 0) {
        return ok({ duration: +duration.toFixed(3), onset: 0, peak: 0, tailEnd: 0, peakDb: -99, silent: true });
      }
      let pk = 0;
      for (let i = 1; i < env.length; i++) if (env[i] > env[pk]) pk = i;
      const top = env[pk];
      let onset = 0;
      while (onset < pk && env[onset] < top * 0.1) onset++;
      let tail = env.length - 1;
      while (tail > pk && env[tail] < top * 0.01) tail--;
      const t = (i) => +((i * WIN) / RATE).toFixed(3);
      ok({
        duration: +duration.toFixed(3),
        onset: t(onset),
        peak: t(pk),
        tailEnd: +Math.min(duration, t(tail + 1)).toFixed(3),
        peakDb: +(20 * Math.log10(peakAbs)).toFixed(1),
        silent: false,
      });
    });
  });
}

export function sha1(file) {
  return createHash("sha1").update(readFileSync(file)).digest("hex");
}

export function parseCsv(text) {
  const rows = [];
  let row = [];
  let cell = "";
  let q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') {
        cell += '"';
        i++;
      } else if (c === '"') q = false;
      else cell += c;
    } else if (c === '"') q = true;
    else if (c === ",") {
      row.push(cell);
      cell = "";
    } else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(cell);
      if (row.some((x) => x !== "")) rows.push(row);
      row = [];
      cell = "";
    } else cell += c;
  }
  if (cell !== "" || row.length) {
    row.push(cell);
    rows.push(row);
  }
  const [head, ...body] = rows;
  return body.map((r) => Object.fromEntries(head.map((h, i) => [h.trim(), (r[i] ?? "").trim()])));
}

export function loadCatalog(path = CATALOG_PATH) {
  if (!existsSync(path)) {
    throw new Error(`No existe ${path}. Ejecuta: node ${join(SHARED_ROOT, "tools", "sfx-catalog.mjs")}`);
  }
  return JSON.parse(readFileSync(path, "utf8"));
}

export function licenseClass(license) {
  const l = (license || "").toUpperCase();
  if (!l || l === "UNKNOWN") return "unknown";
  if (/NC|ND/.test(l)) return "blocked";
  if (l === "CC0" || l === "GENERATED" || l === "KENNEY-CC0") return "free";
  if (/^(CC-)?BY(-SA)?( ?\d(\.\d)?)?$/.test(l) || l === "BY") return "attribution";
  return "unknown";
}

export async function pool(items, size, fn) {
  const out = new Array(items.length);
  let next = 0;
  const run = async () => {
    while (next < items.length) {
      const i = next++;
      out[i] = await fn(items[i], i);
    }
  };
  await Promise.all(Array.from({ length: Math.min(size, items.length) }, run));
  return out;
}
