# Roteiro de narração posterior

Integrantes: Tassiana Oliveira e Tullio Oliveira. Todas as falas estão divididas somente entre os dois.

Vídeo base sem áudio, duração de 3 minutos. As cenas usam capturas reais dos testes e telas explicativas. Não é uma gravação contínua da navegação.

Este roteiro acompanha somente o vídeo de reserva de 3 minutos. Para a apresentação ao vivo dos 12 slides, usem ROTEIRO_TASSIANA.md e ROTEIRO_TULLIO.md. No slide 9, abram o link da página publicada.

Gravem as vozes depois, seguindo os intervalos abaixo. Não abram o site durante a reprodução do vídeo de reserva. As falas ao vivo têm suas próprias ações e passagens.

## 00:00–00:12 · Tassiana Oliveira · Um exemplo de loja virtual

Vamos demonstrar uma calculadora de frete com consulta de CEP. O navegador envia os dados e uma função serverless processa o pedido na Cloudflare.

## 00:12–00:42 · Tullio Oliveira · O trabalho da função

O navegador envia CEP, peso e valor para a rota de frete. O Worker valida os dados e consulta o ViaCEP para descobrir cidade e estado. Depois, identifica a região e aplica as regras de frete. A resposta inclui o resultado, um identificador e o horário da chamada. A Cloudflare administra a infraestrutura que executa essa função.

## 00:42–01:07 · Tassiana Oliveira · Pedido comum

No primeiro teste, usamos o CEP zero um zero zero um zero zero zero, dois quilos e um pedido de cento e vinte reais. A consulta retorna São Paulo. O Worker identifica o Sudeste e calcula dezoito reais de base mais seis pelo peso, totalizando vinte e quatro reais de frete.

## 01:07–01:32 · Tullio Oliveira · A regra de frete grátis

Agora mantemos o CEP e o peso, mas usamos um pedido de duzentos e cinquenta reais. A função consulta o endereço e aplica a regra de frete grátis para pedidos a partir de duzentos reais. O resultado muda para zero. As tarifas e os prazos são fictícios para a atividade.

## 01:32–01:57 · Tassiana Oliveira · CEP inexistente

No terceiro teste, enviamos um CEP inexistente. O ViaCEP informa que não encontrou esse código, e o Worker devolve uma mensagem clara com status quatrocentos e quatro. Esse resultado é o tratamento esperado para a entrada, e não uma falha da demonstração. A função não inventa um endereço.

## 01:57–02:20 · Tullio Oliveira · Comprovação da execução

Podemos abrir os dados enviados e recebidos para conferir a requisição e o JSON da resposta. Cada chamada recebe um identificador e um horário gerados no Worker. O console da Cloudflare registra o evento. O tempo mostrado inclui rede e navegador; ele não mede apenas o processamento nem comprova a capacidade de escala.

## 02:20–02:40 · Tassiana Oliveira · Por que é serverless?

O navegador envia o pedido, o Worker consulta um serviço externo, calcula o frete e devolve JSON. Nós escrevemos a lógica e tratamos os erros. A Cloudflare administra os servidores que executam a função. Não precisamos configurar uma máquina virtual para realizar esse teste.

## 02:40–03:00 · Tullio Oliveira · O que conseguimos demonstrar

Demonstramos consulta real de CEP, cálculo de frete e tratamento de erro. O projeto também está publicado na Cloudflare. No slide nove, o link Abrir Frete na Nuvem abre a página. Este vídeo e as capturas ficam como reserva.
