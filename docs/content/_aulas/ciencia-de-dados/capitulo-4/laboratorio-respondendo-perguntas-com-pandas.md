---
title: "Laboratório: respondendo perguntas com Pandas"
excerpt: "Aplique leitura, inspeção, filtros, ordenação, agrupamento e transformação para responder a perguntas sobre o desempenho acadêmico."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 408
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "Laboratório"
sidebar:
  nav: ciencia-de-dados
---

## 1. Objetivo do laboratório

Vamos responder a três perguntas usando a base fictícia `desempenho_academico.csv`:

1. Como as notas e a frequência se distribuem entre as disciplinas?
2. Quantos estudantes atendem à regra de aprovação (nota ≥ 7 e frequência ≥ 75%)?
3. Estudantes com notas mais altas também apresentam frequência maior?

O objetivo é praticar o encadeamento **inspecionar → tratar → analisar → interpretar**, registrando as decisões.

## 2. Preparação do ambiente

No seu projeto, o arquivo deve estar em `data/raw/desempenho_academico.csv`. Em um notebook na pasta `notebooks/`:

```python
from pathlib import Path
import numpy as np
import pandas as pd

caminho = Path("..") / "data" / "raw" / "desempenho_academico.csv"
df = pd.read_csv(caminho)
df.head()
```

## 3. Inspeção inicial

```python
print("Linhas e colunas:", df.shape)
print(df.dtypes)
print(df.isna().sum())
print(df["disciplina"].value_counts())
```

Resultados esperados:

- 10 linhas e 4 colunas;
- nenhum valor ausente;
- 3 estudantes em Banco de Dados, 3 em Estatistica, 2 em Matematica e 2 em Programacao.

Escreva uma célula Markdown registrando: a base é sintética, tem 10 registros e não contém dados pessoais reais.

## 4. Pergunta 1 — perfil por disciplina

```python
resumo = (
    df.groupby("disciplina")
      .agg(
          alunos=("aluno_id", "count"),
          media_nota=("nota", "mean"),
          nota_minima=("nota", "min"),
          nota_maxima=("nota", "max"),
          freq_media=("frequencia", "mean"),
      )
      .round(2)
      .sort_values("media_nota", ascending=False)
)
resumo
```

Saída:

```text
                alunos  media_nota  nota_minima  nota_maxima  freq_media
disciplina
Banco de Dados       3        7.83          6.0          9.0       90.00
Programacao          2        7.50          7.0          8.0       83.00
Estatistica          3        7.17          5.5          9.2       84.67
Matematica           2        6.15          4.5          7.8       72.50
```

Leitura: nesta amostra de 10 estudantes, Banco de Dados tem a maior média (7,83) e Matemática a menor (6,15). Como cada disciplina tem apenas 2 ou 3 estudantes, não devemos generalizar.

## 5. Pergunta 2 — situação de aprovação

Crie a coluna `situacao` sem modificar o DataFrame original se quiser preservá-lo:

```python
df_analise = df.copy()

aprovado = (df_analise["nota"] >= 7) & (df_analise["frequencia"] >= 75)
df_analise["situacao"] = np.where(aprovado, "Aprovado", "Revisar")

df_analise["situacao"].value_counts()
```

Saída:

```text
situacao
Aprovado    6
Revisar     4
Name: count, dtype: int64
```

Quem são os estudantes em revisão?

```python
df_analise.query("situacao == 'Revisar'")[
    ["aluno_id", "disciplina", "nota", "frequencia"]
].sort_values("nota")
```

Saída:

```text
   aluno_id      disciplina  nota  frequencia
6      1007      Matematica   4.5          60
3      1004     Estatistica   5.5          68
1      1002  Banco de Dados   6.0          80
8      1009     Estatistica   6.8          90
```

Os estudantes em revisão são 1002, 1004, 1007 e 1009. O aluno 1006, com nota 8,0 e frequência 88%, atende aos dois critérios e por isso fica como Aprovado. Sempre confira o filtro usando a mesma condição que criou a coluna; se algo parecer estranho, valide antes de concluir.

## 6. Pergunta 3 — nota e frequência

Compare a frequência média dos aprovados e dos estudantes em revisão:

```python
df_analise.groupby("situacao")["frequencia"].mean().round(1)
```

Saída:

```text
situacao
Aprovado    89.5
Revisar     74.5
Name: count, dtype: int64
```

E compare quem tem nota ≥ 7 com quem tem nota < 7:

```python
print(df_analise.loc[df_analise["nota"] >= 7, "frequencia"].mean().round(1))
print(df_analise.loc[df_analise["nota"] < 7, "frequencia"].mean().round(1))
```

Em ambos os casos, a frequência média é **89,5** para notas ≥ 7 e **74,5** para notas < 7. Na base fictícia, os dois agrupamentos coincidem porque os quatro estudantes com nota < 7 também têm frequência < 75. Isso é uma particularidade da amostra, não uma regra geral.

**Conclusão possível:** nesta amostra, estudantes com notas maiores tenderam a ter frequência média maior. **Limites:** são 10 registros fictícios; não há informação sobre tempo de estudo, qualidade do ensino ou contexto; não é possível afirmar causalidade.

## 7. Resumo do notebook

Organize o notebook com estas seções:

1. **Pergunta e fonte dos dados**
2. **Inspeção inicial**
3. **Análise por disciplina**
4. **Situação de aprovação**
5. **Relação entre frequência e nota**
6. **Conclusões e limitações**

Na seção de conclusões, use frases como:

- “Na amostra de 10 estudantes, 6 foram classificados como Aprovado e 4 como Revisar.”
- “Banco de Dados apresentou a maior média (7,83) e Matemática a menor (6,15), com 2 a 3 estudantes por grupo.”
- “Estudantes com nota ≥ 7 tiveram frequência média de 89,5%, contra 74,5% entre os com nota < 7.”
- “Os resultados são descritivos e não devem ser generalizados.”

## 8. Desafio extra

1. Crie uma coluna `faixa_frequencia` com três faixas: Baixa (< 75), Média (75–89) e Alta (≥ 90). Calcule a nota média por faixa.
2. Ordene as disciplinas pela frequência média e exiba o resultado.
3. Simule um erro de digitação em uma disciplina (`"banco de dados"`) em uma cópia e mostre como `str.strip().str.title()` ou uma padronização evitariam um grupo separado.

## Fontes e leituras

- [Pandas — Group by](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [Pandas — Indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html)
- [Pandas — Missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados)
