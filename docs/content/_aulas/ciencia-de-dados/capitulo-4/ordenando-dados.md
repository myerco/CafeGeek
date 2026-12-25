---
title: "Ordenando dados"
excerpt: "Ordene DataFrames com sort_values por uma ou várias colunas, controle a direção, trate valores ausentes e use nlargest e nsmallest."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 404
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "Ordenação"
sidebar:
  nav: ciencia-de-dados
---

## 1. Ordenar para comparar

Ordenar é colocar as linhas em uma sequência que facilite a leitura. Em uma tabela de notas, ordenar do maior para o menor permite identificar rapidamente os melhores desempenhos; do menor para o maior, os casos que precisam de atenção.

```python
import pandas as pd

df = pd.read_csv("../data/raw/desempenho_academico.csv")

df.sort_values("nota")
```

Sem argumentos adicionais, `sort_values` ordena em ordem crescente:

```text
   aluno_id      disciplina  nota  frequencia
6      1007      Matematica   4.5          60
3      1004     Estatistica   5.5          68
1      1002  Banco de Dados   6.0          80
...
2      1003     Estatistica   9.2          96
```

Repare que o índice original (6, 3, 1, ...) acompanha as linhas. A ordem foi alterada, mas os dados continuam os mesmos.

## 2. Ordem decrescente

```python
df.sort_values("nota", ascending=False).head(3)
```

Saída:

```text
   aluno_id      disciplina  nota  frequencia
2      1003     Estatistica   9.2          96
9      1010  Banco de Dados   9.0          98
0      1001  Banco de Dados   8.5          92
```

`axis=0` é o padrão (ordena linhas). Para ordenar colunas por nome, usa-se `axis=1`, algo raro na prática.

## 3. Ordenando por várias colunas

Em caso de empate na primeira coluna, a segunda define a ordem:

```python
df.sort_values(
    by=["disciplina", "nota"],
    ascending=[True, False]
)
```

Isso significa:

- `disciplina` em ordem alfabética crescente (`True`);
- dentro de cada disciplina, `nota` da maior para a menor (`False`).

Assim, os estudantes de Banco de Dados aparecem juntos, ordenados da nota 9,0 para 6,0.

## 4. Reindexando depois da ordenação

Depois de ordenar, os índices ficam embaralhados (2, 9, 0...). Se quiser um índice novo, de 0 até n−1, sem criar uma coluna extra:

```python
ordenado = df.sort_values("nota", ascending=False).reset_index(drop=True)
```

Sem `drop=True`, o índice antigo vira uma coluna chamada `index`. Em versões recentes do Pandas, também existe:

```python
ordenado = df.sort_values("nota", ascending=False, ignore_index=True)
```

Ambas as formas retornam um novo DataFrame; `df` continua inalterado.

## 5. Posição de valores ausentes

Se a coluna tiver valores `NaN`, você decide onde eles aparecem:

```python
df.sort_values("nota", na_position="first")   # ausentes no topo
df.sort_values("nota", na_position="last")    # ausentes no fim (padrão)
```

Na base de exemplo não há ausentes, então esse parâmetro não altera a saída — mas é importante em bases reais.

## 6. Maiores e menores valores

Para pegar apenas os extremos, use `nlargest` e `nsmallest`:

```python
df.nlargest(3, "nota")
df.nsmallest(2, "frequencia")
```

Eles são equivalentes a ordenar e pegar as primeiras linhas, mas deixam a intenção explícita e costumam ser mais eficientes.

```python
df.nsmallest(3, "nota")[["aluno_id", "disciplina", "nota"]]
```

Saída:

```text
   aluno_id      disciplina  nota
6      1007      Matematica   4.5
3      1004     Estatistica   5.5
1      1002  Banco de Dados   6.0
```

## 7. Ordenar sem modificar o original

Métodos de ordenação retornam uma nova estrutura. Se você escrever:

```python
df.sort_values("nota")          # o resultado é exibido, mas df não muda
```

`df` permanece na ordem original. Para guardar o resultado:

```python
df_ordenado = df.sort_values("nota")
```

Evite o antigo `inplace=True`: ele dificulta o encadeamento e foi desencorajado nas versões mais recentes do Pandas. Prefira atribuir o resultado a uma nova variável.

## 8. Ordenação faz parte da análise

Ordenar ajuda a:

- identificar extremos e possíveis outliers;
- apresentar rankings;
- preparar dados para gráficos de barras;
- conferir se os filtros retornaram o esperado.

Mas lembre: uma lista ordenada não é uma conclusão. Os três menores notas da base fictícia são de estudantes diferentes, em disciplinas diferentes. Com 10 registros, qualquer ranking é frágil.

## Para praticar

1. Ordene o DataFrame pela frequência, da maior para a menor, e mostre os cinco primeiros.
2. Ordene por disciplina (A–Z) e, dentro de cada uma, por frequência decrescente.
3. Use `nlargest` para encontrar as duas maiores notas e `nsmallest` para a menor frequência.
4. Depois de ordenar por nota, resete o índice sem criar coluna extra.
5. Explique por que `df.sort_values("nota")` sozinho não altera `df`.

## Resumo

- `sort_values` ordena por uma ou várias colunas.
- `ascending` controla a direção; `na_position`, o lugar dos ausentes.
- `reset_index(drop=True)` ou `ignore_index=True` criam um índice novo.
- `nlargest` e `nsmallest` obtêm os extremos diretamente.
- Métodos de ordenação retornam novas estruturas; salve o resultado em uma variável.

## Fontes e leituras

- [Pandas — sort_values](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html)
- [Pandas — nlargest](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.nlargest.html)
- [Pandas — 10 minutes to pandas: sorting](https://pandas.pydata.org/docs/user_guide/10min.html)
