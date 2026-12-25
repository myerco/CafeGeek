---
title: "Importando Pandas: Series e DataFrame"
excerpt: "Instale o hábito de importar pandas como pd, leia um CSV e inspecione Series e DataFrame com head, shape, info e describe."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 401
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "DataFrame"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é Pandas?

**Pandas** é a biblioteca de Python para trabalhar com dados tabulares. Ela oferece duas estruturas principais:

- **Series:** uma coluna de dados com índice, parecida com uma lista rotulada.
- **DataFrame:** uma tabela com linhas e colunas rotuladas, formada por Series.

Por convenção, importamos a biblioteca com o apelido `pd`:

```python
import pandas as pd
```

Essa convenção é tão comum que praticamente todo código de Ciência de Dados em Python usa `pd`.

## 2. Lendo um arquivo CSV

CSV (*Comma-Separated Values*) é um arquivo de texto com valores separados por vírgula. Para ler:

```python
from pathlib import Path
import pandas as pd

arquivo = Path("..") / "data" / "raw" / "desempenho_academico.csv"
df = pd.read_csv(arquivo)
```

O caminho acima supõe que o notebook está na pasta `notebooks/` e o CSV em `data/raw/`. Se o notebook estiver na raiz do projeto, use `Path("data") / "raw" / "desempenho_academico.csv"`.

Você pode baixar a base de exemplo aqui: [desempenho_academico.csv](/assets/files/ciencia-de-dados/desempenho_academico.csv).

## 3. Conhecendo o DataFrame

Execute as linhas abaixo em células separadas e observe cada saída:

```python
df.head()
```

Mostra as cinco primeiras linhas. Para ver as três primeiras:

```python
df.head(3)
```

Para as últimas linhas:

```python
df.tail()
```

Dimensões e nomes das colunas:

```python
print(df.shape)       # (10, 4): 10 linhas e 4 colunas
print(df.columns)     # nomes das colunas
```

Tipos e valores ausentes:

```python
df.info()
```

O método `info()` mostra a quantidade de linhas, as colunas, quantos valores não nulos existem e o tipo de cada coluna. Na base de exemplo, `aluno_id` e `frequencia` são inteiros, `nota` é decimal e `disciplina` é texto.

Resumo estatístico:

```python
df.describe().round(2)
```

`describe()` calcula contagem, média, desvio padrão, mínimo, quartis e máximo das colunas numéricas. Ele não mostra estatísticas de colunas de texto — para isso, use:

```python
df["disciplina"].value_counts()
```

Saída esperada na base de exemplo:

```text
disciplina
Banco de Dados    3
Estatistica       3
Programacao       2
Matematica        2
Name: count, dtype: int64
```

## 4. Selecionando uma coluna

Selecionar uma coluna retorna uma **Series**:

```python
notas = df["nota"]
print(type(notas))
print(notas.head())
```

Uma Series tem índice à esquerda e valores à direita. Você pode calcular estatísticas diretamente:

```python
print(notas.mean())
print(notas.max())
print(notas.min())
```

Média, máximo e mínimo das notas da base: **7,23**, **9,2** e **4,5**.

## 5. Criando um DataFrame do zero

Também é possível criar um DataFrame a partir de um dicionário:

```python
dados = {
    "disciplina": ["Banco de Dados", "Estatistica", "Programacao"],
    "nota": [8.5, 9.2, 7.0],
}
df_exemplo = pd.DataFrame(dados)
df_exemplo
```

As chaves do dicionário viram colunas; as listas viram os valores de cada coluna. As linhas recebem um índice numérico automático (0, 1, 2...).

## 6. Erros comuns

### FileNotFoundError

Se aparecer `FileNotFoundError`, o caminho está errado. Verifique com:

```python
print(Path.cwd())
```

E confirme se o arquivo existe e está na pasta indicada.

### Esquecer as aspas no nome da coluna

```python
df[nota]        # errado: tenta usar uma variável chamada nota
df["nota"]      # correto
```

### Confundir a função com o método

`pd.read_csv(...)` é uma função da biblioteca (recebe o caminho). `df.head()` é um método do DataFrame (usa o que já está em `df`).

### Deletar ou alterar a base original sem cópia

Nos próximos passos você vai modificar dados. Trabalhe com `df.copy()` para preservar a base original.

## Para praticar

1. Leia o CSV e exiba as três primeiras e as três últimas linhas.
2. Quantas linhas e colunas o DataFrame possui? Quais são os tipos das colunas?
3. Calcule a média, a mediana, o mínimo e o máximo da frequência.
4. Quantos estudantes existem por disciplina na base? Use `value_counts()`.
5. Crie um DataFrame com duas colunas (`cidade` e `populacao`) e três linhas inventadas.

## Resumo

- `import pandas as pd` é a convenção para importar a biblioteca.
- Series é uma coluna rotulada; DataFrame é uma tabela.
- `read_csv` lê arquivos; `head`, `shape`, `info` e `describe` ajudam na inspeção inicial.
- `value_counts` conta categorias; métodos estatísticos resumem colunas numéricas.

## Fontes e leituras

- [Pandas — 10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Pandas — IO tools (read_csv)](https://pandas.pydata.org/docs/user_guide/io.html)
- [Pandas — intro to data structures](https://pandas.pydata.org/docs/user_guide/dsintro.html)
