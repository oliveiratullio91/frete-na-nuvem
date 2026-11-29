// Monta os GIFs a partir de três assets raster gerados com ImageGen.
// Marcador sempre visível, com pulos leves contínuos; caixa repete somente a ida.
import sharp from './biblioteca-imagens.mjs';
import { mkdir, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
const root = new URL('../', import.meta.url);
const path = name => fileURLToPath(new URL('assets/' + name, root));
const W = 800, H = 334, delay = 80;
const base = await sharp(path('entrega-cenario.png')).resize(W, H).ensureAlpha().raw().toBuffer();
// Suaviza somente a junção do cenário com o painel, sem redesenhar o asset.
const navy = [14, 41, 70];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  const edge = Math.min(x / 46, (W - 1 - x) / 46, y / 24, (H - 1 - y) / 24, 1);
  const amount = Math.max(0, edge); const i = (y * W + x) * 4;
  for (let c = 0; c < 3; c++) base[i+c] = Math.round(navy[c] * (1-amount) + base[i+c] * amount);
}
const bg = await sharp(base, { raw: { width: W, height: H, channels: 4 } }).png().toBuffer();
const box = await sharp(path('entrega-caixa.png')).trim({ threshold: 20 }).resize({ width: 132, height: 132, fit: 'inside' }).png().toBuffer();
const boxSize = await sharp(box).metadata();
const pin = await sharp(path('entrega-destino.png')).trim({ threshold: 20 }).resize({ width: 78, height: 112, fit: 'inside' }).png().toBuffer();
const pinSize = await sharp(pin).metadata();
// Coordenadas do pontilhado observadas no cenário, normalizadas a 800 x 334.
const points = [[87,258],[123,259],[175,251],[229,231],[284,211],[339,197],[394,189],[449,192],[505,205],[560,224],[615,242],[664,253],[707,252]];
function route(t) {
  const s = t * (points.length-1), i = Math.min(points.length-2, Math.floor(s)), f = s-i;
  return [points[i][0] + (points[i+1][0]-points[i][0])*f, points[i][1] + (points[i+1][1]-points[i][1])*f];
}
async function frame({ t, opacity=1, bounce=0, pinVisible=false }) {
  const layers = [];
  if (t !== undefined && opacity > 0) {
    const [x,y] = route(t);
    let input = box;
    if (opacity < 1) {
      const { data, info } = await sharp(box).ensureAlpha().raw().toBuffer({ resolveWithObject:true });
      for (let i=3;i<data.length;i+=4) data[i]=Math.round(data[i]*opacity);
      input = await sharp(data,{raw:{width:info.width,height:info.height,channels:4}}).png().toBuffer();
    }
    layers.push({ input, left: Math.round(x-boxSize.width/2), top: Math.round(y-boxSize.height-5) });
  }
  if (pinVisible) layers.push({ input:pin, left:Math.round(707-pinSize.width/2), top:Math.round(252-pinSize.height-bounce) });
  return sharp(bg).composite(layers).raw().toBuffer();
}
async function gif(frames, name, loop) {
  await sharp(Buffer.concat(frames), { raw: { width:W, height:H*frames.length, channels:4, pageHeight:H } })
    .gif({ loop, delay:Array(frames.length).fill(delay), colours:128, dither:0.25, effort:7, interFrameMaxError:8 }).toFile(path(name));
}
const travel=[];
const gentleBounce = i => 8*Math.pow(Math.sin(Math.PI*i/20),2);
for(let i=0;i<55;i++) {
  travel.push(await frame({t:i/54,pinVisible:true,bounce:gentleBounce(i)}));
}
for(let i=1;i<=5;i++) {
  travel.push(await frame({t:1,opacity:1-i/5,pinVisible:true,bounce:gentleBounce(54+i)}));
}
const arrival=[];
for(let i=0;i<40;i++) arrival.push(await frame({pinVisible:true,bounce:gentleBounce(60+i)}));
await gif([...travel,...arrival],'entrega-ciclo.gif',0);
const still=await frame({pinVisible:true});
await sharp(still,{raw:{width:W,height:H,channels:4}}).webp({quality:86}).toFile(path('entrega-estatica.webp'));
const preview=new URL('output/rota-solar/animacao/',root);
await mkdir(preview,{recursive:true});
await sharp(travel[27],{raw:{width:W,height:H,channels:4}}).png().toFile(fileURLToPath(new URL('viagem-meio.png',preview)));
await sharp(arrival[10],{raw:{width:W,height:H,channels:4}}).png().toFile(fileURLToPath(new URL('chegada-pulo.png',preview)));
await writeFile(new URL('sequencia.json',preview),JSON.stringify({width:W,height:H,delay,travelMs:travel.length*delay,travelFrames:travel.length,arrivalFrames:arrival.length,cycleFrames:travel.length+arrival.length,cycleMs:(travel.length+arrival.length)*delay,cycleLoops:0,pinVisibleFromFirstFrame:true,continuousBouncePixels:8,route:points},null,2));
console.log('GIF: marcador visível desde o primeiro quadro, pulos leves contínuos, caixa repete a ida.');
