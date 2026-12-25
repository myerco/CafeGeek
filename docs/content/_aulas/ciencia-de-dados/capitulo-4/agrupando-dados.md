---
title: "Agrupando dados"
excerpt: "Use groupby para dividir os dados em grupos, calcular métricas com agg e comparar disciplinas com médias, contagens e somas."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 405
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "Groupby"
sidebar:
  nav: ciencia-de-dados
---

## 1. Dividir, aplicar e combinar

Muitas perguntas são comparações entre grupos: “qual disciplina tem a maior média?”, “quantos estudantes há em cada situação?”, “qual é a frequência média por curso?”.

O `groupby` segue a lógica **split-apply-combine**:

1. **Dividir** as linhas em grupos segundo uma ou mais colunas.
2. **Aplicar** uma função ou agregação a cada grupo.
3. **Combinar** os resultados em uma nova tabela.

```python
import pandas as pd

df = pd.read_csv("../data/raw/desempenho_academico.csv")

df.groupby("disciplina")["nota"].mean()
```

Saída:

```text
disciplina
Banco de Dados    7.833333
Estatistica       7.166667
Matematica        6.150000
Programacao       7.500000
Name: nota, dtype: float64
```

As disciplinas viraram o índice do resultado; os valores são as médias de cada grupo.

## 2. Várias métricas com `agg`

`agg` permite calcular mais de uma estatística de uma vez:

```python
resumo = df.groupby("disciplina")["nota"].agg(["count", "mean", "min", "max"]).round(2)
resumo
```

Saída:

```text
                count  mean  min  max
disciplina
Banco de Dados      3  7.83  6.0  9.0
Estatistica         3  7.17  5.5  9.2
Matematica          2  6.15  4.5  7.8
Programacao         2  7.50  7.0  8.0
```

Em uma frase: cada disciplina tem entre 2 e 3 estudantes; Banco de Dados tem a maior média (7,83) e Matemática a menor (6,15). No entanto, os grupos são muito pequenos.

## 3. Agregações nomeadas

Para escolher nomes mais claros e agregar colunas diferentes, use o formato de tuplas:

```python
resumo = (
    df.groupby("disciplina")
      .agg(
          alunos=("aluno_id", "count"),
          media_nota=("nota", "mean"),
          nota_minima=("nota", "min"),
          freq_media=("frequencia", "mean"),
      )
      .round(2)
)
resumo
```

Saída:

```text
                alunos  media_nota  nota_minima  freq_media
disciplina
Banco de Dados       3        7.83          6.0       90.00
Estatistica          3        7.17          5.5       84.67
Matematica           2        6.15          4.5       72.50
Programacao          2        7.50          7.0       83.00
```

Cada nova coluna recebe um nome descritivo. Isso facilita usar o resultado em gráficos e relatórios.

## 4. Ordenando o resultado

O resultado do `groupby` é um DataFrame comum. Para ordenar pela média:

```python
resumo.sort_values("media_nota", ascending=False)
```

Se quiser que a disciplina volte a ser uma coluna comum, em vez de índice:

```python
resumo.reset_index()
```

O parâmetro `as_index=False` no `groupby` faz isso diretamente:

```python
df.groupby("disciplina", as_index=False)["nota"].mean().round(2)
```

## 5. Agrupando por mais de uma coluna

Basta passar uma lista de colunas. Cada combinação única forma um grupo, e o resultado ganha um índice com múltiplos níveis:

```python
df.groupby(["disciplina", "aluno_id"])["nota"].sum().head(6)
```

Na base de exemplo, cada combinação de disciplina e aluno é única, então esse agrupamento não resume nada — ele serve apenas para visualizar a sintaxe. Na prática, agrupamos por colunas categóricas, como `disciplina` e `situacao` (criada na aula 4.6):

```python
df_com_situacao = df.copy()
df_com_situacao["situacao"] = (
    (df_com_situacao["nota"] >= 7).map({True: "Nota alta", False: "Nota baixa"})
)
df_com_situacao.groupby(["disciplina", "situacao"])["aluno_id"].count()
```

## 6. Outras agregações úteis

| Função | Pergunta que responde |
|---|---|
| `count` | quantos valores não nulos? |
| `size` | quantas linhas no grupo? |
| `sum` | qual o total? |
| `mean` | qual a média? |
| `median` | qual a mediana? |
| `min` / `max` | extremos |
| `std` | dispersão (desvio padrão) |

Exemplo com `size`, que conta linhas inclusive com valores ausentes:

```python
df.groupby("disciplina").size()
```

Na base de exemplo, os resultados são iguais aos de `count`, mas em bases com nulos eles podem diferir.

## 7. Interpretando grupos pequenos

O resultado numérico é fácil; a interpretação exige cuidado. Na base:

- Matemática tem 2 estudantes; a média de 6,15 é a menor.
- Se um dos estudantes tivesse nota 8,5 em vez de 4,5, a média subiria para 8,15.
- Portanto, não é seguro afirmar que “Matemática tem pior desempenho” de forma geral. A conclusão válida é descritiva: “nesta amostra fictícia de 10 estudantes, Matemática apresentou a menor média”.

Sempre informe o tamanho de cada grupo junto com a estatística.

## 8. Erros comuns

- esquecer de selecionar a coluna numérica e tentar agregar texto;
- usar `count` achando que ele conta linhas nulas (ele conta valores não nulos);
- não ordenar o resultado e ler a tabela em ordem alfabética como se fosse ranking;
- interpretar médias de grupos pequenos como se fossem conclusões populacionais;
- salvar o `groupby` sem atribuir o resultado a uma variável.

## Para praticar

1. Calcule a frequência média por disciplina e ordene da maior para a menor.
2. Crie uma tabela com alunos (contagem), média, mínimo e máximo da nota por disciplina, usando nomes de coluna em português.
3. Qual disciplina possui a maior frequência média? Quantos estudantes há nela?
4. Use `size()` e `count()` em uma coluna com valores ausentes criados por você e explique a diferença.

## Resumo

- `groupby` divide os dados, aplica uma função e combina os resultados.
- `agg` calcula várias métricas; agregações nomeadas deixam a tabela clara.
- O resultado é um DataFrame comum, que pode ser ordenado e resetado.
- Tamanho do grupo importa na interpretação; evite generalizar amostras pequenas.

## Fontes e leituras

- [Pandas — Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [Pandas — API: DataFrame.groupby](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html)
- [Pandas — API: DataFrame.agg](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.agg.html)
