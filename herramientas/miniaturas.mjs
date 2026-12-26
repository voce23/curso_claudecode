// Miniaturas de YouTube (1280 × 720) de un video del curso, dibujadas con el kit de CODE ART.
// Uso (desde la carpeta CODE ART): node <esta carpeta>/miniaturas.mjs <proyecto> <salida> [A B C]
// Cada letra es una función exportada por <proyecto>/video/miniaturas.js: export function A(g) { … } (lienzo de 1920 × 1080).
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { execFileSync } from "node:child_process";
const RAIZ = process.env.CODE_ART || process.cwd();
const { abrir } = await import(pathToFileURL(path.join(RAIZ, "motor/lib/proyecto.mjs")).href);
const { preparar } = await import(pathToFileURL(path.join(RAIZ, "motor/lib/cuadro.mjs")).href);
const [proy, salida, ...letras] = process.argv.slice(2);
const dir = path.resolve(proy), out = path.resolve(salida);
fs.mkdirSync(out, { recursive: true });
const p = await abrir(dir), est = preparar(p);
const mod = await import(pathToFileURL(path.join(dir, "video/miniaturas.js")).href);
for (const L of letras.length ? letras : ["A", "B", "C"]) {
  est.g.setTransform(1, 0, 0, 1, 0, 0); est.g.globalAlpha = 1; est.g.shadowBlur = 0; est.g.shadowColor = "rgba(0,0,0,0)"; est.g.fillStyle = "#000"; est.g.fillRect(0, 0, 1920, 1080);
  est.g.save(); mod[L](est.g); est.g.restore();
  const png = path.join(out, `miniatura-${L}-grande.png`); fs.writeFileSync(png, est.lienzo.toBuffer("image/png"));
  const jpg = path.join(out, `miniatura-${L}.jpg`);
  execFileSync("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", "-i", png, "-vf", "scale=1280:720:flags=lanczos", "-q:v", "3", jpg]);
  fs.unlinkSync(png); console.log(jpg, fs.statSync(jpg).size, "bytes");
}
