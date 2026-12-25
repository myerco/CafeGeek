---
title: "Modificando dados e criando colunas condicionais"
excerpt: "Renomeie, remova, trate valores ausentes e crie colunas condicionais com loc, np.where e np.select sem alterar a base original."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 406
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "Transformação"
sidebar:
  nav: ciencia-de-dados
---

## 1. Trabalhe com uma cópia

Modificar dados exige cuidado para não alterar a base de referência. Comece sempre com:

```python
import numpy as np
import pandas as pd

df = pd.read_csv("../data/raw/desempenho_academico.csv")
df_mod = df.copy()
```

`copy()` cria uma cópia independente. Assim, se algo sair errado em `df_mod`, a base original em `df` continua intacta.

## 2. Renomear e remover colunas

```python
df_mod = df_mod.rename(columns={"frequencia": "frequencia_pct"})
```

O dicionário tem o formato `nome_antigo: nome_novo`. Para remover uma coluna:

```python
df_mod = df_mod.drop(columns=["aluno_id"])
```

Para remover linhas duplicadas:

```python
df_mod = df_mod.drop_duplicates()
```

Esses métodos retornam uma nova estrutura. Atribua o resultado a uma variável para guardar a mudança.

## 3. Tipos e valores ausentes

Para converter tipos:

```python
df_mod["frequencia_pct"] = df_mod["frequencia_pct"].astype(float)
```

Em bases reais, é comum encontrar valores ausentes. Para demonstrar, vamos inserir um ausente em uma cópia:

```python
df_mod.loc[df_mod["aluno_id"] == 1001, "nota"] = np.nan
df_mod.loc[df_mod["aluno_id"] == 1001, ["aluno_id", "nota"]]
```

Saída (linha do aluno 1001 com nota ausente):

```text
   aluno_id  nota
0      1001   NaN
```

Opções de tratamento:

```python
df_mod["nota"].isna().sum()                  # conta ausentes
df_mod["nota"].dropna().mean()               # calcula ignorando ausentes
df_mod["nota"] = df_mod["nota"].fillna(df_mod["nota"].mean())  # preenche com a média
```

Remover linhas ausentes com `df_mod.dropna(subset=["nota"])` é adequado quando o registro incompleto não serve. Preencher com a média é uma decisão que **reduz a variabilidade** e deve ser justificada — nunca aplicada automaticamente sem avaliar o contexto.

## 4. Criando uma coluna condicional com `np.where`

A regra do DataLab para situação é: **aprovado se nota ≥ 7 e frequência ≥ 75%**. Com `np.where(condição, valor_se_verdadeiro, valor_se_falso)`:

```python
df_mod = df.copy()

aprovado = (df_mod["nota"] >= 7) & (df_mod["frequencia"] >= 75)
df_mod["situacao"] = np.where(aprovado, "Aprovado", "Revisar")

df_mod[["aluno_id", "disciplina", "nota", "frequencia", "situacao"]]
```

Contagem:

```python
df_mod["situacao"].value_counts()
```

Saída:

```text
situacao
Aprovado    6
Revisar     4
Name: count, dtype: int64
```

`np.where` é adequado para duas saídas. Quando há três ou mais casos, `np.select` fica mais legível.

## 5. Várias condições com `np.select`

Separe os casos em uma lista de condições e outra de escolhas:

```python
condicoes = [
    (df_mod["nota"] >= 7) & (df_mod["frequencia"] >= 75),
    (df_mod["nota"] >= 7) & (df_mod["frequencia"] < 75),
    (df_mod["nota"] < 7) & (df_mod["frequencia"] >= 75),
]
escolhas = [
    "Aprovado",
    "Revisar frequência",
    "Revisar nota",
]
df_mod["situacao_detalhada"] = np.select(
    condicoes, escolhas, default="Revisar ambos"
)

df_mod["situacao_detalhada"].value_counts()
```

As condições são avaliadas em ordem; a primeira verdadeira vence. `default` cobre o caso em que nenhuma condição é verdadeira.

## 6. Atualizando valores com `.loc`

Para alterar apenas linhas que atendem a uma condição:

```python
df_mod.loc[df_mod["frequencia"] < 75, "observacao"] = "Frequência abaixo de 75%"
```

Ou criar uma coluna inteira com valor padrão e sobrescrever os casos:

```python
df_mod["destaque"] = "Não"
df_mod.loc[df_mod["nota"] >= 9, "destaque"] = "Sim"
```

Evite atribuições encadeadas como `df_mod[df_mod["nota"] >= 9]["destaque"] = "Sim"`. Elas podem modificar uma cópia temporária e gerar o aviso `SettingWithCopyWarning`. Use `.loc[linhas, coluna]`.

## 7. Coluna derivada com cálculo

```python
df_mod["nota_arredondada"] = df_mod["nota"].round(0).astype(int)
df_mod["frequencia_fracao"] = df_mod["frequencia"] / 100
```

Operações entre colunas são vetorizadas, ou seja, aplicadas linha a linha sem a necessidade de um `for`.

## 8. Documente as decisões

Toda transformação deve ser explicável:

- Por que remover esta coluna?
- Por que preencher ausentes com a média em vez de remover?
- Qual regra de negócio define “Aprovado”?
- Quem definiu o ponto de corte 7 e 75%?

Em um projeto real, essas decisões vão para o notebook ou README. Sem justificativa, uma transformação vira um número mágico difícil de defender.

## Para praticar

1. Crie uma cópia do DataFrame, renomeie `nota` para `nota_final` e remova a coluna `aluno_id`.
2. Crie a coluna `situacao` com `np.where`, usando nota ≥ 7 e frequência ≥ 75.
3. Crie uma coluna `faixa_frequencia` com `np.select`: “Baixa” (< 75), “Média” (75 a 89) e “Alta” (≥ 90).
4. Insira um valor ausente na nota de um estudante em uma cópia, preencha com a mediana ou remova a linha, e explique sua escolha.
5. Por que `df[df["nota"] >= 9]["destaque"] = "Sim"` é problemático?

## Resumo

- Trabalhe com `copy()` para preservar a base original.
- `rename`, `drop`, `astype`, `fillna` e `dropna` transformam colunas e linhas.
- `np.where` cria colunas condicionais de dois casos; `np.select`, de vários casos.
- Use `.loc` para atualizações condicionais e documente as regras de negócio.

## Fontes e leituras

- [Pandas — Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [NumPy — np.where](https://numpy.org/doc/stable/reference/generated/numpy.where.html)
- [NumPy — np.select](https://numpy.org/doc/stable/reference/generated/numpy.select.html)
- [Pandas — Indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html)
