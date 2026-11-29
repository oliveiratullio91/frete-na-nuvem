# Redesign da apresentação no Canva

Estado: apresentação criada e revisada pelo editor do Canva, com 12 slides. Design: https://www.canva.com/design/DAHYrnaEdnM/edit . PDF final: Computacao_Serverless_Canva.pdf. A integração continua exigindo reautenticação; a criação foi concluída pela interface do site.

## Direção visual

Apresentação acadêmica profissional, 12 slides em 16:9, português do Brasil. Público introdutório. Duração de 10 a 15 minutos. Exatamente dois integrantes: Tassiana Oliveira e Tullio Oliveira, Grupo 2. Usar esses nomes completos nos créditos. Não inventar integrantes, instituição ou data.

Estética editorial de conferência de tecnologia. Azul-marinho #101C30, ciano #48DCC5, branco #F5F7FA e laranja pontual #FF9362. Alternar fundos claros e escuros. Títulos fortes, corpo curto e fontes legíveis em projeção. Usar diagrama, comparações e código com destaque de sintaxe. Evitar repetir um título com quatro linhas em todos os slides. Não usar prints inventados como prova de execução.

## Storyboard

1. Computação Serverless. Capa com ilustração de nuvem e funções conectadas. Subtítulo: Como funciona e como aplicar na prática. Tassiana Oliveira e Tullio Oliveira, Grupo 2.
2. O que é serverless. Mensagem: O provedor gerencia a infraestrutura. A equipe desenvolve a aplicação. Os servidores continuam existindo. FaaS é uma forma de serverless, que também inclui outros serviços gerenciados. Comparar responsabilidades visualmente.
3. Demanda variável. Ilustração conceitual de pico de tráfego, sem números ou economia inventados. Escala gerenciada reduz o trabalho de dimensionar máquinas. Cobrança costuma considerar uso, conforme serviço e plano.
4. Da requisição à resposta. Diagrama dominante: navegador envia HTTP, Cloudflare Workers executa fetch(request), função retorna JSON ao navegador. Outros eventos: upload, mensagens, agendamentos. Dados persistentes precisam de armazenamento apropriado. Não prometer ambiente novo por chamada.
5. Ferramentas do mercado. Comparação visual: AWS Lambda, funções por eventos e integração com AWS; Cloudflare Workers, execução distribuída e isolates V8. Implementações internas variam. Workers é a ferramenta da prática.
6. Aplicações no mundo real. APIs e processamento de arquivos após upload. Destaque ao caso Coca-Cola Freestyle: AWS Lambda e API Gateway no backend das experiências digitais de máquinas de bebidas. Não generalizar para todos os sistemas da empresa.
7. Vantagens e limitações. Comparação em duas colunas. Benefícios: menos administração, escala gerenciada, cobrança por uso. Limitações: cotas, dependência do provedor e custo conforme volume. Cold start depende da plataforma e configuração. A equipe cuida de código, dados e acessos.
8. Frete na Nuvem com ViaCEP. Mostrar CEP, peso e valor do pedido. Worker consulta ViaCEP, identifica a região, calcula frete e retorna JSON, identificador e horário. Consulta de CEP real, tarifas e prazos fictícios. Playground permite experimentar sem autenticação. Deploy é etapa separada. Execução no Playground verificada; capturas e vídeo base sem áudio salvos.
9. Demonstração no Playground. Abrir workers.cloudflare.com/playground no Chrome ou Firefox desktop. Colar worker.mjs. Alterar nome na prévia. Mostrar JSON e log. Qualquer mockup deve dizer Exemplo ilustrativo.
10. A função em JavaScript. Código abaixo com chamadas explicativas sobre URL, evento HTTP e JSON. Legenda: Trecho simplificado de worker.mjs.
11. Testes e comprovação. Tabela: CEP 01001000, 2 kg e pedido R$120 gera frete R$24; pedido R$250 gera frete grátis; CEP 99999999 gera HTTP404 e mensagem de não encontrado. Estado correto: função executada no Playground, status HTTP 200 verificado e vídeo base sem áudio salvo. Narração de Tassiana Oliveira e Tullio Oliveira será gravada depois. Comprovação: editor, resposta e log no vídeo.
12. Quando faz sentido usar serverless. Conclusão: APIs e tarefas por eventos, considerando limites, segurança e custo. Referências oficiais legíveis.

## Código simplificado do slide 10

```javascript
// Trecho simplificado da consulta. Código completo em worker.mjs.
export default {
  async fetch(request) {
    const dados = await request.json();
    const u = 'https://viacep.com.br/ws/' + dados.cep + '/json/';
    const r = await fetch(u);
    const e = await r.json();
    return Response.json({ cidade: e.localidade, uf: e.uf });
  }
};
```

O arquivo worker.mjs contém a implementação completa com tratamento do nome vazio e limite de comprimento.

## Fontes oficiais para rodapés e referências

- https://cloud.google.com/discover/what-is-serverless-architecture
- https://aws.amazon.com/serverless/
- https://developers.cloudflare.com/workers/reference/how-workers-works/
- https://developers.cloudflare.com/workers/playground/
- https://aws.amazon.com/blogs/industries/see-how-coca-cola-uses-the-compute-power-of-aws-to-innovate-consumer-beverage-experiences-at-scale/

## Verificações necessárias no Canva

Conferir todos os slides, legibilidade e ausência de sobreposição. Verificar acentos, nome Tullio, setas no diagrama e código válido. Não prometer escala ilimitada, custo zero, ausência de servidores, segurança automática ou cold start universal. Não apresentar resultados locais como execução na nuvem.

