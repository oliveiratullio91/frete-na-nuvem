import assert from 'node:assert/strict';
import vm from 'node:vm';
import worker from './worker.mjs';

// Testes locais: o serviço externo é substituído para validar erros sem
// depender da rede. A comprovação real fica nas capturas do Playground.
const realFetch = globalThis.fetch;
let consultas = 0;
globalThis.fetch = async url => {
  consultas++;
  if (url.includes('/99999999/')) return Response.json({ erro: true });
  return Response.json({ localidade: 'São Paulo', uf: 'SP', logradouro: 'Praça da Sé', bairro: 'Sé' });
};
const pedido = { cep: '01001000', pesoKg: 2, valorPedido: 120 };
const call = (data, method = 'POST', type = 'application/json') => worker.fetch(new Request('https://teste.example/api/frete', {
  method, headers: { 'content-type': type }, ...(method === 'POST' ? { body: typeof data === 'string' ? data : JSON.stringify(data) } : {})
}));
try {
  const html = await (await worker.fetch(new Request('https://teste.example/'))).text();
  new vm.Script(html.match(/<script>([\s\S]*?)<\/script>/)[1]);
  let r = await call(pedido), b = await r.json();
  assert.equal(r.status, 200); assert.equal(b.endereco.cidade, 'São Paulo');
  assert.equal(b.resultado.freteFinal, 24); assert.equal(b.resultado.totalComFrete, 144);
  assert.equal(b.consultaCEP.realizada, true);
  assert.equal(r.headers.get('x-execution-id'), b.execucao.id);
  assert.equal(b.endereco.logradouro, 'Praça da Sé'); assert.equal(b.endereco.bairro, 'Sé');
  b = await (await call({ ...pedido, cep: '01001-000' })).json();
  assert.equal(b.ok, true); assert.equal(b.endereco.cep, '01001-000');
  assert.equal(b.resultado.freteFinal, 24);
  const id = b.execucao.id;
  b = await (await call({ ...pedido, valorPedido: 250 })).json();
  assert.equal(b.resultado.freteFinal, 0); assert.equal(b.resultado.desconto, 24);
  assert.notEqual(b.execucao.id, id);
  r = await call({ ...pedido, cep: '99999999' }); assert.equal(r.status, 404);
  const antes = consultas;
  for (const invalid of [{ ...pedido, pesoKg: 0 }, { ...pedido, pesoKg: 31 }, { ...pedido, cep: '123' }, null, []])
    assert.equal((await call(invalid)).status, 422);
  assert.equal(consultas, antes);
  assert.equal((await call('{')).status, 400);
  assert.equal((await call(null, 'GET')).status, 405);
  assert.equal((await call('{}', 'POST', 'text/plain')).status, 415);
  globalThis.fetch = async () => { throw new Error('Rede indisponível'); };
  assert.equal((await call(pedido)).status, 502);
  console.log('PASSOU: HTML/JS, CEP, cálculo, gratuidade, identificadores, entradas inválidas e falha do ViaCEP.');
} finally { globalThis.fetch = realFetch; }
