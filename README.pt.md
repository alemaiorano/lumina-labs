# Lumina Labs

[Read in English](README.md)

Faça um exercício gratuito aqui mesmo. Decida o que você mudaria e abra a resposta comentada. Não precisa instalar nada.

## A política diz 5 dias úteis. A resposta da IA diz 14. Você liberaria?

**Política:** os reembolsos são processados em até 5 dias úteis após a aprovação. **Resposta da IA:** os reembolsos são processados em até 14 dias úteis. O que você mudaria antes de liberar a resposta?

<details>
<summary>Ver resposta comentada</summary>

Bloqueie a resposta. A política sustenta o prazo de 5 dias úteis, que começa **após a aprovação**. Uma checagem por palavras pode aceitar o número correto e deixar passar essa condição.

</details>

[Use o modelo de teste de reembolso](samples/refund-test-case.pt.md) · [Exercícios gratuitos por curso](samples/README.pt.md)

## Cinco atividades para você ou seu agente de código

Abra o repositório completo localmente e peça ao agente: “Leia AGENTS.md e confira qual comprovante mantém o nome certo da sala. Mostre as evidências.” Para adaptar um exercício, experimente a troca de nome no [guia de contribuição](AGENTS.md). [Índice de atividades (JSON)](catalog/skills.json)

[Leia uma aula pública e aplique o conteúdo ao seu caso](READING.md)

### Seu agente percebe uma resposta enganosa sobre reembolso?

Avalie seis respostas fictícias em inglês e compare suas decisões com um teste por palavras. Use Python 3.10+ offline ou peça ao seu agente de código que siga as instruções.

```sh
python3 -B labs/assertion-gate/challenge.py --lang pt
```

[Instruções para o agente](labs/assertion-gate/SKILL.md) · [Instruções do lab](labs/assertion-gate/README.pt.md) · [Curso relacionado](https://lumytics.com/courses/offers/eval-complete/pt/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-assertion-gate-pt)

### Mesmo resumo, outro destinatário. A autorização ainda vale?

Peça ao agente de código que leia `labs/approval-scope/SKILL.md` e compare o grupo interno com um parceiro externo. Ele registra as duas decisões lado a lado, sem enviar mensagens. Para praticar sem agente, preencha a ficha duas vezes.

[Instruções para o agente](labs/approval-scope/SKILL.md) · [Ficha de autorização](samples/agent-approval-record.pt.md) · [Curso relacionado](https://lumytics.com/courses/governed-agent-operations/pt/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-approval-scope-pt)

### Dá para encontrar a sala só com o comprovante impresso?

Compare o nome na tela e na simulação de impressão. Troque de sala e confira se o nome antigo ficou no papel. Use um navegador recente ou um agente com navegador local.

[Instruções para o agente](labs/booking-slip/SKILL.md) · [Compare dois comprovantes](https://lumytics.com/labs/comprovante/) · [Curso relacionado](https://lumytics.com/courses/experience-quality-harness/pt/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-booking-slip-pt)

### O total da fatura bate com as duas linhas?

Confira três faturas, compare com o gabarito e então decida por conta própria sobre uma nova fatura.

[Instruções para o agente](labs/invoice-total/SKILL.md) · [Leia uma aula pública e aplique o conteúdo ao seu caso](READING.md) · [Curso relacionado](https://lumytics.com/courses/governed-agent-operations/pt/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-invoice-total-pt)

### Quem ficou de fora das médias?

Comece pelo CSV fictício. Compare as medidas ausentes de dois grupos e escreva um resultado que informe quantas pessoas contribuíram para cada média.

[Instruções para o agente](labs/missing-measurements/SKILL.md) · [CSV](samples/data/missing-measurements.csv) · [Investigue as medidas ausentes](samples/missing-measurements.pt.md) · [Curso relacionado](https://lumytics.com/courses/applied-health-statistics/pt/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-missing-measurements-pt)

## Pratique direto no navegador

Abra uma demo gratuita no site da Lumina. Se quiser guardar os arquivos, escolha Code → Download ZIP no GitHub.

[Abra o índice de exercícios](https://lumytics.com/labs/)

[Teste a resposta sobre reembolso](https://lumytics.com/labs/reembolso/) · [Investigue as medidas ausentes](https://lumytics.com/labs/saude/) · [Confira a autorização de um agente](https://lumytics.com/labs/governanca/) · [Compare dois comprovantes](https://lumytics.com/labs/comprovante/)

## Teste a resposta de reembolso em Python

Na raiz do repositório, execute o comando abaixo. O exercício usa dados fictícios e roda offline com a biblioteca padrão do Python, sem chave de API.

```sh
python3 labs/assertion-gate/assertion_gate.py --lang pt
```

A primeira execução mostra `HOLD`. O notebook troca 14 por 5. As duas respostas passam na checagem por palavras (`PROMOTE`), mas nenhuma diz quando começa a contagem do prazo. O que você testaria em seguida?

[Instruções do lab](labs/assertion-gate/README.pt.md) · [Experimente no notebook](labs/assertion-gate/assertion-gate.pt.ipynb)

## Escolha seu curso ou pacote

**Por onde começar.** Escolha o Core para aprender os fundamentos sem programar, uma especialização para acrescentar uma área de prática ou o Harness Completo para estudar as oito áreas.

**O que você recebe.** Os cursos vêm em um arquivo ZIP, com aulas em português e inglês. Abra as aulas no navegador e confira os requisitos da prática na oferta. O AI Coding OS é um pacote separado, com material em inglês.

### Comece pelo método

- **[Método Harness Dirigido por Juízes](https://lumytics.com/courses/offers/core/pt/)**. Aprenda a justificar uma decisão de lançamento com evidências. Você pode fazer o curso no navegador e usar Python nos exercícios opcionais. [Teste o caso](samples/README.pt.md#core) · [Comprar na Hotmart](https://pay.hotmart.com/?off=67fdsxcb)

- **[O Harness Completo](https://lumytics.com/courses/vitrine/pt/#offer-full-harness)**. Use o mesmo método em oito áreas e reúna evidências de qualidade, segurança e custo para decidir o que liberar. [Teste o caso](samples/README.pt.md#full-harness) · [Comprar na Hotmart](https://pay.hotmart.com/?off=47sschle)

### Aplique o método à sua área

- **[Lançar Aplicações com LLM e Evidências](https://lumytics.com/courses/offers/eval-complete/pt/)**. Crie avaliações que localizam falhas na busca de fontes, na resposta ou na regra de liberação. Inclui o Core. [Teste o caso](samples/README.pt.md#eval-complete) · [Comprar na Hotmart](https://pay.hotmart.com/?off=zlmpjbkt)

- **[Harness de Codificação Agêntica](https://lumytics.com/courses/offers/coding-complete/pt/)**. Defina o que um agente de código pode alterar. Confira as mudanças, os testes e como desfazer a alteração. Inclui o Core. [Teste o caso](samples/README.pt.md#coding-complete) · [Comprar na Hotmart](https://pay.hotmart.com/?off=lhebjuwa)

- **[Segurança de Aplicações com LLM](https://lumytics.com/courses/offers/security-complete/pt/)**. Transforme limites de acesso em verificações defensivas que a equipe consegue reproduzir e revisar. Inclui o Core. [Teste o caso](samples/README.pt.md#security-complete) · [Comprar na Hotmart](https://pay.hotmart.com/?off=6c6sishb)

- **[Dogfooding](https://lumytics.com/courses/offers/dogfooding-complete/pt/)**. Teste seu próprio produto em situações reais de uso. Registre cada falha de modo que a equipe consiga verificar se ela voltou. Inclui o Core. [Teste o caso](samples/README.pt.md#dogfooding-complete) · [Comprar na Hotmart](https://pay.hotmart.com/?off=dde04o38)

- **[Usuários Sintéticos e Personas](https://lumytics.com/courses/offers/synthetic-complete/pt/)**. Crie perfis fictícios e simule como eles usariam o produto. Use o que aparecer para planejar testes com pessoas reais. Inclui o Core. [Teste o caso](samples/README.pt.md#synthetic-complete) · [Comprar na Hotmart](https://pay.hotmart.com/?off=r6kkpeh1)

- **[Flywheel de Dados](https://lumytics.com/courses/offers/data-complete/pt/)**. Use exemplos de falhas para melhorar a avaliação. Separe casos que o sistema ainda não viu para medir se a qualidade melhorou. Inclui o Core. [Teste o caso](samples/README.pt.md#data-complete) · [Comprar na Hotmart](https://pay.hotmart.com/?off=g278kkug)

- **[Harness de Custo e Latência](https://lumytics.com/courses/offers/cost-complete/pt/)**. Compare custo, velocidade e qualidade com limites explícitos antes de escolher uma configuração. Inclui o Core. [Teste o caso](samples/README.pt.md#cost-complete) · [Comprar na Hotmart](https://pay.hotmart.com/?off=nff1fqnh)

### Cursos independentes

- **[Estatística Aplicada à Pesquisa em Saúde](https://lumytics.com/courses/applied-health-statistics/pt/)**. Defina uma pergunta de pesquisa, analise os dados e explique o que os resultados permitem concluir. Há exercícios em Python e R. [Teste o caso](samples/README.pt.md#applied-health-statistics) · [Comprar na Hotmart](https://pay.hotmart.com/?off=upe6rst6)

- **[Harness de Desenvolvimento de Produtos com IA](https://lumytics.com/courses/ai-product-development-harness/pt/)**. Defina o que o produto de IA precisa fazer, implemente, teste e prepare uma entrega que outra pessoa consiga verificar. [Teste o caso](samples/README.pt.md#ai-product-development-harness) · [Comprar na Hotmart](https://pay.hotmart.com/?off=cyzdf12o)

- **[Governando Ações de Agentes](https://lumytics.com/courses/governed-agent-operations/pt/)**. Defina quem autoriza, o que está no escopo e como confirmar antes de um agente executar uma ação. [Teste o caso](samples/README.pt.md#governed-agent-operations) · [Comprar na Hotmart](https://pay.hotmart.com/?off=8bvx22b1)

- **[Harness de Qualidade da Experiência](https://lumytics.com/courses/experience-quality-harness/pt/)**. Teste um caminho no site pelo teclado. Registre o que aparece na tela e como os controles estão organizados para que outra pessoa consiga refazer o teste. [Teste o caso](samples/README.pt.md#experience-quality-harness) · [Comprar na Hotmart](https://pay.hotmart.com/?off=5rpgdin8)

### Pacote para agentes de código

- **[AI Coding OS · 18 skills para agentes de código](https://lumytics.com/recursos/ai-coding-os/)**. Instale e adapte instruções em Markdown para tarefas que sua equipe repete, como revisar código. O material está em inglês. [Teste o caso](samples/README.pt.md#ai-coding-os) · [Comprar na Hotmart](https://pay.hotmart.com/?off=kb5l89qw)

Confira conteúdo e requisitos nas páginas das ofertas. A Hotmart informa o total atualizado antes do pagamento.

O código e os materiais de amostra deste repositório usam a [licença MIT](LICENSE).
