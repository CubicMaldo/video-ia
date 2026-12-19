import { spawnSync } from "node:child_process";
import { join, resolve } from "node:path";
import { SHARED_ROOT } from "./sfx-lib.mjs";

const args = process.argv.slice(2);
const dir = resolve(args.find((a) => !a.startsWith("--")) || ".");
const showInfo = args.includes("--info");
const cli = join(SHARED_ROOT, "skills", "hyperframes", "scripts", "plugin-cli.mjs");

const run = spawnSync(process.execPath, [cli, "check", "--json"], { cwd: dir, encoding: "utf8", maxBuffer: 64 * 1024 * 1024 });
const raw = run.stdout || "";
const start = raw.indexOf("{");
if (start < 0) {
  console.error(`hyperframes check no devolvio JSON (exit ${run.status}).\n${(run.stderr || raw).slice(0, 2000)}`);
  process.exit(2);
}
const report = JSON.parse(raw.slice(start));
const findings = [];
(function walk(o) {
  if (Array.isArray(o)) o.forEach(walk);
  else if (o && typeof o === "object") {
    if (o.code && o.severity && o.message) findings.push(o);
    Object.values(o).forEach(walk);
  }
})(report);

const seen = new Set();
const order = { error: 0, warning: 1, info: 2 };
const unique = findings
  .filter((f) => {
    const k = `${f.code}|${f.selector || ""}|${f.message.slice(0, 80)}`;
    if (seen.has(k)) return false;
    seen.add(k);
    return showInfo || f.severity !== "info";
  })
  .sort((a, b) => (order[a.severity] ?? 3) - (order[b.severity] ?? 3));

const count = (s) => unique.filter((f) => f.severity === s).length;
console.log(`hyperframes check: ${report.ok ? "OK" : "FALLA"} | errores ${count("error")} | avisos ${count("warning")}`);
for (const f of unique) {
  const at = f.time !== undefined ? ` @${Number(f.time).toFixed(2)}s` : "";
  console.log(`  ${f.severity.toUpperCase()} ${f.code}${at} ${f.selector || ""}\n    ${f.message.slice(0, 260)}`);
}
process.exit(report.ok ? 0 : 1);
