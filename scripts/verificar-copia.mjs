import { readFile, stat } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = fileURLToPath(new URL('../', import.meta.url));
const manifest = JSON.parse(await readFile(new URL('../MANIFESTO_SHA256.json', import.meta.url), 'utf8'));
const failures = [];
for (const item of manifest.arquivos) {
  const path = resolve(root, item.caminho);
  if (!path.startsWith(root.endsWith(sep) ? root : root + sep)) throw new Error('Caminho fora da pasta do projeto.');
  try {
    const size = (await stat(path)).size;
    const hash = createHash('sha256').update(await readFile(path)).digest('hex');
    if (size !== item.bytes || hash !== item.sha256) failures.push(item.caminho);
  } catch { failures.push(item.caminho); }
}
if (failures.length) {
  console.error('Arquivos ausentes ou alterados:', failures);
  process.exitCode = 1;
} else console.log(`Cópia íntegra: ${manifest.arquivos.length} arquivos conferidos por SHA-256.`);
