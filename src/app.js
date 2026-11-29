const el = id => document.getElementById(id);
const moeda = valor => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(valor);
const decimal = valor => new Intl.NumberFormat('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(valor);
const historico = [];
let ocupado = false;
const compacta = window.matchMedia('(max-width:760px), (max-height:480px)');
function mostrarVista(vista) {
  document.querySelector('.page').dataset.view = vista;
  el('ver-dados').setAttribute('aria-pressed', String(vista === 'dados'));
  el('ver-resultado').setAttribute('aria-pressed', String(vista === 'resultado'));
  atualizarAnimacaoEntrega();
}
function mostrarDetalhe(nome) {
  document.querySelectorAll('[data-detail-panel]').forEach(painel => painel.classList.toggle('hidden', painel.dataset.detailPanel !== nome));
  document.querySelectorAll('[data-detail]').forEach(botao => botao.setAttribute('aria-pressed', String(botao.dataset.detail === nome)));
}
el('ver-dados').addEventListener('click', () => mostrarVista('dados'));
el('ver-resultado').addEventListener('click', () => mostrarVista('resultado'));
el('editar-pedido').addEventListener('click', () => { mostrarVista('dados'); el('cep').focus({ preventScroll: true }); });
el('abrir-execucao').addEventListener('click', () => { mostrarDetalhe('resumo'); el('execucao').showModal(); });
el('fechar-execucao').addEventListener('click', () => el('execucao').close());
document.querySelectorAll('[data-detail]').forEach(botao => botao.addEventListener('click', () => mostrarDetalhe(botao.dataset.detail)));

function formatarCEP(valor) {
  const numeros = valor.replace(/\D/g, '').slice(0, 8);
  return numeros.length > 5 ? numeros.slice(0, 5) + '-' + numeros.slice(5) : numeros;
}
function valorDoPedido() {
  let texto = el('valor').value.trim().replace(/\s/g, '');
  if (texto.includes(',')) texto = texto.replace(/\./g, '').replace(',', '.');
  else if (/^\d{1,3}(\.\d{3})+$/.test(texto)) texto = texto.replace(/\./g, '');
  return /^\d+(\.\d{1,2})?$/.test(texto) ? Number(texto) : NaN;
}
function validarCEP() {
  const campo = el('cep');
  campo.setCustomValidity(campo.value && !/^\d{5}-\d{3}$/.test(campo.value) ? 'Informe os 8 números do CEP, no formato 00000-000.' : '');
  campo.removeAttribute('aria-invalid');
}
function validarPedido() {
  const valor = valorDoPedido();
  el('valor').setCustomValidity(Number.isFinite(valor) && valor > 0 && valor <= 10000 ? '' : 'Informe um valor maior que zero e de até R$ 10.000,00.');
  el('valor').removeAttribute('aria-invalid');
}
function dados() { return { cep: el('cep').value, pesoKg: Number(el('peso').value), valorPedido: valorDoPedido() }; }
function estado(texto, tipo = '') { el('estado').textContent = texto; el('estado').dataset.kind = tipo; }
function bloquear(sim) {
  ocupado = sim;
  document.querySelectorAll('.action, #pedido input').forEach(item => item.disabled = sim);
  el('painel').setAttribute('aria-busy', String(sim));
  el('calcular').firstElementChild.textContent = sim ? 'Consultando na nuvem…' : 'Consultar CEP e calcular';
}
function limparResultado(mensagem) {
  el('sucesso').classList.add('hidden');
  el('erro').classList.add('hidden');
  el('vazio').classList.remove('hidden');
  el('vazio').querySelector('h2').textContent = ocupado ? 'Consultando na nuvem…' : 'Seu resultado aparece aqui';
  el('vazio').querySelector('p').textContent = mensagem;
  for (const id of ['execid', 'horario', 'http', 'tempo']) el(id).textContent = '—';
  el('enviado').textContent = 'Aguardando uma nova requisição.';
  el('recebido').textContent = 'Aguardando uma nova resposta.';
  atualizarAnimacaoEntrega();
}
async function chamar(entrada) {
  const inicio = performance.now();
  const resposta = await fetch('/api/frete', {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify(entrada), cache: 'no-store', signal: AbortSignal.timeout(15000)
  });
  let body;
  try { body = await resposta.json(); }
  catch { throw new Error('O serviço não devolveu uma resposta válida. Tente novamente.'); }
  if (!body.execucao || !body.execucao.id) throw new Error('Resposta sem identificador do Worker.');
  return { body, status: resposta.status, ms: Math.round(performance.now() - inicio), entrada };
}
function registrar(resposta) {
  const b = resposta.body;
  el('execid').textContent = b.execucao.id;
  el('horario').textContent = b.execucao.horarioUTC;
  el('http').textContent = 'HTTP ' + resposta.status + ' · application/json';
  el('tempo').textContent = resposta.ms + ' ms';
  el('enviado').textContent = 'POST /api/frete\nContent-Type: application/json\n\n' + JSON.stringify(resposta.entrada, null, 2);
  el('recebido').textContent = JSON.stringify(b, null, 2);
  historico.unshift(resposta); historico.splice(8);
  el('historico').replaceChildren();
  for (const item of historico) {
    const row = document.createElement('div'); row.className = 'history-row';
    const left = document.createElement('div');
    left.textContent = 'CEP ' + formatarCEP(item.entrada.cep) + ' · ' + item.entrada.pesoKg + ' kg · pedido ' + moeda(item.entrada.valorPedido);
    const id = document.createElement('small'); id.textContent = item.body.execucao.id; left.appendChild(id);
    const right = document.createElement('div'); right.className = 'http';
    right.textContent = 'HTTP ' + item.status + ' · ' + (item.body.ok ? moeda(item.body.resultado.freteFinal) : 'Consulta recusada');
    row.append(left, right); el('historico').appendChild(row);
  }
}
function exibir(resposta) {
  const b = resposta.body;
  el('vazio').classList.add('hidden');
  el('sucesso').classList.toggle('hidden', !b.ok);
  el('erro').classList.toggle('hidden', b.ok);
  atualizarAnimacaoEntrega();
  if (b.ok) {
    const local = b.endereco, frete = b.resultado;
    el('logradouro').textContent = local.logradouro || 'Não informado para este CEP';
    el('bairro').textContent = local.bairro || 'Não informado para este CEP';
    el('cep-resultado').textContent = local.cep;
    el('cidade-uf').textContent = local.cidade + ' / ' + local.uf;
    el('regiao').textContent = local.regiao;
    el('endereco-nota').classList.toggle('hidden', Boolean(local.logradouro && local.bairro));
    el('preco').textContent = moeda(frete.freteFinal);
    el('conta').textContent = 'Base ' + moeda(frete.freteBase) + ' + peso ' + moeda(frete.adicionalPeso) + (frete.desconto ? ' − desconto ' + moeda(frete.desconto) : '');
    el('total').textContent = moeda(frete.totalComFrete);
    el('prazo').textContent = 'Prazo fictício: ' + frete.prazoDiasUteis + ' dias úteis';
    el('gratuidade').classList.toggle('hidden', !frete.desconto);
  } else {
    el('erro-titulo').textContent = resposta.status === 404 ? 'CEP não encontrado' : resposta.status === 502 ? 'Consulta indisponível' : 'Confira os dados';
    el('erro-texto').textContent = (b.erros || [b.erro || 'Tente novamente.']).join(' ');
  }
  registrar(resposta);
}
async function executar(entrada, acompanhar = true) {
  if (ocupado) return;
  bloquear(true);
  limparResultado('Buscando o endereço no ViaCEP e calculando o frete na Cloudflare.');
  estado('Consultando CEP e calculando na Cloudflare…', 'loading');
  if (acompanhar && compacta.matches) {
    document.activeElement?.blur();
    mostrarVista('resultado');
  }
  try {
    const resposta = await chamar(entrada); exibir(resposta);
    estado('Resposta recebida da Cloudflare · HTTP ' + resposta.status, resposta.body.ok ? 'ok' : 'error');
  } catch (erro) {
    limparResultado('Confira a conexão e clique novamente em “Consultar CEP e calcular”.');
    el('vazio').classList.add('hidden'); el('erro').classList.remove('hidden');
    el('erro-titulo').textContent = 'Não foi possível consultar';
    el('erro-texto').textContent = erro.name === 'TimeoutError' ? 'A consulta demorou mais que o esperado. Tente novamente.' : erro.message;
    atualizarAnimacaoEntrega();
    estado('Consulta não concluída. Tente novamente.', 'error');
  } finally { bloquear(false); }
}
function preencher(cep, peso, pedido) {
  el('cep').value = formatarCEP(cep); el('peso').value = peso; el('valor').value = decimal(pedido);
  validarCEP(); validarPedido();
}
el('cep').addEventListener('input', () => {
  const campo = el('cep'), posicao = campo.selectionStart ?? campo.value.length;
  const antes = campo.value.slice(0, posicao).replace(/\D/g, '').length;
  campo.value = formatarCEP(campo.value);
  const cursor = Math.min(campo.value.length, antes + (antes > 5 ? 1 : 0));
  campo.setSelectionRange(cursor, cursor); validarCEP();
});
el('valor').addEventListener('input', validarPedido);
el('valor').addEventListener('blur', () => { const valor = valorDoPedido(); if (Number.isFinite(valor)) el('valor').value = decimal(valor); });
document.querySelectorAll('#pedido input').forEach(campo => campo.addEventListener('invalid', () => campo.setAttribute('aria-invalid', 'true')));
el('pedido').addEventListener('input', () => {
  if (ocupado) return;
  limparResultado('Os dados foram alterados. Clique em “Consultar CEP e calcular” para atualizar.');
  estado('Dados alterados. Aguardando nova consulta.');
});
el('pedido').addEventListener('submit', evento => { evento.preventDefault(); executar(dados()); });
el('comum').addEventListener('click', () => { preencher('01001000', 2, 120); executar(dados()); });
el('gratis').addEventListener('click', () => { preencher('01001000', 2, 250); executar(dados()); });
el('invalido').addEventListener('click', () => { preencher('99999999', 2, 120); executar(dados()); });
el('lote').addEventListener('click', () => { if (el('pedido').reportValidity()) executar(dados()); });
// Um único GIF: marcador visível desde o início, pulos leves e caixa repetindo a ida.
const midiaEntrega = { ciclo: 'ENTREGA_CICLO', estatica: 'ENTREGA_ESTATICA' };
const movimentoReduzido = window.matchMedia('(prefers-reduced-motion: reduce)');
let entregaAtiva = false, entregaParada = false;
function encerrarAnimacaoEntrega() {
  entregaAtiva = false;
  const imagem = el('entrega-imagem');
  imagem.dataset.etapa = 'estatica';
  if (imagem.getAttribute('src') !== midiaEntrega.estatica) imagem.src = midiaEntrega.estatica;
}
function atualizarAnimacaoEntrega() {
  const visivel = !el('vazio').classList.contains('hidden') && !document.hidden &&
    (!compacta.matches || document.querySelector('.page').dataset.view === 'resultado');
  const botao = el('alternar-animacao');
  botao.classList.toggle('hidden', movimentoReduzido.matches);
  if (!visivel || movimentoReduzido.matches || entregaParada) { encerrarAnimacaoEntrega(); return; }
  if (entregaAtiva) return;
  entregaAtiva = true;
  const imagem = el('entrega-imagem');
  imagem.dataset.etapa = 'ciclo';
  imagem.onerror = () => { imagem.onerror = null; encerrarAnimacaoEntrega(); };
  imagem.src = midiaEntrega.ciclo;
}
el('alternar-animacao').addEventListener('click', () => {
  entregaParada = !entregaParada;
  el('alternar-animacao').textContent = entregaParada ? 'Repetir animação' : 'Parar animação';
  el('alternar-animacao').setAttribute('aria-label', entregaParada ? 'Repetir animação da entrega' : 'Parar animação da entrega');
  atualizarAnimacaoEntrega();
});
document.addEventListener('visibilitychange', atualizarAnimacaoEntrega);
compacta.addEventListener('change', atualizarAnimacaoEntrega);
movimentoReduzido.addEventListener('change', atualizarAnimacaoEntrega);
validarCEP(); validarPedido(); atualizarAnimacaoEntrega();
