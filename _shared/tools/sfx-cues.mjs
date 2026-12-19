import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { basename, dirname, join, resolve } from "node:path";
import { SFX_ROOT, analyzeAudio, licenseClass, loadCatalog, sha1 } from "./sfx-lib.mjs";

const args = process.argv.slice(2);
const motionDir = resolve(args.find((a) => !a.startsWith("--")) || ".");
const dryRun = args.includes("--dry-run");
const cuesPath = join(motionDir, "cues.json");
const indexPath = join(motionDir, "index.html");
const BEGIN = "<!-- sfx:begin -->";
const END = "<!-- sfx:end -->";

if (!existsSync(cuesPath)) {
  console.error(`No existe ${cuesPath}`);
  process.exit(1);
}
const spec = JSON.parse(readFileSync(cuesPath, "utf8"));
const catalog = loadCatalog();
const byPath = new Map(catalog.map((e) => [e.path, e]));
const bySha = new Map(catalog.map((e) => [e.sha1, e]));

const errors = [];
const warnings = [];
const maxGap = spec.maxGap ?? 1.5;
const maxClip = spec.maxClipSec ?? 6;
const total = spec.duration;
if (!(total > 0)) errors.push('cues.json necesita "duration" (segundos totales del video).');

const r3 = (n) => Math.round(n * 1000) / 1000;
const placed = [];
const ids = new Set();

for (const cue of spec.cues || []) {
  if (!cue.id || ids.has(cue.id)) {
    errors.push(`Cue sin id o id repetido: ${JSON.stringify(cue)}`);
    continue;
  }
  ids.add(cue.id);
  let entry;
  let localName;
  if (cue.sfx) {
    entry = byPath.get(cue.sfx);
    if (!entry) {
      errors.push(`[${cue.id}] "${cue.sfx}" no esta en el catalogo (ruta relativa a _shared/assets/sfx).`);
      continue;
    }
    localName = cue.as || basename(cue.sfx).replace(/[^A-Za-z0-9._-]/g, "-");
  } else if (cue.file) {
    const abs = join(motionDir, cue.file);
    if (!existsSync(abs)) {
      errors.push(`[${cue.id}] no existe ${cue.file}`);
      continue;
    }
    entry = bySha.get(sha1(abs)) || { path: cue.file, ...(await analyzeAudio(abs)), license: cue.license || "unknown", creator: "", title: basename(abs), source: "" };
    localName = null;
  } else {
    errors.push(`[${cue.id}] falta "sfx" (biblioteca) o "file" (local).`);
    continue;
  }

  const align = cue.align || "onset";
  const offset = align === "peak" ? entry.peak : align === "start" ? 0 : entry.onset;
  let start = r3(cue.at - offset);
  if (start < 0) {
    if (start < -0.03) warnings.push(`[${cue.id}] empezaria en ${start}s; se fija en 0 (el golpe llega ${r3(-start)}s tarde).`);
    start = 0;
  }
  const dur = r3(Math.min(entry.duration, cue.dur ?? Math.min(entry.duration, entry.tailEnd + 0.25)));
  const audibleEnd = start + Math.min(dur, entry.tailEnd || dur);
  if (dur > maxClip && !cue.bed) {
    warnings.push(`[${cue.id}] dura ${dur}s (> ${maxClip}s). Si es un lecho continuo, marca "bed": true y revisa que no se repita.`);
  }
  const cls = licenseClass(entry.license);
  if (cls === "blocked") errors.push(`[${cue.id}] licencia ${entry.license} no permite uso comercial: ${entry.path}`);
  if (cls === "unknown") warnings.push(`[${cue.id}] licencia desconocida: ${entry.path}`);

  placed.push({ cue, entry, localName, file: cue.file || `assets/sfx/${localName}`, start, dur, audibleEnd, cls });
}

placed.sort((a, b) => a.start - b.start);

const covered = placed.map((p) => [p.start, p.audibleEnd]).sort((a, b) => a[0] - b[0]);
let reach = 0;
const gaps = [];
for (const [s, e] of covered) {
  if (s - reach > maxGap) gaps.push([r3(reach), r3(s)]);
  reach = Math.max(reach, e);
}
if (total && total - reach > maxGap) gaps.push([r3(reach), r3(total)]);
for (const [a, b] of gaps) warnings.push(`Hueco sin sonido ${a}-${b}s (${r3(b - a)}s > ${maxGap}s).`);

const uses = new Map();
for (const p of placed) uses.set(p.entry.path, (uses.get(p.entry.path) || 0) + 1);
for (const [path, n] of uses) {
  if (placed.length >= 8 && n / placed.length > 0.35) {
    warnings.push(`"${path}" suena en ${n} de ${placed.length} cues: se va a sentir repetitivo; alterna con otra variante.`);
  }
}
for (let i = 2; i < placed.length; i++) {
  const a = placed[i - 2].entry.path;
  if (a === placed[i - 1].entry.path && a === placed[i].entry.path && !placed[i].cue.series) {
    warnings.push(`[${placed[i].cue.id}] tercer "${basename(a)}" seguido; si es intencional (serie), marca "series": true.`);
  }
}
for (let i = 1; i < placed.length; i++) {
  const p = placed[i];
  const q = placed[i - 1];
  if (p.entry.path === q.entry.path && p.start - q.start < 0.08) {
    warnings.push(`[${p.cue.id}] mismo sonido a ${r3(p.start - q.start)}s del anterior: suena a eco (flam).`);
  }
}

const tags = placed.map((p) => {
  const c = p.cue;
  const attrs = [
    `id="sfx-${c.id}"`,
    `class="clip"`,
    `src="${p.file}"`,
    `data-start="${p.start}"`,
    `data-duration="${p.dur}"`,
    `data-track-index="${c.track ?? 11}"`,
    `data-volume="${c.vol ?? 0.7}"`,
  ];
  const fade = c.fade ?? (p.dur < p.entry.duration - 0.05 && p.dur > 0.5 ? 0.25 : 0);
  if (fade) attrs.push(`data-fade-out="${fade}"`);
  return `      <audio ${attrs.join(" ")}></audio>`;
});

for (const e of errors) console.error(`ERROR ${e}`);
for (const w of warnings) console.log(`AVISO ${w}`);
if (errors.length) process.exit(1);

const credits = [...new Map(placed.map((p) => [p.entry.path, p])).values()];
console.log(`${placed.length} cues, ${credits.length} sonidos distintos, cobertura hasta ${r3(reach)}s de ${total}s.`);
if (dryRun) {
  console.log(tags.join("\n"));
  process.exit(0);
}

const html = readFileSync(indexPath, "utf8");
const i = html.indexOf(BEGIN);
const j = html.indexOf(END);
if (i < 0 || j < i) {
  console.error(`index.html necesita los marcadores ${BEGIN} y ${END} dentro del root.`);
  process.exit(1);
}
writeFileSync(indexPath, html.slice(0, i + BEGIN.length) + "\n" + tags.join("\n") + "\n      " + html.slice(j));

mkdirSync(join(motionDir, "assets", "sfx"), { recursive: true });
for (const p of placed) {
  if (!p.localName) continue;
  const dst = join(motionDir, "assets", "sfx", p.localName);
  const src = join(SFX_ROOT, p.entry.path);
  if (!existsSync(dst) || sha1(dst) !== p.entry.sha1) copyFileSync(src, dst);
}

const lines = ["SFX usados (generado por sfx-cues.mjs; no editar a mano)", ""];
const needAttribution = credits.filter((p) => p.cls === "attribution");
if (needAttribution.length) {
  lines.push("ATRIBUCION OBLIGATORIA (pegar en la descripcion de la publicacion):");
  for (const p of needAttribution) lines.push(`- "${p.entry.title}" por ${p.entry.creator || "?"} (${p.entry.license}) ${p.entry.source}`.trimEnd());
  lines.push("");
}
lines.push("Inventario completo:");
for (const p of credits) {
  lines.push(`- ${p.entry.path} | ${p.entry.license} | ${p.entry.creator || "-"} | ${p.entry.source || "-"}`);
}
writeFileSync(join(dirname(motionDir), "credits.txt"), lines.join("\n") + "\n");
console.log(`index.html actualizado. Creditos -> ${join(dirname(motionDir), "credits.txt")}${needAttribution.length ? ` (${needAttribution.length} requieren atribucion)` : ""}`);
