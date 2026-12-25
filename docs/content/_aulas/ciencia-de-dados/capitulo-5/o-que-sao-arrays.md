---
title: "O que são arrays"
excerpt: "Entenda o ndarray do NumPy, seus atributos shape, ndim, size e dtype, e por que arrays vetorizados são diferentes de listas Python."
categories:
  - "ciencia-de-dados"
  - "capitulo-5"
date: 2026-12-24T08:48:05-04:00
order: 501
tags:
  - "Ciência de Dados"
  - "NumPy"
  - "Arrays"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é NumPy?

**NumPy** (*Numerical Python*) é a biblioteca fundamental para computação numérica em Python. Ela fornece o **ndarray**, uma estrutura de array multidimensional homogênea e eficiente.

Por convenção:

```python
import numpy as np
```

NumPy é a base de várias outras bibliotecas: Pandas usa arrays internamente, Matplotlib aceita arrays como entrada e bibliotecas de machine learning representam dados como tensores/arrays.

## 2. Lista × array

Uma lista Python pode guardar elementos de tipos diferentes e é ótima para coleções gerais. Já um array NumPy guarda elementos do **mesmo tipo** e oferece operações matemáticas vetorizadas.

```python
notas_lista = [8.5, 6.0, 9.2, 5.5, 7.0]
notas = np.array(notas_lista)

print(type(notas_lista))
print(type(notas))
```

Saída:

```text
<class 'list'>
<class 'numpy.ndarray'>
```

Em uma lista, `notas_lista * 2` repete a lista duas vezes. Em um array, `notas * 2` multiplica cada nota por 2:

```python
print(notas_lista * 2)
print(notas * 2)
```

```text
[8.5, 6.0, 9.2, 5.5, 7.0, 8.5, 6.0, 9.2, 5.5, 7.0]
[17.  12.  18.4 11.  14. ]
```

Essa aplicação automática da operação a todos os elementos se chama **vetorização**.

## 3. Atributos de um array

Todo array tem propriedades importantes:

```python
print("shape:", notas.shape)
print("ndim:", notas.ndim)
print("size:", notas.size)
print("dtype:", notas.dtype)
```

Saída:

```text
shape: (5,)
ndim: 1
size: 5
dtype: float64
```

| Atributo | O que informa |
|---|---|
| `shape` | uma tupla com o tamanho de cada dimensão |
| `ndim` | número de dimensões (eixos) |
| `size` | total de elementos |
| `dtype` | tipo de dado armazenado (ex.: `int64`, `float64`) |

## 4. Arrays multidimensionais

Um array de duas dimensões pode representar uma tabela:

```python
matriz = np.array([
    [8.5, 6.0, 9.2],
    [5.5, 7.0, 8.0],
])

print(matriz)
print(matriz.shape)
print(matriz.ndim)
print(matriz.size)
```

Saída:

```text
[[8.5 6.  9.2]
 [5.5 7.  8. ]]
(2, 3)
2
6
```

`shape` é `(2, 3)`: duas linhas e três colunas. Arrays com mais dimensões seguem a mesma lógica: `(páginas, linhas, colunas)` teria `ndim` igual a 3.

## 5. Homogeneidade e formato retangular

Um array NumPy tem duas restrições importantes:

- **tipo único:** todos os elementos compartilham o mesmo `dtype`. Se você criar `np.array([1, "dois"])`, o NumPy converte tudo para texto.
- **formato retangular:** cada linha de uma matriz deve ter o mesmo número de colunas.

```python
misto = np.array([1, "dois", 3.5])
print(misto)
print(misto.dtype)
```

Saída:

```text
['1' 'dois' '3.5']
<U...
```

O tipo virou texto para conseguir armazenar todos os valores (a letra `U` indica string Unicode; o número após ela é o tamanho máximo e pode variar conforme a versão). Em análise de dados tabulares com colunas de tipos diferentes, usamos Pandas; para cálculos numéricos homogêneos, usamos NumPy.

## 6. Por que arrays são eficientes?

Arrays ocupam memória de forma contínua e guardam um único tipo de dado. Isso permite:

- armazenar muitos números com menos overhead que uma lista;
- executar operações em blocos, sem loops Python explícitos;
- transmitir dados diretamente para bibliotecas em C/Fortran.

Exemplo: somar 1 a um milhão de elementos em um array é uma operação simples e rápida. O código também fica mais curto e legível.

## 7. Vetorização em ação

Suponha que você queira dar 0,5 ponto de bônus a todas as notas e limitar o resultado a 10:

```python
notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])

novas_notas = notas + 0.5
print(novas_notas)

limitadas = np.minimum(novas_notas, 10)
print(limitadas)
```

Saída:

```text
[ 9.   6.5  9.7  6.   7.5]
[ 9.   6.5  9.7  6.   7.5]
```

Com um valor de bônus que fizesse a nota passar de 10, `np.minimum` cortaria o resultado em 10. Não foi necessário escrever um `for` nem uma condição dentro de um laço.

## 8. NumPy e Pandas juntos

Quando você faz:

```python
import pandas as pd

df = pd.read_csv("../data/raw/desempenho_academico.csv")
valores = df["nota"].to_numpy()
print(type(valores))
print(valores.dtype)
```

obtém um `numpy.ndarray` com as notas. O Pandas adiciona rótulos e tipos por coluna; o NumPy fornece a base numérica eficiente.

## Para praticar

1. Crie um array com as frequências `[92, 80, 96, 68, 78]` e exiba `shape`, `ndim`, `size` e `dtype`.
2. Crie uma matriz 3 × 2 com valores inteiros e informe sua forma.
3. Compare `lista * 3` e `np.array(lista) * 3` para a lista `[1, 2, 3]`.
4. Crie `np.array([1, "dois"])` e observe o `dtype`. Por que isso aconteceu?
5. Explique com suas palavras o que é vetorização.

## Resumo

- NumPy fornece o `ndarray`, um array multidimensional homogêneo.
- `shape`, `ndim`, `size` e `dtype` descrevem o array.
- Arrays permitem operações vetorizadas, mais concisas e eficientes que loops.
- Pandas usa arrays internamente; NumPy é a base numérica do ecossistema.

## Fontes e leituras

- [NumPy — the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [NumPy — what is NumPy?](https://numpy.org/doc/stable/user/whatisnumpy.html)
- [NumPy — API reference: ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html)
