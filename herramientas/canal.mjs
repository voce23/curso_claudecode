// Imágenes del canal (banner 2560×1440, foto de perfil 800×800, marca de agua 150×150) con el kit de CODE ART.
// Uso (desde la carpeta CODE ART): node <esta carpeta>/canal.mjs <proyecto con video/canal.js> <salida>
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
const RAIZ = process.env.CODE_ART || process.cwd();
const imp = (r) => import(pathToFileURL(path.join(RAIZ, r)).href);
const { abrir } = await imp("motor/lib/proyecto.mjs");
const { createCanvas } = await imp("node_modules/@napi-rs/canvas/index.js");
const [proy, salida] = process.argv.slice(2);
const dir = path.resolve(proy), out = path.resolve(salida); fs.mkdirSync(out, { recursive: true });
await abrir(dir);
const mod = await import(pathToFileURL(path.join(dir, "video/canal.js")).href);
// banner
{ const c = createCanvas(2560, 1440), g = c.getContext("2d"); g.scale(2560 / 1920, 1440 / 1080); mod.banner(g); fs.writeFileSync(path.join(out, "banner-2560x1440.png"), c.toBuffer("image/png")); }
// avatar
{ const c = createCanvas(800, 800), g = c.getContext("2d"); mod.avatar(g); fs.writeFileSync(path.join(out, "foto-de-perfil-800x800.png"), c.toBuffer("image/png"));
  const w = createCanvas(150, 150), gw = w.getContext("2d"); gw.drawImage(c, 0, 0, 150, 150); fs.writeFileSync(path.join(out, "marca-de-agua-150x150.png"), w.toBuffer("image/png")); }
console.log("listo", out);
