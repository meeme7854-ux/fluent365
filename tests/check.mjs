// Vérifie la syntaxe de tous les <script> de index.html (node tests/check.mjs [fichier])
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { tmpdir } from "node:os";
import { join } from "node:path";
const file = process.argv[2] || new URL("../index.html", import.meta.url).pathname;
const html = readFileSync(file, "utf8");
const re = /<script(?![^>]*type="application\/json")[^>]*>([\s\S]*?)<\/script>/g;
const dir = mkdtempSync(join(tmpdir(), "f365-"));
let n = 0, m;
while ((m = re.exec(html))) {
  if (!m[1].trim()) continue;
  const f = join(dir, `s${n++}.js`); writeFileSync(f, m[1]);
  execFileSync(process.execPath, ["--check", f], { stdio: "inherit" });
}
console.log(`OK : ${n} script(s) sans erreur de syntaxe`);
