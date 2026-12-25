---
title: "Adicionando cores"
excerpt: "Use cores com propósito no Matplotlib: paletas categóricas, destaque de dados, transparência, mapas de cor com barra de cores e acessibilidade."
categories:
  - "ciencia-de-dados"
  - "capitulo-6"
date: 2026-12-24T08:48:05-04:00
order: 605
tags:
  - "Ciência de Dados"
  - "Matplotlib"
  - "Cores"
sidebar:
  nav: ciencia-de-dados
---

## 1. Cor é informação, não decoração

Cores ajudam a:

- distinguir categorias;
- destacar o dado mais importante;
- representar uma terceira variável em um gráfico de dispersão;
- indicar situação ou alerta.

Mas cor em excesso distrai, e combinações com pouco contraste dificultam a leitura — especialmente para pessoas com daltonismo. A pergunta antes de escolher uma cor é: **o que esta cor está codificando?**

## 2. Cores nomeadas e códigos hexadecimais

Matplotlib aceita nomes comuns e códigos hexadecimais:

```python
ax.bar(["A", "B"], [10, 20], color="teal")
ax.bar(["A", "B"], [10, 20], color="#0f766e")
```

Também aceita tuplas RGB/RGBA, mas nomes e hexadecimais são mais legíveis. Uma paleta consistente no projeto evita que cada gráfico pareça pertencer a um relatório diferente.

## 3. Cores por categoria

```python
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(Path("..") / "data" / "raw" / "desempenho_academico.csv")

resumo = (
    df.groupby("disciplina")
      .agg(nota_media=("nota", "mean"))
      .round(2)
      .sort_values("nota_media", ascending=False)
)

cores = ["#0f766e", "#0ea5e9", "#f59e0b", "#8b5cf6"]

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(resumo.index, resumo["nota_media"], color=cores, edgecolor="white")
ax.set_title("Nota média por disciplina")
ax.set_ylabel("Nota média")
plt.show()
```

A lista de cores precisa ter o mesmo tamanho do número de barras, ou ser uma única cor. Se houver mais barras do que cores, o Matplotlib não cicla automaticamente uma lista fixa; nesse caso, use um ciclo de cores ou repita a paleta de forma intencional.

## 4. Destacando um dado

Em vez de colorir tudo, destaque apenas o que importa e deixe o restante em cinza:

```python
maior_media = resumo["nota_media"].idxmax()
cores_destaque = [
    "#0f766e" if disciplina == maior_media else "#cbd5e1"
    for disciplina in resumo.index
]

fig, ax = plt.subplots(figsize=(8, 4))
barras = ax.bar(
    resumo.index,
    resumo["nota_media"],
    color=cores_destaque,
    edgecolor="white",
)
ax.bar_label(barras, fmt="%.2f", padding=3)
ax.set_title("Nota média por disciplina — destaque para a maior média")
ax.set_ylabel("Nota média")
ax.set_ylim(0, 10)
plt.show()
```

A cor agora codifica “maior média” e o restante fica visualmente secundário. Se o destaque não for óbvio, explique-o no título ou em uma anotação.

## 5. Transparência com `alpha`

`alpha` controla a opacidade (0 = transparente, 1 = opaco):

```python
ax.bar(["A", "B", "C"], [5, 7, 6], color="#0ea5e9", alpha=0.7)
```

Transparência é útil para sobrepor séries em gráficos de dispersão ou histogramas, mas cuidado: em barras, `alpha` baixo pode reduzir o contraste com o fundo e dificultar a leitura.

## 6. Mapa de cor em dispersão

Quando cada ponto tem um valor numérico adicional, podemos usar um mapa de cor (*colormap*) e uma barra de cores:

```python
fig, ax = plt.subplots(figsize=(7, 5))

pontos = ax.scatter(
    df["frequencia"],
    df["nota"],
    c=df["nota"],
    cmap="viridis",
    s=80,
    edgecolor="white",
)

fig.colorbar(pontos, ax=ax, label="Nota")

ax.set_title("Frequência × nota — cor representa a nota")
ax.set_xlabel("Frequência (%)")
ax.set_ylabel("Nota")
plt.show()
```

Quando usar `c=df["nota"]`, a cor passa a representar a mesma variável do eixo y — útil para reforçar, mas redundante. Em outros casos, a cor pode representar uma terceira variável, como frequência ou grupo.

Escolha do mapa de cor:

- **sequencial** (ex.: `viridis`, `Blues`) para valores do menor ao maior;
- **divergente** (ex.: `RdBu`) para valores ao redor de um ponto neutro;
- **qualitativo** para categorias sem ordem.

`viridis` é uma opção segura: tem boa percepção em escala de cinza e é amigável para daltonismo.

## 7. Cores que representam situação

Em vez de deixar o leitor adivinhar, associe cores a significados estáveis no projeto:

| Situação | Cor sugerida | Significado |
|---|---|---|
| Aprovado | verde-azulado | atende aos critérios |
| Revisar | âmbar | precisa de atenção |
| Sem dado | cinza | ausência de informação |

Se a cor representar situação, mantenha a mesma convenção em todos os gráficos. Evite usar vermelho e verde como único diferenciador; combine com rótulos, formas de marcador (`o`, `s`, `^`) ou estilos de linha (`-`, `--`).

## 8. Acessibilidade e paleta

Boas práticas:

- use contraste suficiente entre elementos e fundo;
- não codifique informação apenas por cor;
- prefira paletas testadas para daltonismo;
- ordene as cores junto com as categorias;
- destaque com intensidade e não com muitas matizes ao mesmo tempo;
- verifique a figura em escala de cinza.

O Matplotlib oferece mapas de cor como `viridis`, `cividis` e `Blues`. Para paletas categóricas, você pode usar as cores do projeto ou bibliotecas especializadas, como o pacote `colorblind`/`Okabe-Ito`, desde que adicionadas conscientemente às dependências.

## Para praticar

1. Refaça o gráfico de barras com uma paleta categórica e depois com destaque apenas para a maior média. Qual comunica melhor?
2. Crie um gráfico de dispersão em que a cor represente a frequência e a nota esteja no eixo y. Adicione barra de cores.
3. Use transparência para sobrepor dois histogramas ilustrativos.
4. Explique por que verde/vermelho sem outros indicadores é problemático para acessibilidade.
5. Escolha uma paleta para codificar “Aprovado” e “Revisar” e justifique.

## Resumo

- Cor deve codificar algo: categoria, grandeza, destaque ou situação.
- Use paletas consistentes e hexadecimais legíveis; destaque com moderação.
- `alpha` controla transparência; `cmap` + `fig.colorbar` representam uma variável numérica por cor.
- Acessibilidade exige contraste e não depender exclusivamente da cor.

## Fontes e leituras

- [Matplotlib — specifying colors](https://matplotlib.org/stable/users/explain/colors/colors.html)
- [Matplotlib — choosing colormaps](https://matplotlib.org/stable/users/explain/colors/colormaps.html)
- [Matplotlib — API: Axes.scatter](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html)
- [Matplotlib — colorbar](https://matplotlib.org/stable/api/colorbar_api.html)
