#!/usr/bin/env node
// Construye el sitio local del curso: node construir.mjs
// Lee la lista de videos (datos/lista-de-videos.md), las guías (guias/NN.md) y los videos (media/NN.mp4)
// y escribe todo en sitio/: portada, una página por video, y la guía de cada video en PDF y EPUB.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const LISTA = path.join(AQUI, 'datos', 'lista-de-videos.md');
const FUENTES = ['Medium', 'Bold', 'ExtraBold'];
const fuenteRuta = t => path.join(AQUI, 'datos', `Figtree-${t}.ttf`);
const SITIO = path.join(AQUI, 'sitio');
const CURSO = 'Claude Code de cero a profesional';

const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const nn = n => String(n).padStart(2, '0');
const existe = p => fs.existsSync(p);

// ---------- la lista ----------
function leerLista() {
  const mods = []; let mod = null; let parte = null;
  for (const l of fs.readFileSync(LISTA, 'utf8').split('\n')) {
    const pa = l.match(/^## (Parte \d+): ([^|]+)\|(.*)$/);
    if (pa) { parte = { id: pa[1], titulo: pa[2].trim(), nota: pa[3].trim() }; continue; }
    const m = l.match(/^## (Módulo \d+): (.+)$/);
    if (m) { mod = { id: m[1], titulo: m[2].replace(/\s*\(.*$/, '').replace(/,.*$/, '').trim(), parte, videos: [] }; mods.push(mod); continue; }
    const r = l.match(/^\| (\d+) \| (.+?) \| (.+?) \|/);
    if (r && mod) mod.videos.push({ n: +r[1], titulo: r[2].trim(), practica: r[3].trim() });
  }
  return mods;
}

// ---------- markdown pequeño ----------
function inline(s) {
  const codigo = [];
  const t = s.replace(/`([^`]+)`/g, (_, c) => { codigo.push(c); return `\u0000${codigo.length - 1}\u0000`; });
  return esc(t).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*(.+?)\*/g, '<em>$1</em>').replace(/\u0000(\d+)\u0000/g, (_, n) => `<code>${esc(codigo[n])}</code>`);
}
function md(texto) {
  const L = texto.split('\n'); const out = []; let i = 0;
  while (i < L.length) {
    const l = L[i];
    if (!l.trim()) { i++; continue; }
    let m;
    if (l.startsWith('```')) { const c = []; i++; while (i < L.length && !L[i].startsWith('```')) { c.push(L[i]); i++; } i++; out.push(`<pre><code>${esc(c.join('\n'))}</code></pre>`); continue; }
    if ((m = l.match(/^(#{1,3}) (.+)/))) { out.push(`<h${m[1].length}>${inline(m[2])}</h${m[1].length}>`); i++; continue; }
    if ((m = l.match(/^!\[(.*?)\]\((.+?)\)\s*$/))) { out.push(`<figure><img src="\u0001IMG:${m[2]}\u0001" alt="${esc(m[1])}"/><figcaption>${inline(m[1])}</figcaption></figure>`); i++; continue; }
    if (l.startsWith('> ')) { const b = []; while (i < L.length && L[i].startsWith('>')) { b.push(L[i].replace(/^>\s?/, '')); i++; } out.push(`<blockquote>${md(b.join('\n'))}</blockquote>`); continue; }
    if (l.startsWith('|')) { const t = []; while (i < L.length && L[i].startsWith('|')) { t.push(L[i]); i++; }
      const fila = x => x.split('|').slice(1, -1).map(c => c.trim());
      const [cab, , ...cuerpo] = t;
      out.push(`<table><thead><tr>${fila(cab).map(c => `<th>${inline(c)}</th>`).join('')}</tr></thead><tbody>${cuerpo.map(r => `<tr>${fila(r).map(c => `<td>${inline(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`); continue; }
    if (/^- /.test(l)) { const it = []; while (i < L.length && /^- /.test(L[i])) { it.push(L[i].slice(2)); i++; }
      out.push(`<ul>${it.map(x => x.startsWith('[ ] ') ? `<li class="caja">${inline(x.slice(4))}</li>` : `<li>${inline(x)}</li>`).join('')}</ul>`); continue; }
    if (/^\d+\. /.test(l)) { const ini = l.match(/^(\d+)\./)[1]; const it = []; while (i < L.length && /^\d+\. /.test(L[i])) { it.push(L[i].replace(/^\d+\. /, '')); i++; } out.push(`<ol start="${ini}">${it.map(x => `<li>${inline(x)}</li>`).join('')}</ol>`); continue; }
    const p = []; while (i < L.length && L[i].trim() && !/^(#{1,3} |> |\||- |\d+\. |```|!\[)/.test(L[i])) { p.push(L[i]); i++; }
    out.push(`<p>${inline(p.join(' '))}</p>`);
  }
  return out.join('\n');
}

// ---------- estilos ----------
const CSS_BASE = `
:root{--fondo:#fff8ee;--tinta:#1f1b2d;--suave:#5d5871;--acento:#ff5a36;--azul:#2c4bff;--tarjeta:#ffffff;--linea:#eadfce;--ok:#18a058}
@media (prefers-color-scheme:dark){:root:not([data-claro]){--fondo:#17141f;--tinta:#f4efe6;--suave:#b5aec4;--tarjeta:#221e2d;--linea:#352f45}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--fondo);color:var(--tinta);font:500 18px/1.65 Figtree,system-ui,sans-serif}
a{color:var(--azul)}
.ancho{max-width:1040px;margin:0 auto;padding:0 20px}
header.sup{border-bottom:1px solid var(--linea)}header.sup .ancho{display:flex;align-items:center;justify-content:space-between;height:64px}
header.sup a.marca{font-weight:800;color:var(--tinta);text-decoration:none;font-size:20px}
header.sup a.marca b{color:var(--acento)}
header.sup span.local{font-size:13px;background:var(--tinta);color:var(--fondo);padding:4px 10px;border-radius:99px}
.heroe{padding:56px 0 36px}
.heroe h1{font-size:clamp(34px,6vw,60px);line-height:1.05;margin:0 0 16px;font-weight:800;letter-spacing:-.02em}
.heroe h1 em{font-style:normal;color:var(--acento)}
.heroe p{font-size:20px;color:var(--suave);max-width:640px;margin:0 0 24px}
.pasos{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:8px 0 40px}
.paso{background:var(--tarjeta);border:1px solid var(--linea);border-radius:16px;padding:18px}
.paso b{display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--acento);color:#fff;margin-bottom:8px}
.paso p{margin:0;font-size:16px;color:var(--suave)}
.modulo{margin:40px 0 12px;font-size:24px;font-weight:800}
.parte{margin:56px 0 8px;padding:20px 24px;border-radius:20px;background:var(--tinta);color:var(--fondo)}.parte h2{margin:0;font-size:28px;font-weight:800;color:#ffc928}.parte p{margin:6px 0 0;color:var(--fondo);opacity:.85}
.lista{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.tarj{display:flex;gap:14px;align-items:flex-start;background:var(--tarjeta);border:1px solid var(--linea);border-radius:16px;padding:14px 16px;text-decoration:none;color:inherit}
.tarj.vivo:hover{border-color:var(--acento);transform:translateY(-2px)}
.tarj{transition:transform .15s,border-color .15s}
.tarj .num{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:var(--linea);font-weight:800}
.tarj.vivo .num{background:var(--acento);color:#fff}
.tarj h3{margin:0 0 4px;font-size:17px;line-height:1.3}
.chip{display:inline-block;font-size:12px;font-weight:700;padding:2px 9px;border-radius:99px;background:var(--linea);color:var(--suave)}
.chip.ok{background:#d9f4e4;color:#0b6b37}.chip.guia{background:#dfe6ff;color:#1c36b8}
.tarj.apagada{opacity:.62}
footer{margin:64px 0 32px;color:var(--suave);font-size:14px}
.video{margin:28px 0}
.video video{width:100%;border-radius:18px;background:#000;aspect-ratio:16/9}
.pronto{display:grid;place-items:center;text-align:center;aspect-ratio:16/9;border-radius:18px;background:repeating-linear-gradient(45deg,var(--tarjeta),var(--tarjeta) 14px,var(--fondo) 14px,var(--fondo) 28px);border:2px dashed var(--linea);color:var(--suave);padding:20px}
.descarga{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0}
.boton{display:inline-flex;gap:10px;align-items:center;padding:14px 22px;border-radius:14px;background:var(--acento);color:#fff;font-weight:800;text-decoration:none;font-size:17px}
.boton.otro{background:var(--azul)}
.boton.txt{background:var(--verde,#24c06b)}
.boton.apagado{background:var(--linea);color:var(--suave);pointer-events:none}
.guia strong{font-weight:800}.guia h1,.guia h2{font-weight:800}.guia h1{font-size:clamp(30px,5vw,44px);line-height:1.1;margin:.2em 0}
.guia h2{font-size:26px;margin:1.8em 0 .4em}
.guia blockquote{margin:1em 0;padding:4px 20px;border-left:5px solid var(--acento);background:var(--tarjeta);border-radius:0 12px 12px 0}
.guia table{width:100%;border-collapse:collapse;margin:1em 0;font-size:16px}
.guia th,.guia td{border:1px solid var(--linea);padding:10px 12px;text-align:left;vertical-align:top}
.guia th{background:var(--tarjeta)}
.guia h3{font-size:20px;font-weight:800;margin:1.5em 0 .3em}
.guia figure{margin:1em 0;text-align:center}figure img{max-width:100%;border:1px solid #d8cfc2;border-radius:8px}figcaption{font-size:12.5px;color:#6b6478;margin-top:.3em}
pre{background:#1f1b2d;color:#f4f1ea;padding:16px 18px;border-radius:12px;overflow-x:auto;font-size:15px;line-height:1.5;margin:1em 0}
.guia code{font-family:ui-monospace,Menlo,Consolas,'DejaVu Sans Mono',monospace;background:var(--tarjeta);padding:1px 6px;border-radius:5px;font-size:.9em}
.guia pre code{background:none;padding:0;font-size:inherit}
.guia li.caja{list-style:none;margin-left:-1.2em}.guia li.caja::before{content:"☐ ";}
.nav{display:flex;justify-content:space-between;gap:12px;margin:40px 0}
.nav a{padding:12px 16px;border:1px solid var(--linea);border-radius:12px;text-decoration:none;background:var(--tarjeta)}
@media(max-width:720px){.pasos{grid-template-columns:1fr}body{font-size:17px}}
`;
const fuenteCss = [['Medium', 500], ['Bold', 700], ['ExtraBold', 800]].map(([t, w]) => `@font-face{font-family:Figtree;font-weight:${w};src:url(fuente/Figtree-${t}.ttf)}`).join('');

// ---------- páginas ----------
function pagina({ titulo, cuerpo, raiz = '.', descripcion = '' }) {
  return `<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>${esc(titulo)}</title><meta name="description" content="${esc(descripcion)}">
<link rel="stylesheet" href="${raiz}/estilo.css"></head><body>
<header class="sup"><div class="ancho"><a class="marca" href="${raiz}/">Claude Code <b>de cero a pro</b></a><span class="local">solo local</span></div></header>
${cuerpo}
<footer><div class="ancho">Curso independiente. No es un material oficial de Anthropic. Hecho con CODE ART.</div></footer>
</body></html>`;
}

function estado(v) {
  const video = existe(path.join(AQUI, 'media', `${nn(v.n)}.mp4`));
  const guia = existe(path.join(AQUI, 'guias', `${nn(v.n)}.md`));
  return { video, guia, vivo: video || guia };
}

function portada(mods) {
  const disponibles = mods.flatMap(m => m.videos).filter(v => estado(v).vivo).length;
  const total = mods.reduce((a, m) => a + m.videos.length, 0);
  let _p = null; const secciones = mods.map(m => { const cab = m.parte && m.parte !== _p ? (_p = m.parte, `<section class="parte"><h2>${esc(m.parte.id)}: ${esc(m.parte.titulo)}</h2><p>${esc(m.parte.nota)}</p></section>`) : ''; return cab + `<h2 class="modulo">${esc(m.id)}: ${esc(m.titulo)}</h2><div class="lista">${m.videos.map(v => {
    const e = estado(v);
    const chip = e.video ? '<span class="chip ok">Video y guía</span>' : e.guia ? '<span class="chip guia">Guía lista</span>' : '<span class="chip">Próximamente</span>';
    const tag = e.vivo ? 'a' : 'div';
    return `<${tag} class="tarj ${e.vivo ? 'vivo' : 'apagada'}" ${e.vivo ? `href="video/${nn(v.n)}/"` : ''}><span class="num">${v.n}</span><div><h3>${esc(v.titulo)}</h3>${chip}</div></${tag}>`;
  }).join('')}</div>`; }).join('');
  return pagina({
    titulo: `${CURSO}: curso`,
    descripcion: 'Aprende Claude Code paso a paso hasta publicar tu propia plataforma, con videos y guías para descargar.',
    cuerpo: `<main class="ancho"><section class="heroe"><h1>Aprende <em>Claude Code</em> desde cero hasta publicar tu plataforma</h1>
<p>Un video por clase, con su guía para descargar en PDF o EPUB. Cada clase termina con una práctica, y todo el curso construye un solo proyecto real: una plataforma de cursos en línea con Django.</p></section>
<div class="pasos"><div class="paso"><b>1</b><p>Mira el video.</p></div><div class="paso"><b>2</b><p>Si algo no quedó claro, descarga la guía y léela con calma.</p></div><div class="paso"><b>3</b><p>Haz la práctica del final. Es lo que de verdad enseña.</p></div></div>
<p style="color:var(--suave)">${disponibles} de ${total} clases listas.</p>${secciones}</main>`
  });
}

function paginaVideo(v, mods) {
  const e = estado(v); const n = nn(v.n);
  const todos = mods.flatMap(m => m.videos);
  const ant = todos.find(x => x.n === v.n - 1), sig = todos.find(x => x.n === v.n + 1);
  const mod = mods.find(m => m.videos.includes(v));
  const enlace = (x, pre) => x ? `<a href="../${nn(x.n)}/">${pre} ${esc(x.titulo.replace(/\s*\(.*$/, ''))}</a>` : '<span></span>';
  let guiaHtml = e.guia ? md(fs.readFileSync(path.join(AQUI, 'guias', `${n}.md`), 'utf8')) : `<h1>${esc(v.titulo)}</h1><p>La guía de esta clase llegará pronto.</p>`;
  // las imágenes de la guía se copian a sitio/guias-img/ y la página las enlaza (sin esto salía el marcador «IMG:» y la imagen rota)
  guiaHtml = guiaHtml.replace(/\u0001IMG:(.+?)\u0001/g, (_, r) => {
    fs.mkdirSync(path.join(SITIO, 'guias-img'), { recursive: true });
    fs.copyFileSync(rutaImg(r), path.join(SITIO, 'guias-img', path.basename(r)));
    return `../../guias-img/${path.basename(r)}`;
  });
  const reproductor = e.video
    ? `<div class="video"><video controls preload="metadata" poster="../../videos/${n}.jpg" src="../../videos/${n}.mp4"></video></div>`
    : `<div class="video"><div class="pronto"><div><strong>El video de esta clase llegará pronto.</strong><br>Mientras tanto, puedes leer la guía.</div></div></div>`;
  const tieneTxt = fs.existsSync(path.join(AQUI, 'comandos', `${n}.txt`));
  const botonTxt = tieneTxt ? `<a class="boton txt" href="../../descargas/comandos-${n}.txt" download>⬇ Comandos (TXT)</a>` : '';
  const botones = e.guia
    ? `<div class="descarga"><a class="boton" href="../../descargas/guia-${n}.pdf" download>⬇ Guía en PDF</a><a class="boton otro" href="../../descargas/guia-${n}.epub" download>⬇ Guía en EPUB</a>${botonTxt}</div>`
    : `<div class="descarga"><span class="boton apagado">Guía en PDF</span><span class="boton apagado">Guía en EPUB</span></div>`;
  return pagina({
    titulo: `${v.n}. ${v.titulo.replace(/\s*\(.*$/, '')} | ${CURSO}`, raiz: '../..', descripcion: v.practica,
    cuerpo: `<main class="ancho"><p style="margin:24px 0 0;color:var(--suave)"><a href="../../">Inicio</a> › ${esc(mod.id)}: ${esc(mod.titulo)} › Clase ${v.n}</p>
${reproductor}${botones}<article class="guia">${guiaHtml}</article>
<div class="nav">${enlace(ant, '←')}${enlace(sig, '→')}</div></main>`
  });
}

// ---------- PDF y EPUB de una guía ----------
function htmlGuia(v) {
  const cuerpo = md(fs.readFileSync(path.join(AQUI, 'guias', `${nn(v.n)}.md`), 'utf8'));
  return { cuerpo, titulo: (cuerpo.match(/<h1>(.+?)<\/h1>/) || [, `Guía ${v.n}`])[1].replace(/<[^>]+>/g, '') };
}
const CSS_LIBRO = `
body{font-family:Figtree,Georgia,serif;font-weight:500;line-height:1.6;color:#1f1b2d;margin:0}strong{font-weight:800}
h3{font-size:17px;margin:1.3em 0 .2em}h1{font-size:30px;font-weight:800;line-height:1.15;margin:0 0 .4em;color:#c8381a}h2{font-size:21px;margin:1.6em 0 .3em;color:#1f1b2d;border-bottom:2px solid #ffd9cf;padding-bottom:.15em}
p,li{font-size:15px}blockquote{margin:1em 0;padding:.1em 1em;border-left:5px solid #ff5a36;background:#fff3ee}
img{max-width:100%;height:auto}figure{margin:1em 0;text-align:center}figcaption{font-size:12px;color:#6b6478}table{width:100%;border-collapse:collapse;margin:1em 0}th,td{border:1px solid #d8cfc2;padding:7px 9px;text-align:left;vertical-align:top;font-size:14px}th{background:#f6efe5}
pre{background:#1f1b2d;color:#f4f1ea;padding:10px 14px;border-radius:8px;font-size:12.5px;line-height:1.45;white-space:pre-wrap;word-break:break-word;margin:.8em 0}pre code{background:none;color:inherit;padding:0;font-size:inherit}code{font-family:'DejaVu Sans Mono',Menlo,Consolas,monospace;background:#f1ebe0;color:#9c2c12;padding:1px 5px;border-radius:4px;font-size:.88em}\nli.caja{list-style:none}li.caja::before{content:"☐ "}
`;
const MIME = { '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg' };
const rutaImg = (r) => path.join(AQUI, 'guias', r);
function construirPdf(v) {
  let { cuerpo, titulo } = htmlGuia(v);
  cuerpo = cuerpo.replace(/\u0001IMG:(.+?)\u0001/g, (_, r) => `data:${MIME[path.extname(r)] || 'image/png'};base64,${fs.readFileSync(rutaImg(r)).toString('base64')}`);
  const tmp = path.join(AQUI, '.tmp'); fs.mkdirSync(tmp, { recursive: true });
  const f = path.join(tmp, `guia-${nn(v.n)}.html`);
  fs.writeFileSync(f, `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>${esc(titulo)}</title><style>${[['Medium', 500], ['Bold', 700], ['ExtraBold', 800]].map(([t, w]) => `@font-face{font-family:Figtree;font-weight:${w};src:url("file://${fuenteRuta(t)}")}`).join('')}@page{size:A4;margin:18mm 16mm}${CSS_LIBRO}</style></head><body>${cuerpo}<p style="margin-top:2em;color:#777;font-size:12px">Curso «${CURSO}». Guía para uso personal. No es un material oficial de Anthropic.</p></body></html>`);
  const salida = path.join(SITIO, 'descargas', `guia-${nn(v.n)}.pdf`);
  execFileSync('google-chrome', ['--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', `--print-to-pdf=${salida}`, `file://${f}`], { stdio: 'ignore' });
}
function construirEpub(v) {
  let { cuerpo, titulo } = htmlGuia(v);
  const imagenes = [];
  cuerpo = cuerpo.replace(/\u0001IMG:(.+?)\u0001/g, (_, r) => { if (!imagenes.includes(r)) imagenes.push(r); return `img/${path.basename(r)}`; });
  const id = `curso-claude-code-guia-${nn(v.n)}`;
  const tmp = path.join(AQUI, '.tmp', `epub-${nn(v.n)}`); fs.rmSync(tmp, { recursive: true, force: true });
  for (const d of ['META-INF', 'OEBPS']) fs.mkdirSync(path.join(tmp, d), { recursive: true });
  const w = (p, t) => fs.writeFileSync(path.join(tmp, p), t);
  w('mimetype', 'application/epub+zip');
  w('META-INF/container.xml', `<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>`);
  w('OEBPS/estilo.css', CSS_LIBRO.replace(/Figtree,/, ''));
  if (imagenes.length) fs.mkdirSync(path.join(tmp, 'OEBPS', 'img'), { recursive: true });
  for (const r of imagenes) fs.copyFileSync(rutaImg(r), path.join(tmp, 'OEBPS', 'img', path.basename(r)));
  const xhtml = (t, b) => `<?xml version="1.0" encoding="utf-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="es" xml:lang="es"><head><meta charset="utf-8"/><title>${esc(t)}</title><link rel="stylesheet" type="text/css" href="estilo.css"/></head><body>${b}</body></html>`;
  w('OEBPS/guia.xhtml', xhtml(titulo, cuerpo.replace(/<(hr|br)>/g, '<$1/>')));
  w('OEBPS/nav.xhtml', xhtml('Contenido', `<nav epub:type="toc" id="toc"><h1>Contenido</h1><ol><li><a href="guia.xhtml">${esc(titulo)}</a></li></ol></nav>`));
  w('OEBPS/content.opf', `<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">${id}</dc:identifier><dc:title>${esc(titulo)}</dc:title><dc:creator>Curso Claude en casa</dc:creator><dc:language>es</dc:language><meta property="dcterms:modified">${new Date().toISOString().replace(/\.\d+Z$/, 'Z')}</meta></metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="guia" href="guia.xhtml" media-type="application/xhtml+xml"/><item id="css" href="estilo.css" media-type="text/css"/>${imagenes.map((r, k) => `<item id="img${k}" href="img/${path.basename(r)}" media-type="${MIME[path.extname(r)] || 'image/png'}"/>`).join('')}</manifest><spine><itemref idref="guia"/></spine></package>`);
  const salida = path.join(SITIO, 'descargas', `guia-${nn(v.n)}.epub`); fs.rmSync(salida, { force: true });
  execFileSync('zip', ['-X0q', salida, 'mimetype'], { cwd: tmp });
  execFileSync('zip', ['-Xrq9', salida, 'META-INF', 'OEBPS'], { cwd: tmp });
}

// ---------- todo ----------
const mods = leerLista();
// no se borra sitio/video: las páginas se sobrescriben una por una, así el sitio nunca da 404 mientras se reconstruye
fs.mkdirSync(path.join(SITIO, 'descargas'), { recursive: true });
fs.mkdirSync(path.join(SITIO, 'videos'), { recursive: true });
fs.mkdirSync(path.join(SITIO, 'fuente'), { recursive: true });
for (const t of FUENTES) fs.copyFileSync(fuenteRuta(t), path.join(SITIO, 'fuente', `Figtree-${t}.ttf`));
fs.writeFileSync(path.join(SITIO, 'estilo.css'), fuenteCss + CSS_BASE);
fs.writeFileSync(path.join(SITIO, 'index.html'), portada(mods));
let hechos = 0;
for (const m of mods) for (const v of m.videos) {
  const dir = path.join(SITIO, 'video', nn(v.n)); fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'index.html'), paginaVideo(v, mods));
  const e = estado(v);
  if (e.guia) { construirPdf(v); construirEpub(v); hechos++; }
  { const t = path.join(AQUI, 'comandos', `${nn(v.n)}.txt`); if (fs.existsSync(t)) fs.copyFileSync(t, path.join(SITIO, 'descargas', `comandos-${nn(v.n)}.txt`)); }
  const mp4 = path.join(AQUI, 'media', `${nn(v.n)}.mp4`);
  if (e.video) { fs.copyFileSync(mp4, path.join(SITIO, 'videos', `${nn(v.n)}.mp4`)); execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', '1.2', '-i', mp4, '-frames:v', '1', '-vf', 'scale=1280:-1', '-q:v', '3', path.join(SITIO, 'videos', `${nn(v.n)}.jpg`)]); }
}
fs.rmSync(path.join(AQUI, '.tmp'), { recursive: true, force: true });
console.log(`Sitio listo en ${SITIO}: ${mods.reduce((a, m) => a + m.videos.length, 0)} clases, ${hechos} con guía en PDF y EPUB.`);
