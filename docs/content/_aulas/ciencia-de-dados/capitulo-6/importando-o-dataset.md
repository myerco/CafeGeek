---
title: "Importando o dataset"
excerpt: "Prepare os dados com Pandas antes de plotar: leia o CSV, inspecione, agregue o que for necessário e escolha o gráfico adequado à pergunta."
categories:
  - "ciencia-de-dados"
  - "capitulo-6"
date: 2026-12-24T08:48:05-04:00
order: 602
tags:
  - "Ciência de Dados"
  - "Matplotlib"
  - "Pandas"
sidebar:
  nav: ciencia-de-dados
---

## 1. Antes do gráfico, os dados

Matplotlib desenha números; ele não sabe o que eles significam. Por isso, o primeiro passo é carregar e preparar os dados com Pandas. Um gráfico bonito feito com dados errados continua errado.

Nesta aula vamos preparar duas visões da base `desempenho_academico.csv`:

1. **Nota média por disciplina** — para comparar categorias com um gráfico de barras.
2. **Frequência × nota de cada estudante** — para investigar uma relação com um gráfico de dispersão.

## 2. Lendo e inspecionando

```python
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

caminho = Path("..") / "data" / "raw" / "desempenho_academico.csv"
df = pd.read_csv(caminho)

print(df.shape)
print(df.isna().sum())
print(df.head())
```

Antes de plotar, confirme:

- as colunas necessárias existem e têm os tipos esperados;
- valores ausentes foram tratados ou serão mostrados explicitamente;
- a quantidade de observações é suficiente para o gráfico fazer sentido;
- você entende a unidade de cada variável.

## 3. Preparando o resumo por disciplina

```python
resumo = (
    df.groupby("disciplina")
      .agg(alunos=("aluno_id", "count"), nota_media=("nota", "mean"))
      .round(2)
      .sort_values("nota_media", ascending=False)
)
resumo
```

Saída:

```text
                alunos  nota_media
disciplina
Banco de Dados       3        7.83
Programacao          2        7.50
Estatistica          3        7.17
Matematica           2        6.15
```

Agora temos dados prontos para um gráfico de barras. Se quiser exibir o tamanho da amostra no gráfico, crie rótulos:

```python
rotulos = [
    f"{disciplina} (n={alunos})"
    for disciplina, alunos in zip(resumo.index, resumo["alunos"])
]
print(rotulos)
```

```text
['Banco de Dados (n=3)', 'Programacao (n=2)', 'Estatistica (n=3)', 'Matematica (n=2)']
```

## 4. Preparando a visão de dispersão

```python
dados_grafico = df[["aluno_id", "frequencia", "nota"]].dropna()
dados_grafico.head()
```

Cada linha será um ponto no gráfico, com `frequencia` no eixo x e `nota` no eixo y. Aqui não agregamos: queremos ver a variação entre estudantes.

## 5. Dados ausentes

Se houver valores ausentes, você pode:

- remover as linhas incompletas para o gráfico específico com `dropna(subset=[...])`;
- imputar com uma regra documentada;
- plotar os pontos disponíveis e explicar no texto quantos foram omitidos.

O que não se deve fazer é preencher com zero por padrão: uma nota ausente não é nota zero, e isso distorceria o gráfico e as médias.

## 6. Escolhendo o gráfico

A escolha depende da pergunta e do tipo de variável:

| Pergunta | Variáveis | Gráfico sugerido |
|---|---|---|
| comparar médias entre disciplinas | categórica × numérica | barras |
| ver relação entre frequência e nota | numérica × numérica | dispersão |
| ver distribuição das notas | numérica | histograma ou boxplot |
| ver evolução no tempo | data × numérica | linha |
| ver composição de um total | categórica × numérica | barras empilhadas (com cautela) |

Para a nossa base:

- **barras:** comparar a nota média de quatro disciplinas. Como as barras partem do zero, a comparação de tamanhos é justa.
- **dispersão:** mostrar 10 estudantes como pontos e observar se frequência e nota caminham juntas.
- **histograma:** mostrar a distribuição das 10 notas, mas com tão poucos dados o formato depende muito dos intervalos escolhidos.

## 7. Separando exploração de apresentação

Durante a exploração, você pode gerar gráficos rápidos para entender os dados. Na apresentação, refaça os gráficos com:

- títulos e rótulos completos;
- ordem intencional das categorias;
- cores com significado;
- tamanho adequado para leitura;
- fonte dos dados e tamanho da amostra.

Isso evita publicar um gráfico de rascunho com eixo sem unidade ou título “sem título”.

## 8. Verificando os dados com um gráfico simples

Antes de investir em personalização, faça um gráfico exploratório:

```python
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(resumo.index, resumo["nota_media"])
ax.set_title("Nota média por disciplina")
plt.show()
```

Se o gráfico revelar algo estranho — uma disciplina com valor impossível, um grupo gigante e outro minúsculo — volte aos dados antes de continuar. Gráficos também são ferramentas de controle de qualidade.

## Para praticar

1. Leia o CSV e verifique se há valores ausentes em `nota` e `frequencia`.
2. Crie uma tabela com frequência média por disciplina e ordene da maior para a menor.
3. Crie uma tabela com a contagem de estudantes por disciplina e junte com a nota média (ex.: usando `agg`).
4. Para cada pergunta, indique o gráfico adequado: (a) relação entre nota e frequência; (b) comparação da nota média entre disciplinas; (c) distribuição das notas.
5. Explique por que não devemos preencher notas ausentes com zero.

## Resumo

- Prepare os dados antes de desenhar: leia, inspecione, trate ausentes e agregue quando necessário.
- Barras comparam categorias; dispersão mostra relações; histograma e boxplot mostram distribuição; linha mostra evolução.
- Use `n` (tamanho da amostra) junto com as estatísticas.
- Gráficos exploratórios ajudam a detectar problemas nos dados.

## Fontes e leituras

- [Pandas — chart visualization](https://pandas.pydata.org/docs/user_guide/visualization.html)
- [Matplotlib — plot types](https://matplotlib.org/stable/plot_types/index.html)
- [Matplotlib — quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
