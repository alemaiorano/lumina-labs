# Um prazo sem respaldo bloqueia a liberação

Compare duas respostas sobre reembolso com a mesma política. Corrija o número sem respaldo e confira a nova decisão.

## Como rodar

```sh
python3 assertion_gate.py --lang pt
```

A execução padrão encerra com código 0 para você inspecionar a saída. Use `--ci` quando uma falha deva retornar código 1.

A entrada usa um objeto JSON por linha. Use afirmação e fonte com palavras para verificar, o critério `groundedness` e um limite numérico de 0 a 1. Uma resposta sem palavras em comum com a fonte sempre falha.

## Saída esperada

```text
id       nota limite  decisão evidência
------------------------------------------------------------------------------
refund-5d  1.00  0.80  PASS     rubrica=apoio na fonte; na_fonte=5,business,days,processed,refunds; ausentes=<nenhum>
refund-14d  0.80  0.90  FAIL     rubrica=apoio na fonte; na_fonte=business,days,processed,refunds; ausentes=14

checagem de liberação: 1/2 asserções passaram -> HOLD
afirmação + fonte + rubrica + limite = uma asserção que pode falhar
```

## O que mudar

Copie `samples/claims.jsonl` para um arquivo novo, por exemplo `pratica.jsonl`. Nessa cópia, troque só `14` por `5`. Rode `python3 assertion_gate.py --lang pt --input pratica.jsonl` e explique o que mudou na evidência. O notebook já usa uma cópia temporária.

[Notebook](assertion-gate.pt.ipynb)

## Como interpretar

A nota mede a presença de palavras na fonte usada neste exemplo. O teste pode deixar passar uma negação ou a condição **após a aprovação**. Os números e as notas são sintéticos.

## Seu agente percebe uma resposta enganosa?

O desafio usa o arquivo original `samples/claims.jsonl`. Se você o editou, preserve seu trabalho e rode o desafio em uma cópia limpa do laboratório.

Use Python 3.10+ nesta pasta. Peça ao agente de código: **“Leia [SKILL.md](SKILL.md), decida sobre as seis frases antes de calcular a nota e explique um caso em que o teste por palavras diverge do gabarito.”** Mantenha a pasta completa. O exercício não exige pacotes externos, rede ou chave de API. Seu assistente pode ter requisitos próprios.

Para jogar sozinho, rode `python3 -B challenge.py --lang pt`. A política e as frases estão em inglês. Confira o prazo, a unidade e o evento que inicia a contagem. Aceite paráfrases equivalentes. Substitua cada X por `P` (liberar) ou `H` (bloquear), na ordem.

```sh
python3 -B challenge.py --lang pt --answers XXXXXX
```

O relatório Markdown compara suas decisões e as do teste por palavras com o gabarito dos seis casos. Aqui todos usam o limite de 0,90, em vez dos limites individuais do exercício original. Códigos de saída: 0 para todos os acertos, 1 para relatório com divergências, 2 para argumentos inválidos. Nada é enviado. O gabarito fica no código: o exercício serve para praticar, não para classificar modelos.

[Testar dois casos no navegador](https://lumytics.com/labs/reembolso/) · [Aprender a criar avaliações de IA](https://lumytics.com/courses/offers/eval-complete/pt/) · [English](README.md)

[MIT](../../LICENSE)
