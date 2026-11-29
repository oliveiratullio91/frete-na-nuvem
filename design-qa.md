# Verificação visual — Rota Solar

**final result: passed**

## Referência e implementação

- Referência escolhida explicitamente pelo usuário: `output/propostas-layout/proposta-09.png` (cópia de `exec-ff8122dd-0539-49f9-88eb-a85283841028.png`), 1487 × 1058 px.
- Implementação: `http://127.0.0.1:8790/`, gerada pelo mesmo `worker.mjs` aplicado ao Workers Playground.
- Captura final desktop: `output/rota-solar/implementacao-desktop-v2.png`, 1487 × 1058 px.
- Viewport desktop de comparação: 1487 × 1058 CSS px, captura pela API de screenshot do navegador, sem moldura. Sem esticar a imagem da referência.
- Estado: CEP público 01001-000, pacote de 2 kg, pedido R$ 120,00; resposta real HTTP 200, Praça da Sé / Sé / São Paulo-SP, frete R$ 24,00 e total R$ 144,00.
- Comparação conjunta completa: `output/rota-solar/comparacao-v2.jpg`.
- Comparação conjunta da região de endereço e frete: `output/rota-solar/comparacao-painel-v2.jpg`. Necessária para ler rótulos, números, ícones e espaçamentos em escala maior.
- Captura responsiva: `output/rota-solar/implementacao-mobile.png`; área útil de 375 CSS px, largura do conteúdo também 375 px, sem transbordamento horizontal.

## Histórico de comparação e correções

### Primeira passagem — bloqueada

Evidência conjunta: `output/rota-solar/comparacao-v1.jpg`. A captura nativa inicial tinha 1472 × 1048 px; a comparação final foi refeita com a API de screenshot para ter as mesmas dimensões da referência.

- [P2] O parágrafo quebrava em três linhas e empurrava o formulário cerca de 46 px para baixo. Corrigidos largura do texto, tamanho, entrelinha e margem superior do formulário.
- [P2] O título estava menor que o alvo. Corrigidos tamanhos das duas linhas e entrelinha.
- [P2] O espaço depois do primeiro campo deixava a coluna do formulário alta demais. Reduzido o intervalo e ajustado o preenchimento inferior.
- [P2] As proporções das colunas e a posição do painel diferiam. Ajustadas a margem direita, a largura relativa das colunas, a posição vertical e a altura mínima do resumo.

### Segunda passagem — aprovada

Evidências pós-correção: `comparacao-v2.jpg`, `comparacao-painel-v2.jpg` e captura mobile. A composição tem o formulário e o painel alinhados na base, o título em duas linhas, os três campos numerados, o avião e fita no fundo e o mesmo conteúdo da referência. Não restam achados P0/P1/P2 acionáveis.

## Superfícies obrigatórias

- **Tipografia:** Inter variável incorporada, pesos de 400 a 800, hierarquia e quebras conferidas. Campos e resultados são texto HTML real, com rótulos associados. Há pequenas diferenças de desenho/antialiasing em relação à tipografia rasterizada da imagem gerada.
- **Espaçamento e layout:** comparados margens, colunas, intervalos, altura dos controles, posição do resumo e alinhamento inferior. No celular, o resumo passa para baixo do formulário e os controles continuam acessíveis.
- **Cores:** marinho, amarelo, creme, campos claros e azul dos textos secundários reproduzem a direção escolhida, com foco visível e contraste de leitura.
- **Imagem e assets:** fundo individual gerado a partir da referência, sem textos nem UI embutidos, incorporado em WebP. Avião, fita, luz e enquadramento conferidos. Ícones reais da biblioteca Bootstrap Icons; nenhuma ilustração aproximada em CSS ou SVG artesanal. Fonte e ícones com licenças em `assets/`.
- **Texto/conteúdo:** título, rótulos, máscara do CEP, endereço completo, frete simulado, composição, total e aviso de prazo fictício conferidos. As informações do endereço e frete vêm da resposta da função. A seção técnica permanece abaixo da composição principal.

## Interações e execução

- Consulta de abertura usa uma requisição verdadeira do CEP público de exemplo; não há resposta de sucesso fixa no HTML.
- Máscara aceita digitação sem hífen e mantém `00000-000`.
- Alteração dos dados limpa o resultado anterior.
- Campo monetário aceita vírgula e normaliza centavos. Verificado com CEP 20040-002 e pedido R$ 120,50: Rio de Janeiro/RJ, frete R$ 24,00 e total R$ 144,50.
- Cloudflare real: pedido comum HTTP 200; frete grátis HTTP 200 e R$ 0,00; CEP inexistente HTTP 404, sem reaproveitar o endereço anterior.
- Estados de carregamento, sucesso, erro, campos desabilitados durante a consulta e região de status acessível conferidos.
- Console da página local: nenhum erro de JavaScript retornado pela ferramenta do navegador.
- Testes locais `testar-worker.mjs` aprovados. Esses testes substituem o serviço externo; as consultas observadas na Cloudflare são verificadas separadamente em `output/rota-solar/testes-verificados.json`.

## Acabamento P3

- Pequenas diferenças de antialiasing, brilho do botão e microtextura da imagem de fundo permanecem entre um mock raster gerado e controles HTML renderizados. Não alteram a composição ou o uso.
- O avião foi gerado isoladamente a partir do original; sua iluminação e dobra podem variar minimamente. O fundo não é uma captura da UI usada como página.

## Checklist

- [x] Referência selecionada e inspecionada.
- [x] Asset de fundo individual colocado na página.
- [x] Capturas comparadas juntas, com detalhe do painel.
- [x] Correções P2 verificadas novamente.
- [x] Formulário e retorno testados no navegador.
- [x] Layout mobile sem transbordamento.
- [x] Worker aplicado e testado na Cloudflare.

## Ajuste posterior: CEP como placeholder (21/10/2026)

- O CEP inicial foi retirado. O campo começa vazio e mostra `00000-000` como placeholder.
- A consulta automática inicial foi removida; a página fica em **Pronto para consultar** até o envio dos dados.
- Worker reconstruído e aplicado no Playground. A prévia da Cloudflare confirmou o campo sem valor, com placeholder visível e máscara preservada.
- Evidência: `demonstracao/capturas/frete-12-cep-placeholder.png`.

## Ajuste posterior: peso e pedido como placeholders (21/10/2026)

- Peso e pedido também começam vazios, com os exemplos `2` e `120,00` como placeholders. Os atributos `required` e os limites de preenchimento foram mantidos.
- Worker reconstruído e aplicado no Playground. A prévia confirmou os três campos sem valor e os exemplos visíveis.
- Evidência: `demonstracao/capturas/frete-13-todos-campos-placeholder.png`.

## Testes reais com outros CEPs (21/10/2026)

Sete consultas pelo formulário do Playground, com execução real do Worker e do ViaCEP. Os cinco CEPs válidos retornaram logradouro, bairro, cidade, UF e região; os valores do painel conferiram com a resposta JSON e os cálculos esperados.

| CEP | Destino | Peso | Pedido | Frete | Total |
| --- | --- | --- | --- | --- | --- |
| 60165-081 | Fortaleza / CE | 2 kg | R$ 120,00 | R$ 18,00 | R$ 138,00 |
| 30130-010 | Belo Horizonte / MG | 1,5 kg | R$ 199,99 | R$ 24,00 | R$ 223,99 |
| 80020-310 | Curitiba / PR | 2,1 kg | R$ 120,00 | R$ 33,00 | R$ 153,00 |
| 70040-010 | Brasília / DF | 3 kg | R$ 120,00 | R$ 31,00 | R$ 151,00 |
| 69005-070 | Manaus / AM | 0,5 kg | R$ 120,50 | R$ 31,00 | R$ 151,50 |

- Gratuidade: CEP 30130-010, 2 kg e pedido de R$ 200,00 -> frete R$ 0,00 e total R$ 200,00. Pedido de R$ 199,99 permaneceu com frete cobrado.
- CEP 99999-999 -> HTTP 404, mensagem de CEP não encontrado e painel de sucesso oculto.
- As seis consultas válidas retornaram HTTP 200. As sete execuções produziram identificadores distintos.
- Evidência completa: `output/rota-solar/testes-ceps-2026-10-21.json`. Capturas: `demonstracao/capturas/frete-14-teste-manaus.png`, `frete-15-teste-gratuidade.png` e `frete-16-teste-cep-inexistente.png`.
- Tarifas e prazos continuam fictícios, conforme as regras acadêmicas. Nenhuma alteração de código foi necessária.

final result: passed

## Ajuste responsivo publicado (22/10/2026)

- Página principal ajustada à altura e à largura da janela, com unidades dinâmicas de viewport e espaçamentos flexíveis.
- Computador: formulário e resultado visíveis lado a lado. Celular e telas baixas: abas Dados do pedido e Resultado, com mudança automática após consultar.
- Detalhes da execução disponíveis em diálogo com navegação entre Execução, JSON, Histórico e Regras. O JSON completo mantém rolagem própria, sem aumentar a página principal.
- Os campos começam vazios. Máscara, validação, carregamento, foco visível, edição do pedido e regras de frete foram preservados.
- Resoluções verificadas na publicação: 1920x1080, 1366x768, 1024x768, 768x1024, 390x844, 360x640, 320x568, 320x480, 844x390 e 667x375. Dez resoluções, dezesseis estados de dados/resultado, sem transbordamento da página ou dos painéis principais.
- Conferência adicional em 320x480 com Belo Horizonte/MG, Praça Sete de Setembro e frete grátis, sem corte ou rolagem do painel.
- Testes reais da publicação: São Paulo/SP, 2 kg, pedido R$ 120 -> frete R$ 24 e total R$ 144; Belo Horizonte/MG, pedido R$ 250 -> frete grátis e total R$ 250; CEP 99999999 -> HTTP 404. JSON e histórico também verificados na interface.
- HTML publicado idêntico ao build local, conferido por comparação integral e SHA-256.
- Evidências: output/rota-solar/testes-responsivos-publicacao-2026-10-22.json, responsivo-publicado-desktop.png e responsivo-publicado-mobile.png.
- Cópia da versão anterior preservada em output/rota-solar/antes-responsivo-2026-10-22/.

final result: passed

## Animação de entrega: referência escolhida e ajustes de movimento (22/10/2026)

- Referência visual exata: C:/Users/tassi/.codex/generated_images/01a16090-aa17-7c33-b98a-5f71eaabfe06/exec-03d27da7-6ce4-4f9c-841d-14e8e79afbb3.png (1254 x 1254 px).
- Implementação: output/rota-solar/animacao/desktop-local.png, painel-local.png e comparacao-painel.png. Viewport 1280 x 720 CSS px, densidade 1; painel capturado com aproximadamente 533 x 583 px. Comparação conjunta normalizada em duas áreas de 600 x 660 px, mantendo proporções. A diferença de proporção do cartão é intencional para preservar o layout responsivo existente.
- Estado: painel inicial antes da consulta, em ciclo após a primeira entrega. Comparação de conteúdo focada no painel inteiro; os detalhes de imagem e texto ficam legíveis nessa ampliação. A página completa também foi capturada para conferir sua integração com o formulário.
- Assets individuais gerados com ImageGen: cenário, caixa e marcador. Nenhuma ilustração foi substituída por desenhos CSS/SVG. GIF real de 800 x 334 px, montado com os assets raster.
- Movimento final solicitado: na primeira chegada a caixa desaparece e surge o marcador dourado pulando; depois a caixa repete sempre a ida. O marcador fica presente em todos os quadros dos ciclos seguintes.

### Achados, correções e nova conferência

- [P2, corrigido] A primeira codificação não distribuiu a duração por todos os quadros. Os delays passaram a ser explícitos por quadro; metadados finais confirmam 8.000 ms por sequência.
- [P2, corrigido conforme orientação posterior] O marcador desaparecia no reinício do ciclo. A abertura e a repetição foram separadas; todos os 92 quadros codificados da repetição agora contêm o marcador. Verificação de pixels dourados confirmou mínimo de 4.522 pixels na região do marcador em cada quadro.
- Nova comparação visual pós-correção: comparacao-painel.png mostra a caixa iniciando outra ida com o marcador dourado ainda no destino. Caixa, nuvens, pontilhado, relevo azul e marcador mantêm a linguagem visual escolhida.

### Superfícies de fidelidade

- Tipografia: Inter e hierarquia de título amarelo/corpo azul-claro preservadas. Quebra do texto varia com a largura, sem truncamento.
- Espaçamento/layout: ilustração acima da mensagem em telas comuns; ilustração ao lado em paisagem baixa. Rodapé informativo e controles continuam visíveis.
- Cores/tokens: painel #0e2946, título #ffd330 e paleta azul/branco/dourado preservados. Bordas do cenário suavizadas para integrar ao painel.
- Imagem: assets com transparência real e bordas limpas; GIF com paleta otimizada. Caixa e pino mantêm o estilo 3D da referência.
- Conteúdo: mensagem inicial, explicação e aviso de tarifas fictícias preservados. Incluído controle acessível Parar animação / Repetir animação.

### Verificações

- Dez resoluções (1920x1080, 1366x768, 1024x768, 768x1024, 390x844, 360x640, 320x568, 320x480, 844x390, 667x375), sem transbordamento do documento ou painel. Evidência: responsividade-local.json.
- Controle de parar/repetir verificado no navegador. Preferência do sistema por movimento reduzido usa ilustração estática; GIF não carrega automaticamente nesse modo. O modo reduzido foi conferido no fluxo de código; não foi alterada a preferência do sistema do usuário.
- Consulta real no navegador: CEP 01001000, 2 kg, pedido R$ 120 -> Praça da Sé, São Paulo/SP, frete R$ 24 e total R$ 144; animação ocultada e interrompida ao mostrar o resultado.
- Console do navegador sem erros/avisos na prévia. Testes existentes de HTML/JS e API passaram.
- Verificação do GIF confirma avanço da caixa apenas para a direita, desaparecimento antes do marcador, pulo do marcador e sua presença contínua em todos os quadros da repetição. Evidência: verificacao-gif.json.
- Backup: output/rota-solar/antes-animacao-2026-10-22/.

### Conferência da publicação

- Publicado no mesmo Worker: https://frete-na-nuvem.cloudflare-purchases.workers.dev/.
- HTML público idêntico ao build, SHA-256 ae09f19f94f1f2597473e50e2416ed9a3617f30a93e38766037d75e131c85c79. Os dois GIFs e o WebP estático retornaram HTTP 200, MIME correto e bytes idênticos aos assets locais. Evidência: verificacao-publicacao.json.
- As dez resoluções também passaram na página pública, com GIF carregado, sem transbordamento do documento ou painel. Evidência: responsividade-publicacao.json.
- Controle de parar/repetir e consulta real verificados novamente na página pública: São Paulo/SP, R$ 24 de frete e R$ 144 de total. Console sem erros/avisos.
- Capturas públicas: output/rota-solar/animacao/animacao-publicada-desktop.png e animacao-publicada-mobile.png. A aba pública foi mantida aberta, sem dados preenchidos; viewport temporário foi restaurado.

final result: passed

## Marcador visível desde a abertura, com pulos leves (22/10/2026)

- Ajuste solicitado: marcador dourado presente desde o início e pulando de leve durante todo o percurso da caixa.
- Retirada a sequência inicial que ocultava o marcador e a troca de GIF após oito segundos. A página usa diretamente o ciclo completo desde a abertura; o primeiro poster estático também contém o marcador.
- Pulos contínuos com amplitude de 8 px no asset de 800 x 334 px, menor no tamanho exibido. A caixa mantém o trajeto somente de ida, desaparece na chegada e reinicia na origem.
- Conferência do GIF: 92 quadros codificados, ciclo de 8.000 ms, repetição infinita, marcador presente em todos os quadros, inclusive no primeiro. Amostragem durante a viagem confirmou deslocamento leve do marcador (6 px no centro dos pixels dourados). Evidência atualizada: output/rota-solar/animacao/verificacao-gif.json.
- Fonte visual permanece a opção selecionada, com os mesmos assets e dimensões. Tipografia, espaçamento, cores, imagem e conteúdo permanecem iguais; apenas a presença inicial e a amplitude/frequência do movimento foram ajustadas.
- Navegador local em 1280x720 e 320x480: GIF carregado diretamente no estágio ciclo, sem transbordamento. Parar/repetir funcionam. Console sem avisos/erros. Captura: output/rota-solar/animacao/marcador-inicio-local.png.
- Testes existentes de HTML/JS e API passaram. Backup: output/rota-solar/antes-marcador-desde-inicio-2026-10-22/.

final result: passed

### Conferência da publicação — marcador visível desde o início
- Publicação na Cloudflare conferida: HTML e arquivos de animação idênticos aos gerados localmente. Evidência: `output/rota-solar/animacao/verificacao-publicacao.json`.
- GIF ativo: `entrega-ciclo.gif?v=379507944ce2`, SHA256 `379507944ce2890fe5340feb0da5d4f39ac44c7ab5e5971b8f705ba2d03f9400`.
- Página pública recarregada em 1280 × 720: animação no estágio `ciclo`, imagem carregada e nenhuma rolagem excedente na página ou no painel.
- Prévia registrada: `output/rota-solar/animacao/marcador-inicio-publicado.png`.
- Tamanho de teste restaurado ao padrão e página pública mantida aberta.
- Resultado final: aprovado.

## Teste da animação publicada em telas de celular (22/10/2026)

- Teste feito na URL pública usando tamanhos de viewport emulados no navegador, sem aparelho físico: 320x480, 360x520, 360x640, 390x844, 430x932, 667x375, 844x390 e 932x430.
- Oito tamanhos e 23 estados de interface aprovados. Formulário, animação, endereço/frete e CEP inexistente sem transbordamento horizontal/vertical da página ou dos painéis principais; elementos visíveis dentro da tela. As abas Dados do pedido e Resultado mantêm o fluxo compacto no celular.
- GIF carregado e enquadrado integralmente com object-fit contain; controles de parar/repetir funcionando. Conferência visual em 390x844, 320x480 e 667x375. Verificação do asset publicado e dos 92 quadros: marcador dourado visível desde o primeiro quadro e durante todo o ciclo, salto suave, caixa avançando somente na ida, sumindo e repetindo após a chegada.
- Consultas reais: CEP 30130-010, 2 kg, pedido R$ 120 -> frete R$ 24 e total R$ 144; pedido R$ 250 -> frete grátis e total R$ 250. CEP 99999-999 -> HTTP 404 e mensagem adequada. Resultado de endereço longo/frete grátis também conferido em 320x480 e nas telas deitadas.
- Console sem erros ou avisos. Nenhuma correção de código necessária. Tamanho do navegador restaurado e campos de teste limpos ao final.
- Evidências: output/rota-solar/animacao/teste-mobile-final.json, mobile-marcador-390x844.png, mobile-marcador-320x480.png, mobile-marcador-667x375.png e mobile-resultado-390x844.png.

final result: passed
