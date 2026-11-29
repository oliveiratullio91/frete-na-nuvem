import sharp from './biblioteca-imagens.mjs';
import { fileURLToPath } from 'node:url';
const root = new URL('../',import.meta.url);
const source=fileURLToPath(new URL('assets/referencia-entrega.png',root));
const panel=fileURLToPath(new URL('output/rota-solar/animacao/painel-local.png',root));
const left=await sharp(source).resize({width:600,height:660,fit:'contain',background:'#fcfbf6'}).png().toBuffer();
const right=await sharp(panel).resize({width:600,height:660,fit:'contain',background:'#fcfbf6'}).png().toBuffer();
await sharp({create:{width:1220,height:680,channels:3,background:'#fcfbf6'}}).composite([{input:left,left:0,top:10},{input:right,left:620,top:10}]).png().toFile(fileURLToPath(new URL('output/rota-solar/animacao/comparacao-painel.png',root)));
