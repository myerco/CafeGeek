---
title: "Selecionando dados"
excerpt: "Selecione elementos e subconjuntos de arrays NumPy com índices, fatias e coordenadas 2D, e entenda a diferença entre view e cópia."
categories:
  - "ciencia-de-dados"
  - "capitulo-5"
date: 2026-12-24T08:48:05-04:00
order: 504
tags:
  - "Ciência de Dados"
  - "NumPy"
  - "Indexação"
sidebar:
  nav: ciencia-de-dados
---

## 1. Arrays unidimensionais

Assim como listas, arrays NumPy são indexados a partir de zero:

```python
import numpy as np

notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])

print(notas[0])     # primeiro elemento: 8.5
print(notas[2])     # terceiro elemento: 9.2
print(notas[-1])    # último elemento: 7.0
print(notas[-2])    # penúltimo: 5.5
```

Índices negativos contam a partir do fim.

## 2. Fatiamento (slicing)

A sintaxe é `inicio:parada:passo`, com a parada **exclusiva**:

```python
print(notas[1:4])    # posições 1, 2 e 3
print(notas[:3])     # do início até a posição 2
print(notas[3:])     # da posição 3 até o fim
print(notas[::2])    # posições 0, 2, 4 (passo 2)
print(notas[::-1])   # array invertido
```

Saída:

```text
[6.  9.2 5.5]
[8.5 6.  9.2]
[5.5 7. ]
[8.5 9.2 7. ]
[7.  5.5 9.2 6.  8.5]
```

Diferente da lista Python, um slice de array retorna uma **view** (visão), não uma cópia. Veremos o impacto disso adiante.

## 3. Arrays bidimensionais

Em uma matriz, usamos `array[linha, coluna]`:

```python
m = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
])

print(m[0, 1])      # linha 0, coluna 1 -> 20
print(m[2, 0])      # linha 2, coluna 0 -> 70
print(m[-1, -1])    # última linha, última coluna -> 90
```

Para selecionar uma linha inteira, use `:` na coluna:

```python
print(m[1, :])      # segunda linha -> [40 50 60]
print(m[:, 1])      # segunda coluna -> [20 50 80]
```

Para um bloco:

```python
print(m[0:2, 1:3])
```

Saída:

```text
[[20 30]
 [50 60]]
```

As linhas 0 e 1 foram selecionadas; das colunas, as posições 1 e 2. O limite final continua exclusivo.

## 4. Selecionando colunas específicas

```python
print(m[:, [0, 2]])
```

Saída:

```text
[[10 30]
 [40 60]
 [70 90]]
```

A lista dentro dos colchetes escolhe as colunas pela posição. Para escolher linhas em ordem arbitrária:

```python
print(m[[2, 0], :])
```

## 5. View × cópia

Um slice de array cria uma **view**: um novo objeto que aponta para os mesmos dados. Alterar a view altera o array original.

```python
a = np.array([10, 20, 30, 40, 50])
v = a[1:4]

v[0] = 99
print(v)
print(a)
```

Saída:

```text
[99 30 40]
[10 99 30 40 50]
```

Se você quiser um array independente, use `.copy()`:

```python
b = a[1:4].copy()
b[0] = 0
print(b)
print(a)
```

A saída mostra que `a` não foi alterado pela mudança em `b`. Entender views evita bugs difíceis: às vezes você “sem querer” modifica a base original.

Dica prática: quando for modificar um subconjunto, faça `.copy()` se não quiser afetar o original.

## 6. Indexação booleana (introdução)

Além de índices numéricos, você pode passar um array de `True`/`False` com o mesmo tamanho:

```python
notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])
mascara = notas >= 7

print(mascara)
print(notas[mascara])
```

Saída:

```text
[ True False  True False  True]
[8.5 9.2 7. ]
```

A aula 5.5 aprofunda filtros e condições combinadas. Por enquanto, guarde a ideia: a máscara seleciona os elementos onde a condição é verdadeira.

## 7. Selecionando em arrays de mais dimensões

A lógica se generaliza:

```python
t = np.arange(24).reshape(2, 3, 4)
print(t.shape)          # (2, 3, 4)
print(t[0, 1, 2])       # bloco 0, linha 1, coluna 2
print(t[0].shape)       # (3, 4)
print(t[:, 0, :].shape) # (2, 4)
```

Cada índice corresponde a uma dimensão. Se você reduzir uma dimensão para um inteiro, ela desaparece da forma; se usar `:`, ela é mantida.

## 8. Erros comuns

- usar `m[1, 2]` corretamente, mas tentar `m[1][2]` em arrays grandes (funciona, porém é menos eficiente);
- achar que um slice é uma cópia e modificar sem querer o array original;
- trocar colchetes únicos e duplos em slicing de listas;
- passar uma máscara de tamanho diferente do array;
- acessar posição inexistente: ocorre `IndexError`.

## Para praticar

1. Crie `a = np.arange(10)` e exiba os elementos das posições 2 a 6, os pares e o array invertido.
2. Crie uma matriz 4 × 4 com `np.arange(16).reshape(4, 4)` e selecione: a segunda linha; a última coluna; a submatriz das linhas 1 e 2 e colunas 2 e 3.
3. Crie um array `[5, 10, 15, 20]`, faça um slice, altere o primeiro elemento do slice e mostre o array original. Depois repita com `.copy()`.
4. Use a máscara `[True, False, True, False]` para selecionar elementos de `[1, 2, 3, 4]`.

## Resumo

- Use índices e fatias com parada exclusiva; índices negativos contam do fim.
- Em 2D, `m[linha, coluna]` seleciona um elemento; `:` mantém a dimensão.
- Slices retornam views; `.copy()` cria uma cópia independente.
- Máscaras booleanas selecionam elementos que satisfazem uma condição.

## Fontes e leituras

- [NumPy — indexing, slicing and iterating](https://numpy.org/doc/stable/user/basics.indexing.html)
- [NumPy — copies and views](https://numpy.org/doc/stable/user/basics.copies.html)
- [NumPy — the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
