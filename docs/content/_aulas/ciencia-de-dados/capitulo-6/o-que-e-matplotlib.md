---
title: "O que é Matplotlib"
excerpt: "Entenda a arquitetura do Matplotlib: Figure, Axes, Axis e Artist, a diferença entre a interface pyplot e a orientada a objetos e como ela funciona no Jupyter."
categories:
  - "ciencia-de-dados"
  - "capitulo-6"
date: 2026-12-24T08:48:05-04:00
order: 601
tags:
  - "Ciência de Dados"
  - "Matplotlib"
  - "Visualização"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é Matplotlib?

**Matplotlib** é a biblioteca de visualização mais tradicional do ecossistema Python. Com ela é possível criar gráficos de linha, barras, dispersão, histogramas, mapas de calor e figuras compostas por vários painéis.

A biblioteca serve tanto para exploração rápida em notebooks quanto para gerar figuras em alta resolução para relatórios e artigos. Praticamente todo gráfico feito com Pandas (`df.plot()`) usa Matplotlib por baixo.

A importação convencional é:

```python
import matplotlib.pyplot as plt
```

## 2. Anatomia de uma figura

Antes de desenhar, é importante entender quatro conceitos:

| Elemento | O que é | Exemplo |
|---|---|---|
| **Figure** | a figura inteira, como uma tela em branco | área total da imagem |
| **Axes** | uma área de plotagem dentro da Figure | um gráfico com eixos x e y |
| **Axis** | um eixo específico (x ou y) | ticks, limites e rótulos |
| **Artist** | tudo que aparece na figura | linhas, barras, textos, legendas |

Uma Figure pode conter vários Axes (por exemplo, dois gráficos lado a lado). Cada Axes tem seus próprios eixos, título e dados.

## 3. A figura mais simples

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [1, 4, 2, 3])

ax.set_title("Meu primeiro gráfico")
ax.set_xlabel("Eixo x")
ax.set_ylabel("Eixo y")

plt.show()
```

O que acontece:

1. `plt.subplots()` cria uma Figure e um Axes.
2. `ax.plot(x, y)` desenha uma linha ligando os pontos.
3. `set_title`, `set_xlabel` e `set_ylabel` adicionam contexto.
4. `plt.show()` exibe a figura.

No JupyterLab com kernel Python, gráficos são exibidos automaticamente ao final da célula. `plt.show()` continua útil para deixar a intenção explícita e evitar saídas indesejadas.

## 4. Interface pyplot × orientada a objetos

Existem duas formas de usar Matplotlib:

### Estilo pyplot

```python
plt.figure(figsize=(6, 4))
plt.plot([1, 2, 3], [2, 4, 3])
plt.title("Estilo pyplot")
plt.show()
```

Aqui o pyplot mantém uma figura “atual” implícita. É prático para testes rápidos.

### Estilo orientado a objetos (OO)

```python
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot([1, 2, 3], [2, 4, 3])
ax.set_title("Estilo orientado a objetos")
plt.show()
```

Aqui você controla explicitamente `fig` e `ax`. É o estilo recomendado para gráficos com vários painéis, funções reutilizáveis e código de projeto, pois evita confusão sobre qual é o gráfico “atual”.

Neste curso, vamos priorizar o estilo orientado a objetos:

```python
fig, ax = plt.subplots(figsize=(8, 4))
# desenhar no ax
# configurar título, eixos e legenda
# salvar a fig com fig.savefig(...)
```

## 5. Figure e Axes em detalhe

```python
fig, ax = plt.subplots(figsize=(8, 4))
```

- `figsize=(largura, altura)` define o tamanho em polegadas.
- `fig` é a Figure.
- `ax` é o Axes principal.

Você pode inspecionar os objetos:

```python
print(type(fig))
print(type(ax))
```

```text
<class 'matplotlib.figure.Figure'>
<class 'matplotlib.axes._axes.Axes'>
```

Para vários painéis:

```python
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.plot([1, 2, 3], [1, 4, 2])
ax1.set_title("Painel 1")
ax2.bar(["A", "B", "C"], [3, 7, 5])
ax2.set_title("Painel 2")
fig.tight_layout()
plt.show()
```

## 6. Figure e Axes: pegadinhas comuns

- `plt.title("...")` altera o Axes atual; com vários painéis, prefira `ax.set_title("...")`.
- `fig.suptitle("...")` adiciona um título geral à Figure.
- Se você criar dois `plt.figure()` sem guardar referências, pode desenhar no gráfico errado. Guarde `fig, ax`.
- `fig` não tem `.plot()`; quem desenha é o `ax`. Já `fig.savefig()` salva a figura inteira.

## 7. Matplotlib no JupyterLab e em scripts

No JupyterLab com o kernel Python, não é necessário usar o antigo comando mágico `%matplotlib inline`: os gráficos são exibidos automaticamente. Em scripts executados no terminal, é preciso escolher um backend sem interface gráfica, como `Agg`, ou usar `plt.show()` em um ambiente com interface.

No DataLab, o Matplotlib já está instalado na versão fixada pelo projeto. Em outros computadores, instale com:

```bash
pip install matplotlib
```

Para conferir a versão:

```python
import matplotlib
print(matplotlib.__version__)
```

## 8. Boas práticas desde o primeiro gráfico

- escolha o gráfico conforme a pergunta, não por preferência estética;
- sempre rotule os eixos e dê um título informativo;
- use legendas quando houver mais de uma série;
- evite gráficos 3D e efeitos que dificultam a leitura;
- informe a fonte dos dados;
- salve figuras em uma pasta de saídas com nomes descritivos.

## Para praticar

1. Crie uma Figure com um Axes e desenhe a linha definida por `x = [0, 1, 2, 3]` e `y = [0, 2, 1, 4]`.
2. Adicione título e rótulos aos eixos.
3. Crie uma figura com dois painéis lado a lado: um gráfico de linha e um de barras com dados inventados.
4. Explique a diferença entre `fig.suptitle` e `ax.set_title`.

## Resumo

- Matplotlib é a biblioteca base de visualização do ecossistema Python.
- Figure é a figura inteira; Axes é a área de plotagem; Axis são os eixos; Artist é tudo que aparece.
- O estilo orientado a objetos usa `fig, ax = plt.subplots()` e é preferível em projetos.
- No JupyterLab, os gráficos aparecem automaticamente; em scripts, cuide do backend e do salvamento.

## Fontes e leituras

- [Matplotlib — quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Matplotlib — introduction to figures](https://matplotlib.org/stable/users/explain/figure/index.html)
- [Matplotlib — API: pyplot.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html)
