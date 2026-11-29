# Frete na Nuvem

Projeto acadêmico de Computação Serverless de Tassiana Oliveira e Tullio Oliveira. A aplicação recebe CEP, peso e valor do pedido. O Cloudflare Worker consulta o endereço no ViaCEP, simula o frete e devolve o resultado em JSON. As tarifas e os prazos são fictícios.

- [Demonstração publicada](https://frete-na-nuvem.cloudflare-purchases.workers.dev/)
- [Apresentação em PDF](Apresentacao_e_roteiros/Computacao_Serverless_Atualizada.pdf)
- [Roteiro de até 5 minutos](Apresentacao_e_roteiros/Roteiro_Unificado_Ate_5_Minutos.pdf)

## Executar localmente

Com Node.js 22 ou mais recente, execute na pasta do projeto:

```sh
npm install
npm start
```

Abra o endereço exibido no terminal. O modo local executa o Worker no Node.js. A consulta de endereço precisa de internet para acessar o ViaCEP.

Execute `npm test` para verificar a API. O [código do navegador](src/app.js) envia o pedido e lê a resposta. O [código do Worker](src/worker-api.mjs) consulta o endereço e calcula o frete.
