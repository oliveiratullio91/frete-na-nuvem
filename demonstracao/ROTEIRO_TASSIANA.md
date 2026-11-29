# Roteiro de fala de Tassiana Oliveira

Versão final dos 12 slides | Falas resumidas. Plano de ensaio: cerca de 7min, incluindo 2min25s de demonstração ao vivo.

Você começa a apresentação e apresenta os slides 1 a 4, 8 e 10. No slide 9, abre o site, informa o CEP e demonstra o pedido comum. Depois passa o mouse, o teclado e a fala ao Tullio.

**FALA** é para ler em voz alta. **AÇÃO** e **PASSAGEM** são instruções. Os tempos incluem pausas e navegação; ajustem no ensaio.

Página publicada: https://frete-na-nuvem.cloudflare-purchases.workers.dev/

Apresentação no Canva: https://www.canva.com/design/DAHYrnaEdnM/edit

## Abertura, conceito e demanda

### Slide 1 | 00:00 - 00:15 | Computação Serverless

**AÇÃO:** No slide 1, apresente os dois nomes. Avance ao terminar.

**FALA:**

Olá! Somos Tassiana Oliveira e Tullio Oliveira. Vamos explicar a computação serverless e demonstrar uma aplicação de consulta de CEP e cálculo de frete.

**PASSAGEM:** Continue no slide 2.

### Slide 2 | 00:15 - 00:45 | O que é serverless?

**AÇÃO:** Aponte no diagrama o lado do provedor e o lado da equipe.

**FALA:**

No modelo serverless, o provedor administra os servidores, e a equipe cuida do código, dos dados e da segurança. Em FaaS, ou função como serviço, o código é executado quando ocorre um evento, como uma requisição.

**PASSAGEM:** Avance para o slide 3.

### Slide 3 | 00:45 - 01:05 | Demanda variável

**AÇÃO:** Aponte o pico no gráfico. A figura é apenas ilustrativa.

**FALA:**

A plataforma ajusta a capacidade à demanda, dentro dos limites do serviço. A cobrança costuma acompanhar o uso, então o custo precisa ser monitorado. O gráfico é ilustrativo.

**PASSAGEM:** Avance para o slide 4.

## Funcionamento e apresentação do projeto

### Slide 4 | 01:05 - 01:35 | Da requisição à resposta

**AÇÃO:** Siga o fluxo: navegador, Worker e JSON. Aponte uploads, filas, agendamentos e o aviso sobre armazenamento.

**FALA:**

O navegador envia uma requisição, o Worker processa os dados e devolve uma resposta em JSON. Aqui, ele consulta o CEP e calcula o frete. Uploads, filas e agendamentos também podem acionar funções. Dados permanentes precisam de armazenamento adequado. Agora o Tullio continua.

**PASSAGEM:** Avance para o slide 5 e passe a fala ao Tullio.

### Slide 8 | 02:55 - 03:20 | Frete na Nuvem + CEP

**AÇÃO:** Destaque consulta real, tarifas fictícias e página publicada. O link será aberto no slide 9.

**FALA:**

O Frete na Nuvem recebe CEP, peso e valor do pedido. O ViaCEP fornece o endereço real; as tarifas e os prazos são fictícios. A página está publicada na Cloudflare. Vamos abrir o link do slide nove.

**PASSAGEM:** Avance para o slide 9.

## Slide 9: abrir, consultar e passar a fala

### Slide 9 | 03:20 - 03:30 | Abrir o link da demonstração

**AÇÃO:** No slide 9, clique em 'Abrir Frete na Nuvem'. Aguarde o site e mantenha a apresentação aberta.

**FALA:**

Vou mostrar um pedido comum. Depois, o Tullio assume os outros testes.

**PASSAGEM:** Deixe o formulário e o resultado visíveis.

### Slide 9 | 03:30 - 04:05 | Pedido comum

**AÇÃO:** Preencha CEP 01001000, peso 2 e pedido 120,00. Clique em 'Consultar CEP e calcular'. Aguarde São Paulo/SP, frete R$ 24,00 e total R$ 144,00 antes de explicar.

**FALA:**

Com este CEP de São Paulo, dois quilos e pedido de cento e vinte reais, o Worker calcula dezoito reais de base mais seis pelo peso. O frete fica em vinte e quatro reais, e o total, cento e quarenta e quatro. Agora o Tullio assume a demonstração.

**PASSAGEM:** Passe o mouse, o teclado e a fala ao Tullio.

### Slide 9 | 04:05 - 04:35 | Frete grátis

**TULLIO CONDUZ A DEMONSTRAÇÃO:** Tullio assume mouse, teclado e fala, altera o pedido para 250,00 e mostra o frete grátis.

**PASSAGEM:** Tullio continua com o CEP inexistente.

### Slide 9 | 04:35 - 05:00 | CEP inexistente

**TULLIO CONDUZ A DEMONSTRAÇÃO:** Tullio testa o CEP 99999999 e mostra o erro. Continue acompanhando.

**PASSAGEM:** Tullio continua para o JSON de sucesso.

## Acompanhar Tullio e retomar o código

### Slide 9 | 05:00 - 05:35 | Conferir a requisição e a resposta

**TULLIO CONDUZ A DEMONSTRAÇÃO:** Tullio repete o pedido comum e mostra o JSON. Prepare-se para retomar no slide 10.

**PASSAGEM:** Aguarde a volta à apresentação.

### Slide 9 | 05:35 - 05:45 | Voltar à apresentação

**TULLIO CONDUZ A DEMONSTRAÇÃO:** Aguarde Tullio voltar à apresentação e exibir o slide 10. Retome quando ele passar a fala.

**PASSAGEM:** Retome no slide 10; Tullio conclui nos slides 11 e 12.

### Slide 10 | 05:45 - 06:10 | Trecho: consulta de CEP

**AÇÃO:** Aponte request.json(), fetch(u) e Response.json(), sem ler cada símbolo.

**FALA:**

Este trecho lê os dados, consulta o ViaCEP com fetch e devolve cidade e estado em JSON. O código completo também valida a entrada, trata erros e calcula o frete.

**PASSAGEM:** Avance para o slide 11 e passe a fala ao Tullio.

## Reserva se a consulta falhar

Se a consulta falhar, use o vídeo ou as capturas como testes já registrados. Informe a dependência da rede e do ViaCEP e retome no slide 10. Se exibir os 3 minutos do vídeo, ajuste o tempo total.

## Fontes de apoio

- [Conceito de arquitetura serverless](https://cloud.google.com/discover/what-is-serverless-architecture)
- [Serviços serverless na AWS](https://aws.amazon.com/serverless/)
- [Funcionamento do Cloudflare Workers](https://developers.cloudflare.com/workers/reference/how-workers-works/)
- [Caso Coca-Cola Freestyle](https://aws.amazon.com/blogs/industries/see-how-coca-cola-uses-the-compute-power-of-aws-to-innovate-consumer-beverage-experiences-at-scale/)
