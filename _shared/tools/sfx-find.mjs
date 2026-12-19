import { loadCatalog } from "./sfx-lib.mjs";

const args = process.argv.slice(2);
const flag = (name) => {
  const i = args.indexOf(name);
  return i >= 0 ? args[i + 1] : undefined;
};
const terms = args.filter((a, i) => !a.startsWith("--") && !(i > 0 && ["--max-dur", "--min-dur", "--limit"].includes(args[i - 1])));
const onlyFree = args.includes("--free");
const maxDur = Number(flag("--max-dur") ?? Infinity);
const minDur = Number(flag("--min-dur") ?? 0);
const limit = Number(flag("--limit") ?? 25);

if (!terms.length) {
  console.log("Uso: node sfx-find.mjs <palabras...> [--free] [--min-dur s] [--max-dur s] [--limit n]");
  process.exit(1);
}

const hits = loadCatalog()
  .filter((e) => !e.silent && e.use !== "blocked")
  .filter((e) => !onlyFree || e.use === "free")
  .filter((e) => e.duration >= minDur && e.duration <= maxDur)
  .filter((e) => {
    const hay = `${e.path} ${e.title} ${e.creator}`.toLowerCase();
    return terms.every((t) => hay.includes(t.toLowerCase()));
  })
  .slice(0, limit);

for (const e of hits) {
  console.log(
    `${e.path}\n    dur ${e.duration}s | onset ${e.onset} | pico ${e.peak} | cola ${e.tailEnd} | ${e.peakDb} dBFS | ${e.license}${e.use === "attribution" ? " (atribucion)" : ""} ${e.creator}`,
  );
}
console.log(`${hits.length} resultado(s).`);
