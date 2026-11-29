import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFile, writeFile } from 'node:fs/promises';
import worker from '../worker.mjs';
const base='https://frete-na-nuvem.cloudflare-purchases.workers.dev';
const hash=buffer=>createHash('sha256').update(buffer).digest('hex');
const expected=await(await worker.fetch(new Request(base+'/'))).text();
const response=await fetch(base+'/',{cache:'no-store'});
assert.equal(response.status,200);
const published=await response.text();
assert(published===expected,'HTML público precisa corresponder ao build validado.');
const assets=[];
for(const name of ['entrega-ciclo.gif','entrega-estatica.webp']) {
  const expectedFile=await readFile(new URL('../assets/'+name,import.meta.url));
  const result=await fetch(base+'/assets/'+name,{cache:'no-store'});
  assert.equal(result.status,200);
  const body=Buffer.from(await result.arrayBuffer());
  assert.equal(hash(body),hash(expectedFile),'Asset publicado deve ser idêntico: '+name);
  assert.equal(result.headers.get('content-type'),name.endsWith('.gif')?'image/gif':'image/webp');
  assets.push({name,status:result.status,bytes:body.length,sha256:hash(body)});
}
const report={url:base+'/',htmlIdentical:true,htmlSha256:hash(published),assets,result:'passed'};
await writeFile(new URL('../output/rota-solar/animacao/verificacao-publicacao.json',import.meta.url),JSON.stringify(report,null,2));
console.log(JSON.stringify(report));
