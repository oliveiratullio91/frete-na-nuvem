import { readFile, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
const root = new URL('../', import.meta.url);
const read = path => readFile(new URL(path, root), 'utf8');
const data = async (path, mime) => 'data:' + mime + ';base64,' + (await readFile(new URL(path, root))).toString('base64');
const svg = async (name, color) => 'data:image/svg+xml;base64,' + Buffer.from((await read('assets/icons/' + name + '.svg')).replaceAll('currentColor', color)).toString('base64');
let css = await read('src/estilo.css');
css = css.replace('FUNDO_ROTA_SOLAR', await data('assets/rota-solar-background.webp', 'image/webp'))
  .replace('FONTE_INTER', await data('assets/Inter-latin.woff2', 'font/woff2'));
const media = {};
const replacements = {};
for (const [token, name, type] of [
  ['ENTREGA_CICLO', 'entrega-ciclo.gif', 'image/gif'],
  ['ENTREGA_ESTATICA', 'entrega-estatica.webp', 'image/webp']
]) {
  const buffer = await readFile(new URL('assets/' + name, root));
  const route = '/assets/' + name;
  const version = createHash('sha256').update(buffer).digest('hex').slice(0,12);
  media[route] = { type, base64: buffer.toString('base64') };
  replacements[token] = route + '?v=' + version;
}
let script = await read('src/app.js');
let sourceHtml = await read('src/pagina.html');
for (const [token, url] of Object.entries(replacements)) {
  script = script.replaceAll(token, url);
  sourceHtml = sourceHtml.replaceAll(token, url);
}
let html = sourceHtml.replace('/* ESTILO_INTEGRADO */', css)
  .replace('/* SCRIPT_INTEGRADO */', script)
  .replace('ICONE_SETA', await svg('arrow-right', '#0b2848'))
  .replace('ICONE_CHECK', await svg('check-lg', '#0b2848'))
  .replace('ICONE_INFO', await svg('info-circle', '#b7ccdf'));
const api = await read('src/worker-api.mjs');
await writeFile(new URL('worker.mjs', root), api + '\nconst PAGINA = ' + JSON.stringify(html) + ';\nconst MIDIA_ENTREGA = ' + JSON.stringify(media) + ';\n');
console.log('Worker atualizado: HTML, CSS, JavaScript, imagem, fonte e ícones integrados.');
