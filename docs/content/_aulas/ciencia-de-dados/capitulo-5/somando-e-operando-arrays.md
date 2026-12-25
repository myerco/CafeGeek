---
title: "Somando e operando arrays"
excerpt: "Realize operações elemento a elemento, agregações por eixo e broadcasting com NumPy, entendendo o que é somar arrays e o que é somar dimensões."
categories:
  - "ciencia-de-dados"
  - "capitulo-5"
date: 2026-12-24T08:48:05-04:00
order: 503
tags:
  - "Ciência de Dados"
  - "NumPy"
  - "Operações"
sidebar:
  nav: ciencia-de-dados
---

## 1. Operações elemento a elemento

Quando dois arrays têm a mesma forma, as operações aritméticas são aplicadas elemento por elemento:

```python
import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print(a + b)
print(b - a)
print(a * b)
print(b / a)
```

Saída:

```text
[11 22 33 44]
[ 9 18 27 36]
[ 10  40  90 160]
[10. 10. 10. 10.]
```

Se um dos lados for um número (escalar), ele é aplicado a todos os elementos:

```python
notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])
print(notas + 0.5)
print(notas * 2)
```

## 2. Comparações

Comparações também são vetorizadas e produzem arrays booleanos:

```python
print(notas >= 7)
print(notas == 7.0)
```

```text
[ True False  True False  True]
[False False False False  True]
```

Esses arrays booleanos serão usados para filtrar dados na aula 5.5.

## 3. Agregações: soma, média, mínimo e máximo

```python
notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])

print(notas.sum())
print(notas.mean())
print(notas.min())
print(notas.max())
print(notas.std())
```

Saída aproximada:

```text
36.2
7.24
5.5
9.2
1.387...
```

A soma de `[1, 2, 3, 4]` é 10. A média é a soma dividida pela quantidade de elementos. Essas funções ignoram valores ausentes (`NaN`) por padrão; em arrays com `NaN`, use `np.nansum`, `np.nanmean` etc. quando fizer sentido.

## 4. Somando arrays 2D e o parâmetro `axis`

Em uma matriz, a pergunta “somar” precisa de direção. O parâmetro `axis` indica qual eixo é **reduzido**:

```python
m = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

print("Soma total:", m.sum())
print("Soma por coluna (axis=0):", m.sum(axis=0))
print("Soma por linha  (axis=1):", m.sum(axis=1))
```

Saída:

```text
Soma total: 21
Soma por coluna (axis=0): [5 7 9]
Soma por linha  (axis=1): [ 6 15]
```

Como interpretar:

- `axis=0` percorre as linhas **para baixo**, colapsando as linhas e produzindo um resultado por coluna: `[1+4, 2+5, 3+6] = [5, 7, 9]`.
- `axis=1` percorre as colunas **para a direita**, colapsando as colunas e produzindo um resultado por linha: `[1+2+3, 4+5+6] = [6, 15]`.

A mesma lógica vale para `mean`, `min`, `max`, `std`:

```python
print(m.mean(axis=0))
print(m.max(axis=1))
```

## 5. Aplicando em notas

Imagine uma matriz com as notas de três estudantes em duas avaliações:

```python
notas_matriz = np.array([
    [8.0, 7.5],
    [6.0, 5.5],
    [9.0, 8.5],
])

print("Média por estudante (axis=1):", notas_matriz.mean(axis=1))
print("Média por avaliação (axis=0):", notas_matriz.mean(axis=0))
```

Saída:

```text
Média por estudante (axis=1): [7.75 5.75 8.75]
Média por avaliação (axis=0): [7.66666667 7.16666667]
```

Cada linha é um estudante; `axis=1` agrega as avaliações da mesma linha. `axis=0` agrega estudantes diferentes na mesma avaliação.

## 6. Broadcasting

**Broadcasting** é o mecanismo que permite operar arrays de formas diferentes quando elas são compatíveis. Já vimos um caso: array + escalar.

```python
m = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

pesos = np.array([10, 20, 30])
print(m + pesos)
```

Saída:

```text
[[11 22 33]
 [14 25 36]]
```

O array `pesos` (forma `(3,)`) foi alinhado como se fosse uma linha e repetido para cada linha de `m`. Regras de broadcasting comparam as dimensões da direita para a esquerda; dimensões iguais ou iguais a 1 são compatíveis. Se não forem, ocorre `ValueError`.

Outro exemplo:

```python
coluna = np.array([[100], [200]])
print(m + coluna)
```

```text
[[101 102 103]
 [204 205 206]]
```

## 7. Operações de conjuntos e arredondamento

```python
notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])

print(np.round(notas))
print(np.abs(np.array([-2, 3, -5])))
print(np.sqrt(np.array([4, 9, 16])))
print(np.unique(np.array([1, 2, 2, 3, 1, 4])))
```

Saída:

```text
[9. 6. 9. 6. 7.]
[2 3 5]
[4. 9. 16.]
[1 2 3 4]
```

`np.unique` é útil para descobrir categorias e contar ocorrências com `return_counts=True`.

## 8. Erros comuns

- confundir `axis=0` com “linhas”: pense no eixo que está sendo **reduzido**;
- tentar somar arrays de formas incompatíveis, como `(2, 3)` e `(4,)`;
- usar `*` esperando multiplicação de matrizes (a multiplicação elemento a elemento é `*`; para matrizes, existe `@` ou `np.matmul`);
- esquecer que divisão entre inteiros no NumPy retorna `float64`.

## Para praticar

1. Crie `a = np.array([2, 4, 6])` e `b = np.array([1, 3, 5])`. Calcule `a + b`, `a * b` e `a - b`.
2. Crie a matriz `[[10, 20], [30, 40], [50, 60]]` e calcule a soma total, por coluna e por linha.
3. Calcule a média das notas `[5.0, 6.5, 8.0, 9.5]`.
4. Use broadcasting para adicionar `[1, 2, 3]` a cada linha de `[[10, 20, 30], [40, 50, 60]]`.
5. Gere as notas `[7.8, 9.2, 6.5, 8.0]`, arredonde para inteiro e calcule a média antes e depois do arredondamento.

## Resumo

- Operações aritméticas e comparações são vetorizadas.
- `sum`, `mean`, `min`, `max` e `std` agregam valores.
- Em arrays 2D, `axis=0` reduz linhas (resultado por coluna) e `axis=1` reduz colunas (resultado por linha).
- Broadcasting permite combinar formas compatíveis sem loops.
- `np.unique`, `np.round`, `np.abs` e `np.sqrt` são funções úteis do dia a dia.

## Fontes e leituras

- [NumPy — the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [NumPy — broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- [NumPy — mathematical functions](https://numpy.org/doc/stable/reference/routines.math.html)
- [NumPy — statistics](https://numpy.org/doc/stable/reference/routines.statistics.html)
