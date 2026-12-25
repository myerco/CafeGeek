---
title: "Adicionando legendas e rótulos"
excerpt: "Adicione contexto aos gráficos com títulos, rótulos de eixos, ticks, grades, legendas, anotações e descrições acessíveis."
categories:
  - "ciencia-de-dados"
  - "capitulo-6"
date: 2026-12-24T08:48:05-04:00
order: 604
tags:
  - "Ciência de Dados"
  - "Matplotlib"
  - "Rótulos"
sidebar:
  nav: ciencia-de-dados
---

## 1. Por que rotular tudo?

Um gráfico sem título ou sem unidade nos eixos obriga o leitor a adivinhar. Rótulos respondem perguntas básicas:

- **O que está sendo mostrado?** → título
- **Quais são as grandezas e unidades?** → rótulos dos eixos
- **Quem é cada série?** → legenda
- **Onde está o valor importante?** → anotação
- **De onde vieram os dados?** → fonte e tamanho da amostra

## 2. Título e rótulos dos eixos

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

fig, ax = plt.subplots(figsize=(9, 4.5))
barras = ax.bar(resumo.index, resumo["nota_media"])

ax.set_title("Nota média por disciplina — dados fictícios (n = 10)", pad=12)
ax.set_xlabel("Disciplina")
ax.set_ylabel("Nota média (escala de 0 a 10)")
ax.set_ylim(0, 10)
```

Detalhes:

- o título informa o que, o recorte e o tamanho da amostra;
- o eixo y informa a unidade e a escala;
- `set_ylim(0, 10)` mantém a escala completa de notas, evitando comparações exageradas;
- `pad=12` afasta um pouco o título do gráfico.

## 3. Rótulos dentro das barras

Para mostrar os valores exatos:

```python
ax.bar_label(barras, fmt="%.2f", padding=3)
fig.tight_layout()
plt.show()
```

`bar_label` adiciona o valor de cada barra. Use com moderação: em gráficos com muitas barras, os números podem poluir. Neste caso, com quatro barras, ajuda a leitura.

## 4. Ticks e ordem das categorias

Os rótulos do eixo x são chamados de **ticks**. Se forem longos, gire-os:

```python
ax.set_xticks(range(len(resumo.index)))
ax.set_xticklabels(resumo.index, rotation=15, ha="right")
```

Alternativamente, passe os rótulos diretamente em `set_xticklabels` e evite sobreposição. Para gráficos de barras com categorias longas, `barh` (barras horizontais) costuma ser mais legível.

## 5. Grade

A grade ajuda a comparar alturas, desde que discreta:

```python
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)
```

`axis="y"` desenha apenas linhas horizontais; `alpha=0.4` deixa a grade transparente; `set_axisbelow(True)` coloca a grade atrás das barras.

## 6. Legenda

A legenda é necessária quando há mais de uma série. O jeito mais legível é dar um `label` a cada série e chamar `ax.legend()`:

```python
meses = ["Fev", "Mar", "Abr", "Mai"]
turma_a = [6.4, 6.8, 7.1, 7.5]
turma_b = [5.9, 6.2, 6.6, 6.9]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(meses, turma_a, marker="o", label="Turma A")
ax.plot(meses, turma_b, marker="s", label="Turma B")

ax.set_title("Evolução ilustrativa da nota média por turma")
ax.set_xlabel("Mês")
ax.set_ylabel("Nota média")
ax.legend(title="Turma", loc="upper left")

plt.show()
```

Dicas:

- `label` na série + `ax.legend()` é mais seguro do que passar textos soltos;
- `loc="best"` deixa o Matplotlib escolher um canto livre, mas pode variar entre versões; prefira uma posição explícita;
- `title` na legenda ajuda quando há grupos;
- não crie legenda para uma série única com título já autoexplicativo.

## 7. Anotações

Para destacar um ponto específico:

```python
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(df["frequencia"], df["nota"])

destaque = df.loc[df["nota"].idxmax()]
ax.annotate(
    f"Maior nota: {destaque['nota']}",
    xy=(destaque["frequencia"], destaque["nota"]),
    xytext=(destaque["frequencia"] - 20, destaque["nota"] - 0.7),
    arrowprops=dict(arrowstyle="->"),
)

ax.set_title("Frequência × nota")
ax.set_xlabel("Frequência (%)")
ax.set_ylabel("Nota")
plt.show()
```

`xy` é a posição do ponto; `xytext` é a posição do texto. Use anotações com parcimônia: uma ou duas por gráfico costumam bastar.

## 8. Texto de rodapé e fonte

Matplotlib não tem um “rodapé” automático. Você pode adicionar texto com `fig.text` ou incluir a fonte no título/subtítulo:

```python
fig.text(
    0.01, 0.01,
    "Fonte: DataLab — desempenho_academico.csv (dados fictícios).",
    fontsize=8, color="#64748b"
)
```

Deixe espaço suficiente na parte inferior (`fig.subplots_adjust(bottom=0.2)` ou `fig.tight_layout(rect=[0, 0.05, 1, 1])`). Em relatórios, a fonte também pode aparecer na legenda da figura, fora do gráfico.

## 9. Acessibilidade

- não dependa apenas da cor para distinguir séries: use também marcadores (`o`, `s`) ou estilos de linha (`--`);
- mantenha contraste entre texto e fundo;
- use tamanho de fonte legível (evite textos minúsculos);
- escreva uma descrição textual do gráfico no relatório ou na legenda;
- prefira rótulos diretos nas linhas quando possível, reduzindo a necessidade de consultar a legenda.

## Para praticar

1. Refaça o gráfico de barras da aula anterior adicionando título com `n`, rótulos dos eixos com unidade, limite de 0 a 10 e valores nas barras.
2. Crie um gráfico de linhas com duas turmas, usando legenda com título e marcadores diferentes.
3. Anote o estudante com maior frequência no gráfico de dispersão.
4. Adicione a fonte dos dados em uma figura de rodapé.
5. Explique por que uma legenda com cores parecidas e sem marcadores diferentes é problemática.

## Resumo

- Título, rótulos de eixos e unidade dão contexto ao gráfico.
- `bar_label` mostra valores; ticks podem ser rotacionados; grade discreta ajuda a leitura.
- Use `label` + `ax.legend()` para séries múltiplas.
- `ax.annotate` destaca pontos; `fig.text` adiciona fonte e observações.
- Acessibilidade exige contraste e não depender só de cores.

## Fontes e leituras

- [Matplotlib — labelling plots](https://matplotlib.org/stable/users/explain/quick_start.html#labelling-plots)
- [Matplotlib — legends](https://matplotlib.org/stable/users/explain/axes/legend_guide.html)
- [Matplotlib — annotations](https://matplotlib.org/stable/users/explain/text/annotations.html)
- [Matplotlib — API: Axes.bar_label](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar_label.html)
