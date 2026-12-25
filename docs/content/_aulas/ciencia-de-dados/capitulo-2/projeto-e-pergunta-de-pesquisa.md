---
title: "Projeto e pergunta de pesquisa"
excerpt: "Transforme uma curiosidade em um projeto de dados com pergunta clara, hipótese, métricas, escopo e entregáveis documentados."
categories:
  - "ciencia-de-dados"
  - "capitulo-2"
date: 2026-12-24T08:48:05-04:00
order: 201
tags:
  - "Ciência de Dados"
  - "Projeto"
  - "Pesquisa"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é um projeto de dados?

Um projeto de dados é um trabalho com início, meio e fim que busca responder a uma pergunta usando evidências. Ele não é apenas um notebook com código: envolve escopo, dados, método, comunicação e responsabilidade.

Um projeto bem definido responde a cinco perguntas:

1. **Qual problema queremos entender ou resolver?**
2. **Qual pergunta específica vamos responder?**
3. **Quais dados temos (ou precisamos obter) e quais limitações eles têm?**
4. **Como saberemos se encontramos uma resposta?**
5. **O que será entregue e para quem?**

## 2. Da curiosidade à pergunta

Curiosidades são amplas demais para orientar uma análise. Precisamos recortá-las.

| Curiosidade | Pergunta de pesquisa |
|---|---|
| “Quero entender as notas dos alunos.” | “Na base fictícia de 2026.1, como a frequência se relaciona com a nota por disciplina?” |
| “Quero analisar vendas.” | “Quais categorias de produto tiveram maior crescimento de receita entre 2024 e 2025?” |
| “Quero estudar saúde pública.” | “Como a taxa de internações por faixa etária variou nos últimos cinco anos em determinada região?” |

Uma boa pergunta é:

- **específica:** delimita população, período e variáveis;
- **respondível com dados:** existe uma fonte adequada;
- **relevante:** ajuda alguém a entender ou decidir algo;
- **viável:** pode ser respondida no prazo e com os recursos disponíveis.

## 3. Hipótese e critérios

Uma hipótese é uma resposta provisória que será confrontada com os dados. Para o nosso exemplo:

- **Pergunta:** na base fictícia, como a frequência se relaciona com a nota por disciplina?
- **Hipótese:** estudantes com frequência mais alta tendem a apresentar notas mais altas.
- **Indicadores:** nota média, frequência média, quantidade de estudantes por disciplina, percentual com nota ≥ 7 e frequência ≥ 75%.
- **Critério de resposta:** comparar a nota média por faixa de frequência e observar o gráfico de dispersão.

Hipótese não é palpite a ser confirmado a qualquer custo. Se os dados não sustentarem a hipótese, esse também é um resultado.

## 4. Escopo e recorte

Delimite o que está dentro e o que está fora do projeto:

- **População:** estudantes fictícios da base `desempenho_academico.csv`.
- **Período:** versão didática única, sem série histórica.
- **Variáveis:** `aluno_id`, `disciplina`, `nota`, `frequencia`.
- **Fora do escopo:** dados reais de estudantes, inferência causal, previsão de desempenho.
- **Limitações conhecidas:** apenas 10 registros; dados sintéticos; grupos pequenos.

Escrever o que está fora evita promessas que os dados não podem cumprir.

## 5. Entregáveis e cronograma

Um projeto de dados costuma entregar:

- um notebook reproduzível com leitura, tratamento, análise e gráficos;
- um README com pergunta, fonte dos dados, decisões e limitações;
- figuras salvas em `outputs/` (ou pasta equivalente);
- uma apresentação curta com achados e próximos passos.

Distribua as etapas em um cronograma simples: entender o problema → obter e conhecer os dados → tratar → analisar → visualizar → comunicar → revisar.

## 6. Documentação do projeto

Guarde uma ficha de projeto, mesmo que curta. Exemplo:

```text
Projeto: Desempenho acadêmico em dados sintéticos
Pergunta: como a frequência se relaciona com a nota por disciplina?
Fonte: desempenho_academico.csv (DataLab, licença MIT, dados fictícios)
Hipótese: maior frequência tende a estar associada a notas maiores
Indicadores: média, contagem, percentual aprovado
Limitações: 10 registros, sem série histórica, sem inferência causal
Entregável: notebook + 2 gráficos + resumo de achados
```

Essa ficha ajuda a manter o foco e facilita a revisão por outra pessoa.

## Para praticar

1. Transforme “quero analisar os dados do DataLab” em uma pergunta específica com população, variáveis e período.
2. Para a sua pergunta, escreva uma hipótese e dois indicadores que ajudariam a avaliá-la.
3. Liste dois itens que ficarão fora do escopo e duas limitações previsíveis da base de exemplo.

## Resumo

- Um projeto de dados começa por uma pergunta específica, relevante e viável.
- Hipótese orienta a análise, mas não deve ser protegida contra evidências.
- Escopo, limitações e entregáveis precisam ser documentados desde o início.
- O valor do projeto está na resposta e na clareza, não no volume de código.

## Fontes e leituras

- [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados)
- [Pandas — User Guide](https://pandas.pydata.org/docs/user_guide/index.html)
- [Matplotlib — quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
