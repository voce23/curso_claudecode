// Genera los archivos de planos de un video del curso desde un mapa JSON: [[fn, archivo, frase, fundido], ...]
// Uso (desde la carpeta CODE ART): PLANOS_DIR="$PWD/<proyecto>/video/planos" node planos.mjs mapaN.json
import fs from "node:fs";
const P = process.env.PLANOS_DIR;
const E = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
fs.rmSync(P, { recursive: true, force: true }); fs.mkdirSync(P, { recursive: true });
E.forEach(([fn, arch, fr, fund], i) => {
  const nn = String(i + 1).padStart(2, "0");
  const sig = E[i + 1] ? `FR(${E[i + 1][2]}).inicio` : `FR(${fr}).fin + 0.5`;
  fs.writeFileSync(`${P}/${nn}-${fn}.js`, `import { ${fn} } from "../${arch}.js";\nimport { FR, envolver } from "../mundo.js";\nexport const desde = ${i === 0 ? 0 : `FR(${fr}).inicio`};\n${fund ? 'export const entrada = "fundido";\n' : ""}export const dibuja = envolver(${fn}, desde, ${sig} - desde);\n`);
});
console.log(E.length, "planos");
