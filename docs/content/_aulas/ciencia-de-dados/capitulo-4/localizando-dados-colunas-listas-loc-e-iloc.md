---
title: "Localizando dados: colunas, listas, loc e iloc"
excerpt: "Selecione colunas e linhas com Pandas usando listas de colunas, loc por rótulo e iloc por posição, e entenda as diferenças."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 402
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "Indexação"
sidebar:
  nav: ciencia-de-dados
---

## 1. Retomando o DataFrame

Continuamos com a base `desempenho_academico.csv`:

```python
import pandas as pd

df = pd.read_csv("../data/raw/desempenho_academico.csv")
```

Cada linha tem um **rótulo de índice** (à esquerda, 0 a 9) e um **nome de coluna** (`aluno_id`, `disciplina`, `nota`, `frequencia`). Existem duas formas principais de selecionar dados:

- **Por rótulo:** usando os nomes das colunas e os rótulos do índice.
- **Por posição:** usando a ordem numérica (primeira linha, segunda coluna etc.).

## 2. Selecionando uma coluna

```python
df["nota"]
```

Retorna uma Series. Para selecionar várias colunas, passe uma **lista** com os nomes:

```python
df[["aluno_id", "disciplina", "nota"]]
```

Atenção à diferença:

```python
df["nota"]                    # Series
df[["nota"]]                  # DataFrame com uma coluna
df[["aluno_id", "nota"]]      # DataFrame com duas colunas
```

Dois colchetes externos + lista interna = subconjunto de colunas.

## 3. Fatiando linhas com colchetes

```python
df[0:3]
```

Retorna as linhas de posição 0, 1 e 2 (o fim é exclusivo). É um fatiamento por posição, útil para uma olhada rápida, mas pouco expressivo quando você precisa combinar linhas e colunas.

## 4. `.loc`: seleção por rótulo

`.loc` usa os rótulos do índice e os nomes das colunas:

```python
df.loc[0]                              # linha cujo índice é 0
df.loc[0, "nota"]                      # interseção linha 0, coluna nota
df.loc[0:2, ["disciplina", "nota"]]    # linhas 0 a 2 (inclusive o 2)
df.loc[:, ["aluno_id", "nota"]]        # todas as linhas, duas colunas
```

No `.loc`, o limite final do fatiamento **é incluído**. `df.loc[0:2]` traz 0, 1 e 2.

As condições também funcionam com `.loc`:

```python
df.loc[df["nota"] >= 8, ["aluno_id", "disciplina", "nota"]]
```

## 5. `.iloc`: seleção por posição

`.iloc` usa posições inteiras, independentemente dos rótulos:

```python
df.iloc[0]                 # primeira linha
df.iloc[0, 2]              # primeira linha, terceira coluna (posição 2)
df.iloc[0:3, 0:2]          # linhas 0, 1, 2 e colunas 0, 1
df.iloc[[0, 3, 5], [0, 2]]
```

No `.iloc`, o limite final **não** é incluído. `df.iloc[0:3]` traz as posições 0, 1 e 2; `df.iloc[:, 0:2]` traz as duas primeiras colunas.

## 6. `loc` × `iloc` na prática

| Critério | `.loc` | `.iloc` |
|---|---|---|
| Referência | rótulos (nomes/índices) | posições inteiras |
| Fim do slice | incluído | excluído |
| Exemplo de linha | `df.loc[0]` | `df.iloc[0]` |
| Exemplo de coluna | `df.loc[:, "nota"]` | `df.iloc[:, 2]` |
| Uso típico | filtros e nomes de colunas | primeira/última linha, posições |

Se você mudar o índice para `aluno_id`, o `.loc` passa a usar os IDs:

```python
df_alunos = df.set_index("aluno_id")
df_alunos.loc[1003, "nota"]     # 9.2
```

Repare que `set_index` retorna um novo DataFrame; `df` original permanece com o índice numérico.

## 7. Acesso escalar: `at` e `iat`

Para um único valor, existem métodos mais diretos:

```python
df.at[0, "disciplina"]     # por rótulo -> "Banco de Dados"
df.iat[0, 1]               # por posição -> "Banco de Dados"
```

São úteis em loops ou atualizações pontuais, mas para análise vetorizada prefira `.loc`.

## 8. Erros comuns

- esquecer a vírgula em `df.loc[0, "nota"]` e escrever `df.loc[0]["nota"]` (funciona, mas é menos direto e mais lento);
- usar `df.iloc["nota"]` (posição não aceita texto);
- misturar `.loc` com posições numéricas quando o índice não é numérico — nesse caso, `df.loc[3]` busca o rótulo 3, não a quarta linha;
- acreditar que `df.loc[0:2]` traz apenas 0 e 1 (o fim é incluído).

## Para praticar

1. Selecione apenas as colunas `aluno_id` e `frequencia` usando uma lista.
2. Use `.loc` para obter a linha de índice 4 e mostrar apenas a disciplina e a nota.
3. Use `.iloc` para obter as três primeiras linhas e as duas primeiras colunas.
4. Qual a diferença entre `df.loc[0:2]` e `df.iloc[0:2]`? Quantas linhas cada um retorna?
5. Defina `aluno_id` como índice e recupere a nota do aluno 1007 com `.loc`.

## Resumo

- `df["coluna"]` retorna Series; `df[["col"]]` retorna DataFrame.
- `.loc` seleciona por rótulo e inclui o fim do slice.
- `.iloc` seleciona por posição e exclui o fim do slice.
- `set_index` altera os rótulos das linhas e facilita buscas por identificador.

## Fontes e leituras

- [Pandas — Indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html)
- [Pandas — 10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Pandas — API: DataFrame.loc](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.loc.html)
- [Pandas — API: DataFrame.iloc](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iloc.html)
