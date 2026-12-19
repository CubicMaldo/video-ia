import { existsSync, readFileSync, readdirSync, statSync, writeFileSync } from "node:fs";
import { basename, dirname, join, relative, sep } from "node:path";
import { AUDIO_EXT, CATALOG_PATH, SFX_ROOT, SHARED_ROOT, analyzeAudio, licenseClass, parseCsv, pool, sha1 } from "./sfx-lib.mjs";

const force = process.argv.includes("--force");
const rel = (p) => relative(SFX_ROOT, p).split(sep).join("/");

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    const st = statSync(p);
    if (st.isDirectory()) walk(p, out);
    else if (AUDIO_EXT.test(name)) out.push(p);
  }
  return out;
}

const byPath = new Map();
const byBase = new Map();
const addMeta = (path, base, meta) => {
  if (path) byPath.set(path, meta);
  if (base && !byBase.has(base)) byBase.set(base, meta);
};

const indexCsv = join(SHARED_ROOT, "assets", "INDEX.csv");
if (existsSync(indexCsv)) {
  for (const r of parseCsv(readFileSync(indexCsv, "utf8"))) {
    if (!r.path?.startsWith("sfx/")) continue;
    const p = r.path.slice(4);
    addMeta(p, basename(p), { title: r.title, creator: r.creator, license: r.license, source: r.source_url });
  }
}
const kenneyDirs = [];
(function scanMeta(dir) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) scanMeta(p);
    else if (name === "ATTRIBUTION.csv") {
      for (const r of parseCsv(readFileSync(p, "utf8"))) {
        if (!r.file) continue;
        addMeta(null, basename(r.file), { title: r.title, creator: r.creator, license: r.license, source: r.source_url });
      }
    } else if (/^LICENSE_kenney/i.test(name)) kenneyDirs.push(dir);
  }
})(SFX_ROOT);

const previous = new Map();
if (existsSync(CATALOG_PATH) && !force) {
  for (const e of JSON.parse(readFileSync(CATALOG_PATH, "utf8"))) previous.set(e.path, e);
}

const files = walk(SFX_ROOT);
let analyzed = 0;
let failed = 0;
const entries = await pool(files, 6, async (file) => {
  const path = rel(file);
  const st = statSync(file);
  const prev = previous.get(path);
  if (prev && prev.size === st.size && prev.mtimeMs === Math.round(st.mtimeMs)) return prev;
  let meta = byPath.get(path) || byBase.get(basename(path));
  if (!meta && kenneyDirs.some((d) => file.startsWith(d + sep)) && /_\d{3}\.(wav|ogg)$/i.test(path)) {
    meta = { title: basename(path), creator: "Kenney", license: "CC0", source: "https://kenney.nl" };
  }
  if (meta && !meta.creator && kenneyDirs.some((d) => file.startsWith(d + sep))) meta = { ...meta, creator: "Kenney" };
  if (!meta && /earshot/i.test(path)) meta = { title: basename(path), creator: "earshot", license: "generated", source: "" };
  try {
    const a = await analyzeAudio(file);
    analyzed++;
    if (analyzed % 100 === 0) process.stderr.write(`  ${analyzed} analizados...\n`);
    const license = meta?.license || "unknown";
    return {
      path,
      category: dirname(path).split("/").join("/"),
      ...a,
      title: meta?.title || basename(path),
      creator: meta?.creator || "",
      license,
      use: licenseClass(license),
      source: meta?.source || "",
      sha1: sha1(file),
      size: st.size,
      mtimeMs: Math.round(st.mtimeMs),
    };
  } catch (e) {
    failed++;
    process.stderr.write(`  ERROR ${path}: ${e.message}\n`);
    return null;
  }
});

const catalog = entries.filter(Boolean).sort((a, b) => a.path.localeCompare(b.path));
writeFileSync(CATALOG_PATH, JSON.stringify(catalog, null, 1));
const count = (k) => catalog.filter((e) => e.use === k).length;
console.log(`Catalogo: ${catalog.length} archivos (${analyzed} analizados ahora, ${failed} con error) -> ${CATALOG_PATH}`);
console.log(`Licencias: libre ${count("free")} | atribucion ${count("attribution")} | bloqueado ${count("blocked")} | desconocida ${count("unknown")}`);
