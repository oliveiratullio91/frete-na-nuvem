# Roteiro de fala de Tullio Oliveira

Versão final dos 12 slides | Falas resumidas. Plano de ensaio: cerca de 7min, incluindo 2min25s de demonstração ao vivo.

Você apresenta os slides 5 a 7, 11 e 12 e faz a conclusão. No slide 9, assume o mouse, o teclado e a fala após o pedido comum de Tassiana. Demonstra frete grátis, CEP inexistente e JSON; depois volta à apresentação.

**FALA** é para ler em voz alta. **AÇÃO** e **PASSAGEM** são instruções. Os tempos incluem pausas e navegação; ajustem no ensaio.

Página publicada: https://frete-na-nuvem.cloudflare-purchases.workers.dev/

Apresentação no Canva: https://www.canva.com/design/DAHYrnaEdnM/edit

## Ferramentas, aplicações e limites

### Slide 5 | 01:35 - 02:00 | Ferramentas do mercado

**AÇÃO:** Compare AWS Lambda e Cloudflare Workers.

**FALA:**

AWS Lambda executa funções por eventos e se integra aos serviços da AWS. Cloudflare Workers executa código em sua rede distribuída usando ambientes isolados do V8. Escolhemos o Workers para consultar o CEP e calcular o frete.

**PASSAGEM:** Avance para o slide 6.

### Slide 6 | 02:00 - 02:25 | Aplicações no mundo real

**AÇÃO:** Mostre APIs, processamento de arquivos, automações e o caso Coca-Cola Freestyle.

**FALA:**

Serverless pode ser usado em APIs, processamento de arquivos e automações. Um exemplo citado pela AWS é o Coca-Cola Freestyle, que usou Lambda e API Gateway em experiências digitais ligadas às máquinas de bebidas.

**PASSAGEM:** Avance para o slide 7.

### Slide 7 | 02:25 - 02:55 | Vantagens e limitações

**AÇÃO:** Compare vantagens e limites. Aponte cotas, dependência do provedor, custo e cold start.

**FALA:**

As vantagens são menos administração de infraestrutura e escala gerenciada. Os limites incluem cotas, dependência do provedor e custos que variam com o uso. Também pode haver cold start, um tempo de preparação que depende da plataforma. Agora a Tassiana mostra nosso projeto.

**PASSAGEM:** Avance para o slide 8 e passe a fala à Tassiana.

## Slide 9: frete grátis e erro

### Slide 9 | 04:05 - 04:35 | Frete grátis

**AÇÃO:** Assuma o controle. Mantenha CEP 01001000 e peso 2; mude o pedido para 250,00 e consulte. Aguarde frete R$ 0,00 e total R$ 250,00.

**FALA:**

Vou manter o CEP e o peso e mudar o pedido para duzentos e cinquenta reais. A partir de duzentos reais, o Worker aplica frete grátis; por isso, o total permanece em duzentos e cinquenta.

**PASSAGEM:** Continue com o teste de CEP inexistente.

### Slide 9 | 04:35 - 05:00 | CEP inexistente

**AÇÃO:** Use CEP 99999999, peso 2 e pedido 120,00. Consulte e aguarde 'CEP não encontrado' antes de explicar.

**FALA:**

Agora enviamos um CEP inexistente. A aplicação informa que ele não foi encontrado e retorna HTTP quatrocentos e quatro, sem inventar endereço nem calcular frete.

**PASSAGEM:** Mostre uma resposta de sucesso no próximo bloco.

## Slide 9: JSON e volta à apresentação

### Slide 9 | 05:00 - 05:35 | Conferir a requisição e a resposta

**AÇÃO:** Abra 'Veja a execução serverless', clique em 'Pedido comum' e aguarde HTTP 200. Abra 'Ver os dados enviados e recebidos'. Mostre o JSON e o HTTP 404 no histórico.

**FALA:**

Nesta resposta de sucesso, o JSON mostra os dados enviados, o endereço, o frete e o total, além de um identificador e horário. O histórico registra também o erro anterior. O tempo exibido inclui rede e navegador; não comprova capacidade de escala.

**PASSAGEM:** Sinalize a volta à apresentação.

### Slide 9 | 05:35 - 05:45 | Voltar à apresentação

**AÇÃO:** Anuncie a volta, retorne à apresentação e avance do slide 9 para o 10. Passe a fala à Tassiana.

**FALA:**

Vamos voltar aos slides. A Tassiana explica agora o trecho do código.

**PASSAGEM:** Tassiana retoma a fala no slide 10.

## Testes, conclusão e fontes de apoio

### Slide 11 | 06:10 - 06:35 | Testes e comprovação

**AÇÃO:** Mostre os três cenários e a confirmação dos testes. Se usaram a reserva, apresente os resultados como testes registrados.

**FALA:**

Confirmamos o pedido comum, o frete grátis e o CEP inexistente. Os testes na nuvem foram concluídos, e temos código, vídeo e capturas salvos. São testes funcionais, não de carga.

**PASSAGEM:** Avance para o slide 12.

### Slide 12 | 06:35 - 07:00 | Quando faz sentido usar serverless

**AÇÃO:** Conclua, deixe as referências visíveis e abra espaço para perguntas.

**FALA:**

Serverless pode atender APIs e tarefas por eventos, considerando limites, segurança e custo. Nosso exemplo reuniu consulta de CEP e cálculo na Cloudflare sem configurar uma máquina virtual. As fontes estão neste slide. Obrigado!

**PASSAGEM:** Fim da apresentação.

## Reserva se a consulta falhar

Se a consulta falhar, use o vídeo ou as capturas como testes já registrados. Informe a dependência da rede e do ViaCEP e retome no slide 10. Se exibir os 3 minutos do vídeo, ajuste o tempo total.

## Fontes de apoio

- [Conceito de arquitetura serverless](https://cloud.google.com/discover/what-is-serverless-architecture)
- [Serviços serverless na AWS](https://aws.amazon.com/serverless/)
- [Funcionamento do Cloudflare Workers](https://developers.cloudflare.com/workers/reference/how-workers-works/)
- [Caso Coca-Cola Freestyle](https://aws.amazon.com/blogs/industries/see-how-coca-cola-uses-the-compute-power-of-aws-to-innovate-consumer-beverage-experiences-at-scale/)
