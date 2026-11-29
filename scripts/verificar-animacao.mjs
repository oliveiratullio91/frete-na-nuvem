import assert from 'node:assert/strict';
import sharp from './biblioteca-imagens.mjs';
import { fileURLToPath } from 'node:url';
import { writeFile } from 'node:fs/promises';
const input=fileURLToPath(new URL('../assets/entrega-ciclo.gif',import.meta.url));
const meta=await sharp(input,{animated:true}).metadata();
assert.equal(meta.width,800); assert.equal(meta.pageHeight,334);
// O encoder reúne frames idênticos; confira a duração em vez da contagem bruta.
assert(meta.pages>75); assert.equal(meta.loop,0);
assert.equal(meta.delay.reduce((a,b)=>a+b,0),8000);
async function gold(page, left=0, right=640) {
  const {data,info}=await sharp(input,{page,pages:1}).removeAlpha().raw().toBuffer({resolveWithObject:true});
  let n=0,x=0,y=0;
  for(let row=110;row<240;row++) for(let col=left;col<right;col++) {
    const i=(row*info.width+col)*info.channels;
    if(data[i]>180 && data[i+1]>105 && data[i+2]<100) {n++;x+=col;y+=row;}
  }
  return {page,pixels:n,x:n?Math.round(x/n):null,y:n?Math.round(y/n):null};
}
function pageAt(ms) { let elapsed=0; for(let p=0;p<meta.pages;p++){elapsed+=meta.delay[p]; if(ms<elapsed)return p;} return meta.pages-1; }
const trip=[]; for(const ms of [0,800,1600,2400,3200]) trip.push(await gold(pageAt(ms)));
for(let i=1;i<trip.length;i++) assert(trip[i].x>trip[i-1].x,'Caixa deve avançar somente para a direita.');
const gone=await gold(pageAt(4720));
assert.equal(gone.pixels,0,'Caixa deve desaparecer ao chegar.');
const pinFirst=await gold(0,670,748), pinUp=await gold(pageAt(800),670,748);
assert(pinFirst.pixels>2000,'Marcador deve estar visível desde o primeiro quadro.');
const jumpPixels=pinFirst.y-pinUp.y;
assert(jumpPixels>=5&&jumpPixels<=10,'Marcador deve pular de leve durante o percurso.');
let minimumPinPixels=Infinity;
for(let page=0;page<meta.pages;page++) {
  const n=(await gold(page,670,748)).pixels;
  minimumPinPixels=Math.min(minimumPinPixels,n);
  assert(n>2000,'Marcador precisa ficar visível em TODOS os frames do ciclo.');
}
const report={format:meta.format,dimensions:[meta.width,meta.pageHeight],cycleFrames:meta.pages,durationMs:8000,infiniteLoop:true,pinVisibleFromFirstFrame:true,continuousGentleJumpPixels:jumpPixels,trip,gone,pinFirst,pinUp,minimumPinPixels,result:'passed'};
await writeFile(new URL('../output/rota-solar/animacao/verificacao-gif.json',import.meta.url),JSON.stringify(report,null,2));
console.log(JSON.stringify(report));
