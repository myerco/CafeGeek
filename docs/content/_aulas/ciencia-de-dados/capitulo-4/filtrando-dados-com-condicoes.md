---
title: "Filtrando dados com condições"
excerpt: "Crie máscaras booleanas no Pandas, combine condições com & e |, use isin, between, str.contains e query para selecionar registros."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 403
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "Filtros"
sidebar:
  nav: ciencia-de-dados
---

## 1. Como funciona um filtro?

Filtrar é selecionar linhas que satisfazem uma condição. No Pandas, uma comparação entre uma coluna e um valor gera uma **Series booleana** (`True`/`False`), chamada de máscara:

```python
import pandas as pd

df = pd.read_csv("../data/raw/desempenho_academico.csv")

mascara = df["nota"] >= 7
print(mascara)
```

Saída:

```text
0     True
1    False
2     True
3    False
4     True
5     True
6    False
7     True
8    False
9     True
Name: nota, dtype: bool
```

Ao colocar a máscara dentro de `df[...]`, apenas as linhas com `True` são mantidas:

```python
aprovados_nota = df[df["nota"] >= 7]
```

## 2. Combinando condições

Para exigir duas condições ao mesmo tempo, use `&` (E). Para pelo menos uma, use `|` (OU). Para negar, use `~`.

**Sempre coloque cada condição entre parênteses**, porque `&`, `|` e `~` têm precedência diferente dos operadores de comparação:

```python
filtro = (df["nota"] >= 7) & (df["frequencia"] >= 75)
df[filtro]
```

Na base fictícia, 6 estudantes atendem aos dois critérios.

Outros exemplos:

```python
# Nota alta OU frequência alta
df[(df["nota"] >= 9) | (df["frequencia"] >= 95)]

# Estudantes que não estão com nota abaixo de 7
df[~(df["nota"] < 7)]
```

### Erro comum: usar `and` e `or`

```python
df[(df["nota"] >= 7) and (df["frequencia"] >= 75)]   # ValueError
```

`and` e `or` tentam avaliar a Series inteira como um único booleano. Em Pandas, use `&` e `|` com parênteses.

## 3. Filtros por categoria

### `isin`

Seleciona linhas cujo valor pertence a uma lista:

```python
df[df["disciplina"].isin(["Programacao", "Matematica"])]
```

Retorna 4 linhas.

### `between`

Seleciona valores dentro de um intervalo (inclusive nas duas pontas):

```python
df[df["nota"].between(6, 8)]
```

### `str.contains`

Busca texto que contém um trecho. Use `na=False` para tratar valores ausentes como `False`:

```python
df[df["disciplina"].str.contains("Programa", case=False, na=False)]
```

## 4. Filtrando por texto exato

```python
df[df["disciplina"] == "Banco de Dados"]
```

Cuidado com espaços extras e maiúsculas/minúsculas: `"banco de dados"` não é igual a `"Banco de Dados"`. Se os dados estiverem sujos, normalize com `str.strip()` e `str.title()` antes de comparar — ou use `str.contains(..., case=False)`.

## 5. O método `query`

`query` permite escrever a condição como uma string:

```python
df.query("nota >= 7 and frequencia >= 75")
```

Saída:

```text
   aluno_id      disciplina  nota  frequencia
0      1001  Banco de Dados   8.5          92
2      1003     Estatistica   9.2          96
4      1005     Programacao   7.0          78
5      1006     Programacao   8.0          88
7      1008      Matematica   7.8          85
9      1010  Banco de Dados   9.0          98
```

Vantagens: legibilidade, principalmente com várias condições. Limitações: nomes de coluna com espaços exigem crases (`\`nome da coluna\``) e a string não é verificada antes da execução, então erros de digitação só aparecem ao rodar.

Para usar uma variável externa, prefixe com `@`:

```python
limite = 8
df.query("nota >= @limite")
```

## 6. Contando e conferindo resultados

```python
filtro = (df["nota"] >= 7) & (df["frequencia"] >= 75)
print(filtro.sum())       # 6
print(df[filtro].shape)   # (6, 4)
```

Você também pode encadear filtros:

```python
resultado = (
    df[df["disciplina"] != "Matematica"]
    .query("nota >= 7")
    .sort_values("nota", ascending=False)
)
```

Filtre antes de ordenar quando possível: além de mais legível, o resultado fica menor.

## 7. Cuidados com filtros

- `df[condicao]` retorna uma cópia; para modificar o resultado, use `.copy()`.
- Verifique se o filtro retornou linhas: um DataFrame vazio pode esconder erro de condição.
- Cuidado com a diferença entre `&` e `and`; entre `==` (comparação) e `=` (atribuição).
- Em textos, trate maiúsculas, espaços e acentos antes de comparar.

## Para praticar

1. Quantos estudantes têm frequência maior ou igual a 90?
2. Liste os estudantes de `Banco de Dados` com nota maior que 8.
3. Use `isin` para selecionar `Estatistica` e `Matematica`.
4. Use `between` para encontrar notas entre 6 e 8.
5. Reescreva o filtro de aprovação com `query` e compare com a versão de máscara booleana.
6. Encontre estudantes com nota abaixo de 7 **e** frequência abaixo de 75.

## Resumo

- Comparações geram máscaras booleanas; `df[mascara]` filtra linhas.
- Combine condições com `&`, `|` e `~`, sempre entre parênteses.
- `isin`, `between`, `str.contains` e `query` cobrem filtros comuns.
- Confira contagem e tipos de resultado; trate dados de texto antes de comparar.

## Fontes e leituras

- [Pandas — Indexing and selecting data: boolean indexing](https://pandas.pydata.org/docs/user_guide/indexing.html)
- [Pandas — Working with text data](https://pandas.pydata.org/docs/user_guide/text.html)
- [Pandas — query](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.query.html)
