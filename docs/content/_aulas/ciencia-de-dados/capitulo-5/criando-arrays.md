---
title: "Criando arrays"
excerpt: "Crie arrays com np.array, zeros, ones, arange, linspace e reshape, escolha o dtype e gere números aleatórios reproduzíveis."
categories:
  - "ciencia-de-dados"
  - "capitulo-5"
date: 2026-12-24T08:48:05-04:00
order: 502
tags:
  - "Ciência de Dados"
  - "NumPy"
  - "Arrays"
sidebar:
  nav: ciencia-de-dados
---

## 1. A partir de listas e tuplas

A forma mais direta de criar um array é converter uma sequência:

```python
import numpy as np

notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])
print(notas)
print(notas.dtype)
```

Saída:

```text
[8.5 6.  9.2 5.5 7. ]
float64
```

Matrizes são listas de listas:

```python
m = np.array([
    [1, 2, 3],
    [4, 5, 6],
])
print(m.shape)   # (2, 3)
```

## 2. Especificando o tipo

O tipo é inferido, mas você pode declará-lo com `dtype`:

```python
inteiros = np.array([1, 2, 3], dtype=np.int64)
decimais = np.array([1, 2, 3], dtype=np.float64)
print(inteiros.dtype, decimais.dtype)
```

Escolher o tipo certo economiza memória e evita conversões inesperadas. Alguns tipos comuns:

| Tipo | Significado | Exemplo |
|---|---|---|
| `int64` | inteiro de 64 bits | `aluno_id` |
| `float64` | decimal de 64 bits | `nota` |
| `bool` | verdadeiro/falso | resultado de comparação |
| `str` ou `<U...` | texto | nomes e categorias |

## 3. Arrays preenchidos com zeros ou uns

Muito usados para inicializar contadores, matrizes de resultados e máscaras:

```python
print(np.zeros(4))
print(np.ones(4))
print(np.zeros((2, 3)))
print(np.ones((2, 2), dtype=int))
```

Saída:

```text
[0. 0. 0. 0.]
[1. 1. 1. 1.]
[[0. 0. 0.]
 [0. 0. 0.]]
[[1 1]
 [1 1]]
```

`np.empty` cria um array sem inicializar valores; é mais rápido, mas o conteúdo é indeterminado até você preencher tudo. Evite usá-lo sem necessidade em exercícios.

## 4. Faixas numéricas: `arange` e `linspace`

### `np.arange`

Funciona como `range`, mas aceita decimais e retorna um array:

```python
print(np.arange(5))
print(np.arange(2, 9, 2))
print(np.arange(0, 1, 0.25))
```

Saída:

```text
[0 1 2 3 4]
[2 4 6 8]
[0.   0.25 0.5  0.75]
```

O limite final é **exclusivo**. Em passos decimais, cuidado com arredondamento de ponto flutuante; para intervalos com quantidade fixa de pontos, prefira `linspace`.

### `np.linspace`

Cria valores igualmente espaçados entre início e fim, **incluindo** o limite final:

```python
print(np.linspace(0, 10, num=5))
print(np.linspace(0, 1, num=3))
```

Saída:

```text
[ 0.   2.5  5.   7.5 10. ]
[0.  0.5 1. ]
```

## 5. Moldando arrays com `reshape`

`reshape` muda a forma sem alterar os dados:

```python
a = np.arange(1, 7)
print(a)
print(a.reshape(2, 3))
print(a.reshape(3, 2))
```

Saída:

```text
[1 2 3 4 5 6]
[[1 2 3]
 [4 5 6]]
[[1 2]
 [3 4]
 [5 6]]
```

A quantidade de elementos precisa ser compatível: um array de 6 elementos pode virar `(2, 3)`, `(3, 2)`, `(1, 6)` ou `(6, 1)`. Se você tentar `reshape(4, 2)`, ocorre `ValueError`.

Você pode usar `-1` para uma dimensão automática:

```python
print(a.reshape(2, -1))   # o NumPy calcula que a segunda dimensão tem 3 colunas
```

## 6. Transformando arrays em matrizes

Arrays unidimensionais podem ser vistos como linha ou coluna usando `newaxis`:

```python
x = np.array([10, 20, 30])
print(x.shape)                 # (3,)
print(x[np.newaxis, :].shape)  # (1, 3) linha
print(x[:, np.newaxis].shape)  # (3, 1) coluna
```

Isso será útil em operações de broadcasting e em bibliotecas de machine learning, que exigem formatos específicos.

## 7. Números aleatórios reproduzíveis

Para simulações, use o gerador recomendado `default_rng` e defina uma semente:

```python
rng = np.random.default_rng(seed=42)

inteiros = rng.integers(0, 10, size=5)
decimais = rng.random(5)
matriz = rng.integers(60, 101, size=(2, 3))

print(inteiros)
print(decimais.round(3))
print(matriz)
```

Definir a semente garante que qualquer pessoa obtenha a mesma sequência ao executar o código. Sem isso, os resultados mudam a cada execução — o que atrapalha a reprodutibilidade dos exercícios.

## 8. Erros comuns

- `np.arange(0, 1, 0.1)` pode gerar um valor a mais por imprecisão; use `linspace` para quantidade fixa de pontos.
- `reshape` com número incompatível de elementos gera `ValueError`.
- `np.zeros(3, 2)` gera erro: a forma deve ser uma tupla, `np.zeros((3, 2))`.
- Usar `np.random.seed` antigo em vez de `default_rng` em código novo; prefira o gerador explícito.

## Para praticar

1. Crie um array de inteiros de 1 a 10 com `arange`.
2. Crie um array de 6 elementos igualmente espaçados entre 0 e 5 com `linspace`.
3. Transforme `np.arange(12)` em uma matriz 3 × 4 e depois em uma matriz 4 × 3.
4. Crie uma matriz 5 × 5 preenchida com zeros e uma matriz de uns 2 × 4 do tipo inteiro.
5. Gere 10 números inteiros entre 60 e 100 com semente 42. Depois mude a semente e compare.

## Resumo

- `np.array` converte sequências; `dtype` define o tipo.
- `zeros` e `ones` inicializam arrays; `arange` e `linspace` criam faixas com regras diferentes.
- `reshape` altera a forma sem mudar os dados, respeitando o total de elementos.
- `newaxis` adiciona dimensões; `default_rng` gera números aleatórios reproduzíveis.

## Fontes e leituras

- [NumPy — array creation routines](https://numpy.org/doc/stable/reference/routines.array-creation.html)
- [NumPy — the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [NumPy — random generator](https://numpy.org/doc/stable/reference/random/generator.html)
- [NumPy — reshape](https://numpy.org/doc/stable/reference/generated/numpy.reshape.html)
