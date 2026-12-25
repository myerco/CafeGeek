---
title: "Criando gráficos"
excerpt: "Crie gráficos de barras, linha, histograma, dispersão e caixa com Matplotlib usando o estilo orientado a objetos e a base de desempenho acadêmico."
categories:
  - "ciencia-de-dados"
  - "capitulo-6"
date: 2026-12-24T08:48:05-04:00
order: 603
tags:
  - "Ciência de Dados"
  - "Matplotlib"
  - "Gráficos"
sidebar:
  nav: ciencia-de-dados
---

## 1. Preparando o notebook

```python
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(Path("..") / "data" / "raw" / "desempenho_academico.csv")

resumo = (
    df.groupby("disciplina")
      .agg(alunos=("aluno_id", "count"), nota_media=("nota", "mean"))
      .round(2)
      .sort_values("nota_media", ascending=False)
)
```

Todos os exemplos usam `fig, ax = plt.subplots()`, o estilo orientado a objetos.

## 2. Gráfico de barras

Ideal para comparar valores entre categorias.

```python
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(resumo.index, resumo["nota_media"])
ax.set_title("Nota média por disciplina (dados fictícios)")
ax.set_ylabel("Nota média")
plt.show()
```

Para barras horizontais, use `barh` e inverta a ordem se quiser a maior no topo:

```python
fig, ax = plt.subplots(figsize=(8, 3.5))
dados = resumo.sort_values("nota_media")
ax.barh(dados.index, dados["nota_media"])
ax.set_xlabel("Nota média")
ax.set_title("Nota média por disciplina")
plt.show()
```

Barras devem começar do zero para não distorcer a comparação. Com dados fictícios e grupos de 2–3 estudantes, o título deve deixar claro que é uma amostra pequena.

## 3. Gráfico de linha

Usado para mostrar evolução ao longo de uma sequência, especialmente o tempo.

```python
meses = ["Fev", "Mar", "Abr", "Mai"]
notas_turma = [6.4, 6.8, 7.1, 7.5]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(meses, notas_turma, marker="o")
ax.set_title("Evolução ilustrativa da nota média")
ax.set_xlabel("Mês")
ax.set_ylabel("Nota média")
plt.show()
```

Não use linha para categorias sem ordem natural, como disciplinas, a menos que exista uma sequência que faça sentido. Para comparar disciplinas, barras comunicam melhor.

## 4. Histograma

Mostra a distribuição de uma variável numérica dividindo os valores em intervalos (bins).

```python
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df["nota"], bins=5, edgecolor="white")
ax.set_title("Distribuição das notas (n = 10)")
ax.set_xlabel("Nota")
ax.set_ylabel("Quantidade de estudantes")
plt.show()
```

O número de bins altera bastante a aparência, especialmente com 10 observações. Experimente `bins=3`, `bins=5` e `bins=10` e observe como o mesmo conjunto de dados pode parecer diferente. Em relatórios, informe a escolha.

## 5. Gráfico de dispersão

Mostra a relação entre duas variáveis numéricas; cada ponto é uma observação.

```python
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(df["frequencia"], df["nota"])
ax.set_title("Frequência × nota (n = 10)")
ax.set_xlabel("Frequência (%)")
ax.set_ylabel("Nota")
plt.show()
```

Na base de exemplo, os pontos parecem seguir uma tendência positiva: frequências maiores tendem a acompanhar notas maiores. Com 10 pontos, não podemos afirmar causalidade nem generalizar.

## 6. Boxplot

Resume a distribuição por meio da mediana, dos quartis e de possíveis valores atípicos.

```python
fig, ax = plt.subplots(figsize=(7, 4))
ax.boxplot(df["nota"])
ax.set_title("Distribuição das notas")
ax.set_ylabel("Nota")
plt.show()
```

Com apenas 10 valores, o boxplot é mais útil para perceber a dispersão geral do que para detectar outliers com segurança. Para comparar disciplinas, seria necessário agrupar os dados por disciplina e gerar um boxplot para cada grupo.

## 7. Boxplot por disciplina

Para comparar distribuições entre grupos, o Pandas oferece um atalho que usa Matplotlib:

```python
fig, ax = plt.subplots(figsize=(8, 4))
df.boxplot(column="nota", by="disciplina", ax=ax, rot=15)
ax.set_title("Nota por disciplina")
ax.set_xlabel("Disciplina")
ax.set_ylabel("Nota")
fig.suptitle("")
plt.show()
```

O `fig.suptitle("")` remove o título automático gerado pelo Pandas, evitando dois títulos. Com 2 ou 3 observações por grupo, os boxplots são apenas ilustrativos.

## 8. Comparando os tipos

| Gráfico | Use quando | Evite quando |
|---|---|---|
| barras | comparar categorias | séries temporais contínuas |
| linha | mostrar evolução ordenada | categorias sem ordem |
| histograma | ver distribuição de uma variável | poucos dados sem explicação |
| dispersão | ver relação entre duas numéricas | muitas categorias sem legenda |
| boxplot | comparar dispersão entre grupos | amostras muito pequenas sem ressalva |

Independentemente do tipo, comece simples: desenhe os dados, olhe o resultado e só depois acrescente refinamentos.

## Para praticar

1. Crie um gráfico de barras com a frequência média por disciplina.
2. Crie uma linha ilustrativa com as notas médias de uma turma em quatro bimestres.
3. Faça um histograma das frequências com `bins=4` e depois com `bins=8`. O que muda?
4. Faça um gráfico de dispersão entre `frequencia` e `nota`. Há algum ponto claramente separado dos demais?
5. Explique quando usar barras em vez de linha.

## Resumo

- Use `fig, ax = plt.subplots()` e métodos do `ax` para desenhar.
- `bar`/`barh` comparam categorias; `plot` mostra evolução; `hist` mostra distribuição; `scatter` mostra relação; `boxplot` resume dispersão.
- A escolha do gráfico depende da pergunta e dos tipos de variável.
- Com amostras pequenas, explicite o tamanho e evite conclusões fortes.

## Fontes e leituras

- [Matplotlib — plot types](https://matplotlib.org/stable/plot_types/index.html)
- [Matplotlib — quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Matplotlib — API: Axes.bar](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html)
- [Matplotlib — API: Axes.scatter](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html)
