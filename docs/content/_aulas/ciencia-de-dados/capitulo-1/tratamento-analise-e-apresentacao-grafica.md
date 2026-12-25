---
title: "Tratamento, análise e apresentação gráfica"
excerpt: "Veja como limpar e transformar dados, investigar relações e escolher gráficos que respondem à pergunta sem enganar quem lê."
categories:
  - "ciencia-de-dados"
  - "capitulo-1"
date: 2026-12-24T08:48:05-04:00
order: 104
tags:
  - "Ciência de Dados"
  - "Análise de dados"
  - "Visualização"
sidebar:
  nav: ciencia-de-dados
---

## 1. Tratamento: preparar para analisar

Nenhuma base chega perfeita. O tratamento transforma dados brutos em dados confiáveis para a pergunta. As atividades mais comuns são:

- **Inspeção:** quantas linhas e colunas existem? Quais são os tipos?
- **Limpeza:** remover duplicidades, espaços extras e registros inválidos.
- **Tratamento de ausentes:** remover, preencher com uma regra ou sinalizar.
- **Padronização:** unificar “Banco de Dados”, “banco de dados” e “BD”.
- **Transformação:** converter tipos, calcular percentuais, criar categorias.
- **Validação:** conferir se as regras de negócio fazem sentido.

Cuidado com a tentação de “arrumar” os dados até que confirmem uma expectativa. Cada decisão de tratamento deve ser documentada e justificada.

Exemplo: na base `desempenho_academico.csv`, `nota` e `frequencia` deveriam ser numéricas. Se uma nota viesse como “oito”, precisaríamos decidir se corrigimos, descartamos ou sinalizamos o registro.

## 2. Análise: buscar respostas

Analisar é fazer perguntas aos dados. Um roteiro possível:

1. **Descrever:** qual é a média, a mediana, o mínimo e o máximo das notas?
2. **Comparar:** a média difere entre disciplinas?
3. **Relacionar:** estudantes com maior frequência têm notas maiores?
4. **Segmentar:** o padrão é o mesmo em todos os cursos ou turnos?
5. **Questionar:** há valores atípicos ou grupos pequenos demais para concluir algo?

A análise exploratória costuma alternar tabelas e gráficos. Você olha um resultado, levanta uma nova hipótese e aprofunda.

## 3. Relações entre variáveis

Duas variáveis podem parecer associadas de várias formas:

- **Relação positiva:** quando uma aumenta, a outra tende a aumentar.
- **Relação negativa:** quando uma aumenta, a outra tende a diminuir.
- **Sem relação aparente:** não há padrão claro.

Na base de exemplo, podemos querer verificar se `frequencia` e `nota` caminham juntas. Um gráfico de dispersão mostra cada estudante como um ponto; uma tabela com a nota média por faixa de frequência resume o padrão.

> **Atenção:** correlação não é causalidade. Mesmo que frequência e nota variem juntas, não podemos afirmar, só com esses dados, que aumentar a frequência *causa* aumento da nota. Pode existir uma terceira variável — por exemplo, tempo de estudo — influenciando ambas.

Amostras pequenas também limitam conclusões. Com apenas dez registros, um único aluno pode mudar bastante a média de uma disciplina.

## 4. Apresentação gráfica: escolher para comunicar

Um gráfico deve responder a uma pergunta. Antes de escolher o tipo, pergunte-se: **o que o leitor precisa comparar ou perceber?**

| Objetivo | Gráfico adequado | Exemplo |
|---|---|---|
| Comparar categorias | barras | nota média por disciplina |
| Mostrar distribuição | histograma ou boxplot | distribuição das notas |
| Mostrar evolução | linha | vendas ao longo dos meses |
| Mostrar relação | dispersão | frequência × nota |
| Mostrar composição | barras empilhadas ou pizza (com moderação) | percentual de aprovados por situação |

Um bom gráfico evita armadilhas:

- eixo vertical cortado de forma que exagere diferenças;
- cores sem significado ou com baixo contraste;
- excesso de elementos 3D e efeitos;
- título genérico como “Gráfico 1”;
- falta de unidade e de fonte dos dados.

## 5. Da análise à mensagem

Combinar tratamento, análise e visualização resulta em uma mensagem clara. Exemplo de raciocínio:

- **Pergunta:** como as notas se distribuem entre as disciplinas?
- **Tratamento:** conferir tipos e registros ausentes.
- **Análise:** calcular contagem, média, mínimo e máximo por disciplina.
- **Visualização:** gráfico de barras das médias, com o número de estudantes em cada barra.
- **Mensagem:** “Nesta amostra fictícia de dez estudantes, Banco de Dados apresentou a maior média (7,83) e Matemática a menor (6,15); os grupos têm apenas dois ou três estudantes cada, então as diferenças são apenas descritivas.”

Essa mensagem tem número, comparação e limite. É isso que se espera de uma boa comunicação de dados.

## 6. Ética na apresentação

Gráficos também podem enganar. Ao comunicar:

- mostre a escala de forma honesta;
- informe o tamanho da amostra e o período;
- não esconda resultados que contrariam a narrativa;
- evite rótulos estigmatizantes para pessoas ou grupos;
- diferencie “associação observada” de “relação causal”.

No restante do curso, você vai produzir gráficos com Matplotlib e aplicar esses critérios.

## Para praticar

1. Para cada pergunta, escolha o gráfico mais adequado e justifique: (a) evolução das notas ao longo de quatro semestres; (b) comparação da frequência média entre três disciplinas; (c) relação entre frequência e nota.
2. Explique, com um exemplo, a diferença entre correlação e causalidade.
3. Encontre um gráfico em notícia ou rede social e avalie: título, eixos, fonte, escala e possíveis exageros visuais.

## Resumo

- Tratamento deixa os dados coerentes; análise busca padrões; visualização comunica evidências.
- Sempre descreva a amostra e reconheça limitações.
- Correlação não prova causalidade.
- O gráfico deve nascer da pergunta, não da vontade de enfeitar.

## Fontes e leituras

- [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados)
- [Matplotlib — quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Pandas — chart visualization](https://pandas.pydata.org/docs/user_guide/visualization.html)
