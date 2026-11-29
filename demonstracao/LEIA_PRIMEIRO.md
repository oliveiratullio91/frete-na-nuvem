# Frete na Nuvem: demonstração serverless com ViaCEP

Integrantes: **Tassiana Oliveira** e **Tullio Oliveira**. Todas as falas pertencem somente aos dois.

## Para abrir e usar

**Página publicada:** https://frete-na-nuvem.cloudflare-purchases.workers.dev/

Esse é o link público para compartilhar. Abra `ABRIR_PAGINA_PUBLICADA.url` para acessar diretamente. A página e a API de frete foram publicadas juntas no Cloudflare Worker `frete-na-nuvem`, em 21/10/2026. Não é necessário login para visitar.

Foram aprovados sete testes no endereço público: CEPs das cinco regiões, pedido de R$ 200 com frete grátis e CEP inexistente com HTTP 404. As respostas completas e a conferência dos valores estão em `../output/rota-solar/testes-publicacao-2026-10-21.json`.

### Alternativa: Playground

Abra ABRIR_PLAYGROUND.url ou copie LINK_PLAYGROUND.txt no Chrome ou Firefox desktop. Espere a prévia carregar. A miniaplicação mostra o formulário, o fluxo de execução e os resultados. Se precisar reconstruir, cole todo o ../worker.mjs no editor do Playground.

1. No campo **CEP de entrega**, digite os 8 números. A máscara coloca o hífen automaticamente, como `01001-000`. Também é possível colar o CEP com ou sem pontuação.
2. Informe o peso do pacote e o valor do pedido.
3. Clique em **Consultar CEP e calcular**.
4. No painel azul-marinho, confira **Endereço encontrado**: rua/logradouro, bairro, CEP, cidade/estado e região. Logo abaixo ficam o frete, a composição do cálculo e o total.
5. Abaixo do formulário, abra **Veja a execução serverless** para acessar os exemplos de teste, o identificador, o horário, o HTTP, o histórico e os dados enviados e recebidos.

Alguns CEPs não têm rua ou bairro informado pelo ViaCEP. Nesse caso, o campo mostra **Não informado para este CEP**, sem inventar dados. Cidade e estado continuam sendo usados para o cálculo. Ao alterar o formulário, o resultado anterior é retirado da tela até uma nova consulta.

A página usa o modelo amarelo e azul-marinho escolhido pelo grupo, com o avião de papel no fundo. O valor do pedido aceita centavos com vírgula, como `120,50`. Ao abrir a página, todos os campos começam vazios: CEP, peso e pedido mostram apenas os placeholders `00000-000`, `2` e `120,00`, respectivamente. A consulta acontece ao preencher os dados e clicar em **Consultar CEP e calcular**.

## Editar o visual

- `../src/pagina.html`: textos e estrutura da página.
- `../src/estilo.css`: cores, fontes, tamanhos e espaçamentos.
- `../src/app.js`: máscara, envio dos dados e apresentação da resposta.
- `../src/worker-api.mjs`: consulta ao ViaCEP e regra de frete.
- `../assets/`: fundo, fonte Inter e ícones Bootstrap com suas licenças.

Depois de editar, execute `node scripts/montar-worker.mjs` na pasta do projeto. Isso atualiza `worker.mjs`, reunindo a página e os recursos em um único arquivo para colar no Playground. Clique em **Go** e use o novo link completo. O comando `node scripts/preview.mjs` abre uma prévia local em `http://127.0.0.1:8790`.

- Pedido comum: CEP 01001000, 2 kg, pedido R$ 120 -> São Paulo/SP, frete R$ 24, HTTP 200.
- Frete grátis: CEP 01001000, 2 kg, pedido R$ 250 -> frete zero, HTTP 200.
- CEP inexistente: CEP 99999999 -> mensagem de CEP não encontrado, HTTP 404.

O Worker consulta o ViaCEP de verdade. As tarifas e os prazos de frete são fictícios e nenhum pedido ou pagamento é realizado. O navegador não calcula o frete: ele envia os dados para o Worker e exibe a resposta.

## O que usar na apresentação

O fluxo principal acompanha os 12 slides e abre a página publicada no **slide 9**. Tassiana opera o computador durante toda a demonstração; os dois dividem as explicações. O plano de ensaio é de aproximadamente 11min15s, incluindo 3 minutos de demonstração ao vivo. Usem `../ROTEIRO.md` para a ordem completa.

- ROTEIRO_TASSIANA.md: falas de Tassiana nos slides 1 a 4, 8 e 10, com abertura do link e ações no slide 9.
- ROTEIRO_TULLIO.md: falas de Tullio nos slides 5 a 7, 11 e 12, além de frete grátis, JSON e retorno no slide 9.
- ../output/pdf/Roteiro_Gravacao_Tassiana.pdf: roteiro individual atualizado da apresentação, com 5 páginas.
- ../output/pdf/Roteiro_Gravacao_Tullio.pdf: roteiro individual atualizado da apresentação, com 5 páginas.
- ../output/pdf/Computacao_Serverless_Atualizada.pdf: apresentação atualizada, com link clicável no slide 9.

No slide 9, cliquem em **Abrir Frete na Nuvem**. Ao concluir os testes, voltem à aba da apresentação e avancem para o slide 10. Os PDFs individuais distinguem as falas das instruções de tela.

### Vídeo e materiais de reserva

- video/DEMONSTRACAO_SERVERLESS_SEM_AUDIO.mp4: vídeo base de 3 minutos, sem áudio, com capturas reais e explicações; é uma montagem de telas, não uma gravação contínua.
- ROTEIRO_NARRACAO.md: falas e intervalos somente do vídeo de reserva. O encerramento menciona a página publicada e o link do slide 9.
- ../output/pdf/anteriores-narracao-3min/: cópias dos PDFs individuais anteriores, que eram destinados apenas à gravação do vídeo.
- video/LEGENDAS_NARRACAO.srt: texto da narração em legendas opcionais.
- capturas/frete-*.png: evidências do projeto atual.
- RESPOSTA_REAL_CEP.json: JSON obtido na execução real da Cloudflare.
- TESTES_VERIFICADOS.json: resultados e identificadores observados.
- ../testar-worker.mjs: testes locais de regras e falhas, com substituição do serviço externo. Não são a comprovação da execução na nuvem.

## Como explicar

Navegador -> POST /api/frete -> Worker valida -> ViaCEP retorna cidade/UF -> Worker calcula -> JSON -> tela. A Cloudflare administra a infraestrutura. O histórico fica na memória da aba e some ao recarregar. O tempo exibido inclui a rede e o navegador. O exemplo não mede escalabilidade.

Na apresentação, usem a página pública indicada no início deste arquivo. O Playground fica como alternativa para examinar o código e o console. Sua URL temporária cloudflarepreviews.com depende do contexto da prévia e não deve ser usada como link da página publicada.

## Gravar as vozes depois

Se quiserem narrar o vídeo de reserva, gravem cada trecho em um arquivo separado, como 01-Tassiana.m4a e 02-Tullio.m4a, seguindo os intervalos de `ROTEIRO_NARRACAO.md`. Os dois PDFs individuais atualizados são para falar durante os slides e navegar no site. Deixem cerca de um segundo de silêncio antes e depois dos áudios do vídeo para facilitar o corte. Depois, alinhem os áudios às cenas.

A consulta depende do ViaCEP e da internet. Se a consulta estiver indisponível, a tela informa a falha. Levem o vídeo e as capturas salvos como reserva para a apresentação.

Fontes oficiais: https://developers.cloudflare.com/workers/playground/ e https://viacep.com.br/
