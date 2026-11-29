# Apresentação de Computação Serverless

Grupo 2. Integrantes: **Tassiana Oliveira** e **Tullio Oliveira**.

Roteiro alinhado à versão final de 12 slides, após a revisão visual e de conteúdo. Inclui os eventos da lateral do slide 4, a publicação da página no slide 8 e a confirmação dos testes no slide 11. O link da aplicação está no slide 9, em **Abrir Frete na Nuvem**. A demonstração principal acontece ao vivo; o vídeo de 3 minutos fica como reserva.

## Arquivos para ensaiar

- `demonstracao/ROTEIRO_TASSIANA.md`: falas e ações da Tassiana.
- `demonstracao/ROTEIRO_TULLIO.md`: falas e ações do Tullio.
- `output/pdf/Roteiro_Gravacao_Tassiana.pdf`: falas resumidas, com 4 páginas.
- `output/pdf/Roteiro_Gravacao_Tullio.pdf`: falas resumidas, com 4 páginas.
- `Apresentacao_e_roteiros/Roteiro_Unificado_Tassiana_e_Tullio.pdf`: roteiro unificado com slide, apresentador e falas resumidas.
- `output/pdf/Computacao_Serverless_Atualizada.pdf`: apresentação exportada, com link clicável no slide 9.

Tassiana inicia a apresentação; Tullio faz a conclusão. Os dois operam a aplicação no slide 9. Os PDFs mantêm os nomes anteriores. A versão com falas longas foi preservada em `output/pdf/anteriores-falas-longas-2026-10-28/`.

## Ordem e tempo sugeridos

Tempo total estimado: **7min**, incluindo cerca de **2min25s** de demonstração. Os horários incluem pausas e navegação; ajustem o ritmo no ensaio.

| Intervalo | Slide | Pessoa | Conteúdo |
| --- | --- | --- | --- |
| 00:00 - 00:15 | 1 | Tassiana | Computação Serverless |
| 00:15 - 00:45 | 2 | Tassiana | O que é serverless? |
| 00:45 - 01:05 | 3 | Tassiana | Demanda variável |
| 01:05 - 01:35 | 4 | Tassiana | Da requisição à resposta |
| 01:35 - 02:00 | 5 | Tullio | Ferramentas do mercado |
| 02:00 - 02:25 | 6 | Tullio | Aplicações no mundo real |
| 02:25 - 02:55 | 7 | Tullio | Vantagens e limitações |
| 02:55 - 03:20 | 8 | Tassiana | Frete na Nuvem + CEP |
| 03:20 - 03:30 | 9 | Tassiana | Abrir o link da demonstração |
| 03:30 - 04:05 | 9 | Tassiana | Pedido comum |
| 04:05 - 04:35 | 9 | Tullio | Frete grátis |
| 04:35 - 05:00 | 9 | Tullio | CEP inexistente |
| 05:00 - 05:35 | 9 | Tullio | Conferir a requisição e a resposta |
| 05:35 - 05:45 | 9 | Tullio | Voltar à apresentação |
| 05:45 - 06:10 | 10 | Tassiana | Trecho: consulta de CEP |
| 06:10 - 06:35 | 11 | Tullio | Testes e comprovação |
| 06:35 - 07:00 | 12 | Tullio | Quando faz sentido usar serverless |

## Preparação

1. Abra a apresentação no Canva ou o PDF atualizado. Teste o link sublinhado do slide 9 antes da aula.
2. Deixe o site carregado em outra aba como reserva. Os campos começam vazios.
3. Tassiana abre o site e opera o pedido comum. Ao terminar, passa o mouse, o teclado e a fala ao Tullio. Ele opera e narra frete grátis, CEP inexistente e JSON.
4. Deixe o vídeo e as capturas salvos localmente. O vídeo é uma montagem de capturas reais e continua sem áudio até que as vozes sejam gravadas.

Página pública: https://frete-na-nuvem.cloudflare-purchases.workers.dev/

Apresentação no Canva: https://www.canva.com/design/DAHYrnaEdnM/edit

## Slide 9: quando abrir e quando voltar

Por volta de **03:20**, Tassiana clica em **Abrir Frete na Nuvem** no slide 9. Mantenham a apresentação aberta; se o site abrir na mesma aba, usem Voltar ao concluir.

| Ordem | Quem opera e fala | Ação | Resultado esperado |
| --- | --- | --- | --- |
| 1 | Tassiana | CEP 01001000, peso 2, pedido 120,00; consultar | São Paulo/SP; frete R$ 24,00; total R$ 144,00 |
| 2 | Tullio | Manter CEP e peso; pedido 250,00; consultar | Frete R$ 0,00; total R$ 250,00 |
| 3 | Tullio | CEP 99999999, peso 2, pedido 120,00; consultar | CEP não encontrado; HTTP 404 |
| 4 | Tullio | Abrir Veja a execução serverless; clicar Pedido comum; depois Ver os dados enviados e recebidos | HTTP 200; entrada, endereço, cálculo, identificador e horário |

Aguardem a resposta antes de descrever o resultado. No erro, o JSON não contém endereço e cálculo completos; por isso, voltem a **Pedido comum** antes de mostrar o JSON de sucesso.

Após o pedido comum, por volta de **04:05**, Tassiana passa a fala, o mouse e o teclado a Tullio. Ele demonstra frete grátis, CEP inexistente e JSON. Por volta de **05:35**, volta à apresentação e avança para o **slide 10**. Tassiana retoma por volta de **05:45**. Tullio apresenta os slides 11 e 12 e conclui.

## Se o site ou o ViaCEP falhar

Se a consulta falhar, use o vídeo ou as capturas como testes já registrados. Informe a dependência da rede e do ViaCEP e retome no slide 10. Se exibir os 3 minutos do vídeo, ajuste o tempo total.

## O que explicar com precisão

A busca de endereço é real. As tarifas e os prazos são fictícios. A função não cria pedidos nem realiza pagamentos. O navegador envia os dados; o Worker consulta o ViaCEP e calcula. O histórico fica só na memória da aba. O tempo exibido inclui rede e navegador e não demonstra capacidade de escala.

O slide 10 é um recorte sobre a consulta, não o código completo. A versão completa inclui validação, tratamento de erros e regra de frete. O caso Coca-Cola Freestyle do slide 6 é específico; não descreve todos os sistemas da empresa.

## Vídeo de reserva

`demonstracao/ROTEIRO_NARRACAO.md` mantém a narração do vídeo de 3 minutos. É separado das falas resumidas ao vivo. As legendas estão em `demonstracao/video/LEGENDAS_NARRACAO.srt`. Se o vídeo completo substituir a demonstração de 2min25s, estimem cerca de **7min35s** no total.

## Entrega

Incluam os dois nomes completos e o tema Computação Serverless. Somente um integrante deve enviar a atividade. Usem o PDF atualizado para a apresentação e anexem o vídeo apenas se solicitado ou utilizado.

## Fontes oficiais

- [Conceito de arquitetura serverless](https://cloud.google.com/discover/what-is-serverless-architecture)
- [Serviços serverless na AWS](https://aws.amazon.com/serverless/)
- [Funcionamento do Cloudflare Workers](https://developers.cloudflare.com/workers/reference/how-workers-works/)
- [Caso Coca-Cola Freestyle](https://aws.amazon.com/blogs/industries/see-how-coca-cola-uses-the-compute-power-of-aws-to-innovate-consumer-beverage-experiences-at-scale/)
- [ViaCEP](https://viacep.com.br/)

## Evidências da publicação

O endereço público foi publicado e testado. Os sete testes com consulta real ao ViaCEP estão em `output/rota-solar/testes-publicacao-2026-10-21.json`: cinco regiões, gratuidade a partir de R$ 200 e CEP inexistente. São verificações funcionais, sem teste de carga.
