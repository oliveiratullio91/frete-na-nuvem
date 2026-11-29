// Tarifas fictícias. Não cria pedidos nem armazena dados.
const TARIFAS = {
  nordeste: { nome: 'Nordeste', base: 1200, dias: 4 },
  sudeste: { nome: 'Sudeste', base: 1800, dias: 6 },
  sul: { nome: 'Sul', base: 2400, dias: 8 },
  centrooeste: { nome: 'Centro-Oeste', base: 2200, dias: 7 },
  norte: { nome: 'Norte', base: 2800, dias: 9 }
};
const REGIOES_UF = Object.fromEntries([
  ['nordeste', 'AL BA CE MA PB PE PI RN SE'], ['sudeste', 'ES MG RJ SP'],
  ['sul', 'PR RS SC'], ['centrooeste', 'DF GO MS MT'], ['norte', 'AC AM AP PA RO RR TO']
].flatMap(([regiao, ufs]) => ufs.split(' ').map(uf => [uf, regiao])));
const json = (body, status = 200, extra = {}) => Response.json(body, {
  status, headers: { 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', ...extra }
});
export default {
  async fetch(request) {
    const url = new URL(request.url);
    const midia = Object.hasOwn(MIDIA_ENTREGA, url.pathname) ? MIDIA_ENTREGA[url.pathname] : undefined;
    if (midia && (request.method === 'GET' || request.method === 'HEAD')) {
      const headers = { 'content-type': midia.type, 'cache-control': url.searchParams.has('v') ? 'public, max-age=31536000, immutable' : 'public, max-age=3600', 'x-content-type-options': 'nosniff' };
      if (request.method === 'HEAD') return new Response(null, { headers });
      const decoded = atob(midia.base64), bytes = new Uint8Array(decoded.length);
      for (let i=0;i<decoded.length;i++) bytes[i] = decoded.charCodeAt(i);
      return new Response(bytes, { headers });
    }
    if (url.pathname === '/' && request.method === 'GET') return new Response(PAGINA, {
      headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' }
    });
    if (url.pathname !== '/api/frete') return json({ ok: false, erro: 'Rota não encontrada.' }, 404);
    if (request.method !== 'POST') return json({ ok: false, erro: 'Use POST com JSON.' }, 405, { allow: 'POST' });
    const execucao = { id: crypto.randomUUID(), horarioUTC: new Date().toISOString(),
      plataforma: 'Cloudflare Workers', metodo: request.method };
    const consultaCEP = { servico: 'ViaCEP', realizada: false };
    function responder(body, status) {
      console.log(JSON.stringify({ evento: 'cotacao_frete', id: execucao.id, status, ...body }));
      return json({ ...body, consultaCEP, execucao }, status, { 'x-execution-id': execucao.id });
    }
    if (!(request.headers.get('content-type') || '').toLowerCase().startsWith('application/json'))
      return responder({ ok: false, erros: ['Envie application/json.'] }, 415);
    let dados;
    try {
      const texto = await request.text();
      if (texto.length > 2048) return responder({ ok: false, erros: ['Pedido muito grande.'] }, 413);
      dados = JSON.parse(texto);
    } catch { return responder({ ok: false, erros: ['Envie um JSON válido.'] }, 400); }
    if (!dados || typeof dados !== 'object' || Array.isArray(dados))
      return responder({ ok: false, erros: ['Informe cep, pesoKg e valorPedido.'] }, 422);
    const erros = [];
    if (typeof dados.cep !== 'string' || !/^\d{5}-?\d{3}$/.test(dados.cep.trim())) erros.push('Informe um CEP válido com 8 dígitos.');
    if (typeof dados.pesoKg !== 'number' || !Number.isFinite(dados.pesoKg) || dados.pesoKg <= 0 || dados.pesoKg > 30) erros.push('O peso deve ser maior que zero e de até 30 kg.');
    if (typeof dados.valorPedido !== 'number' || !Number.isFinite(dados.valorPedido) || dados.valorPedido <= 0 || dados.valorPedido > 10000) erros.push('O pedido deve ser maior que zero e de até R$ 10.000.');
    if (erros.length) return responder({ ok: false, erros }, 422);
    const cep = dados.cep.trim().replace('-', '');
    let local;
    try {
      consultaCEP.realizada = true;
      const resposta = await fetch('https://viacep.com.br/ws/' + cep + '/json/', {
        headers: { accept: 'application/json' }, signal: AbortSignal.timeout(8000)
      });
      if (!resposta.ok) throw new Error('ViaCEP indisponível');
      local = await resposta.json();
      if (local.erro) return responder({ ok: false, erros: ['CEP não encontrado no ViaCEP. Confira os 8 dígitos.'] }, 404);
      if (!local.localidade || !Object.hasOwn(REGIOES_UF, local.uf)) throw new Error('Resposta de CEP incompleta');
    } catch {
      return responder({ ok: false, erros: ['Não foi possível consultar o ViaCEP agora. Tente novamente em alguns instantes.'] }, 502);
    }
    const regiao = REGIOES_UF[local.uf];
    const endereco = { cep: cep.slice(0, 5) + '-' + cep.slice(5), cidade: local.localidade,
      uf: local.uf, regiao: TARIFAS[regiao].nome, logradouro: local.logradouro || '', bairro: local.bairro || '' };
    // Regra de negócio executada no Worker. Dinheiro calculado em centavos.
    const tarifa = TARIFAS[regiao];
    const pedidoCentavos = Math.round(dados.valorPedido * 100);
    const pesoCobradoKg = Math.ceil(dados.pesoKg);
    const freteCentavos = tarifa.base + pesoCobradoKg * 300;
    const gratis = pedidoCentavos >= 20000;
    const finalCentavos = gratis ? 0 : freteCentavos;
    return responder({ ok: true, entrada: dados, endereco, resultado: {
      destino: tarifa.nome, pesoCobradoKg, freteBase: tarifa.base / 100,
      adicionalPeso: pesoCobradoKg * 3, freteSemDesconto: freteCentavos / 100,
      desconto: gratis ? freteCentavos / 100 : 0, freteFinal: finalCentavos / 100,
      totalComFrete: (pedidoCentavos + finalCentavos) / 100, prazoDiasUteis: tarifa.dias,
      regra: gratis ? 'Frete grátis: pedido de pelo menos R$ 200,00.' : 'Base da região + R$ 3,00 por kg iniciado.',
      aviso: 'Tarifas e prazos fictícios para demonstração acadêmica.'
    }}, 200);
  }
};

