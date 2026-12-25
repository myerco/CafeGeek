---
title: "Filtrando dados"
excerpt: "Filtre arrays NumPy com máscaras booleanas e condições combinadas, e conheça np.where, np.nonzero e np.isin."
categories:
  - "ciencia-de-dados"
  - "capitulo-5"
date: 2026-12-24T08:48:05-04:00
order: 505
tags:
  - "Ciência de Dados"
  - "NumPy"
  - "Filtros"
sidebar:
  nav: ciencia-de-dados
---

## 1. Máscaras booleanas

Filtrar com NumPy começa por uma comparação, que gera um array de booleanos:

```python
import numpy as np

notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0, 4.8, 10.0])
mascara = notas >= 7
print(mascara)
```

```text
[ True False  True False  True False  True]
```

Para obter os valores onde a máscara é verdadeira:

```python
print(notas[mascara])
```

```text
[ 8.5  9.2  7.  10. ]
```

Você também pode escrever a condição diretamente: `notas[notas >= 7]`.

## 2. Quantos e quais

```python
print("Aprovados:", (notas >= 7).sum())
print("Reprovados:", (notas < 7).sum())
print("Média dos aprovados:", notas[notas >= 7].mean().round(2))
print("Média dos reprovados:", notas[notas < 7].mean().round(2))
```

Saída:

```text
Aprovados: 4
Reprovados: 3
Média dos aprovados: 8.68
Média dos reprovados: 5.43
```

Em Python, `True` vale 1 e `False` vale 0; por isso `.sum()` conta quantos valores atendem à condição. `.mean()` em um array booleano retorna a proporção de `True`.

## 3. Combinando condições

Use `&` para E, `|` para OU e `~` para NÃO. Cada condição precisa de parênteses:

```python
entre_7_e_9 = (notas >= 7) & (notas <= 9)
print(notas[entre_7_e_9])        # [8.5 7. ]
```

```python
muito_baixa_ou_muito_alta = (notas < 6) | (notas >= 9.5)
print(notas[muito_baixa_ou_muito_alta])   # [5.5 9.2 4.8 10. ]
```

```python
fora_do_intervalo = ~((notas >= 7) & (notas <= 9))
print(notas[fora_do_intervalo])   # [6.  5.5 9.2 4.8 10. ]
```

Os operadores `and`, `or` e `not` do Python não funcionam em arrays: eles tentam reduzir o array a um único booleano. Use `&`, `|` e `~`.

## 4. Arrays 2D

Em matrizes, a máscara tem a mesma forma do array:

```python
m = np.array([
    [8, 6, 9],
    [5, 7, 10],
    [4, 8, 6],
])

print(m[m >= 7])
```

```text
[ 8  9  7 10  8]
```

O resultado é um array unidimensional com os valores aprovados, pois a máscara “achata” a seleção. Para filtrar linhas inteiras com base em uma coluna, use uma condição por linha:

```python
print(m[m[:, 0] >= 7])
```

```text
[[ 8  6  9]]
```

Aqui, `m[:, 0]` é a primeira coluna (notas da primeira avaliação). A máscara resultante tem três valores, um por linha; ao indexar `m`, as linhas correspondentes são mantidas.

## 5. `np.where`: filtrando e transformando

`np.where(condicao, valor_se_true, valor_se_false)` retorna um novo array:

```python
situacao = np.where(m[:, 0] >= 7, "Aprovado", "Revisar")
print(situacao)
```

```text
['Aprovado' 'Revisar' 'Revisar']
```

Se usado com apenas a condição, `np.where(condicao)` retorna as posições onde ela é verdadeira:

```python
notas = np.array([8.5, 6.0, 9.2, 5.5, 7.0])
indices = np.where(notas >= 9)
print(indices)        # (array([2]),)
print(notas[indices]) # [9.2]
```

## 6. `np.nonzero`

`np.nonzero` retorna as posições dos valores diferentes de zero (ou `True`):

```python
mascara = notas >= 9
posicoes = np.nonzero(mascara)
print(posicoes)
print(notas[posicoes[0]])
```

Saída:

```text
(array([2]),)
[9.2]
```

Em um array 1D, o primeiro elemento da tupla é o array de índices. Em 2D, `np.nonzero` retorna uma tupla com índices de linha e de coluna:

```python
m2 = np.array([[8, 9], [4, 2], [9, 7]])
linhas, colunas = np.nonzero(m2 >= 9)
print(linhas, colunas)
print(list(zip(linhas.tolist(), colunas.tolist())))
```

```text
[0 2] [1 0]
[(0, 1), (2, 0)]
```

É útil quando você precisa saber **onde** a condição ocorre, não apenas quais valores.

## 7. `np.isin`

Seleciona elementos cujos valores pertencem a uma lista:

```python
disciplinas = np.array(["Banco de Dados", "Estatistica", "Matematica", "Programacao"])
selecionadas = np.isin(disciplinas, ["Estatistica", "Matematica"])
print(selecionadas)
print(disciplinas[selecionadas])
```

```text
[False  True  True False]
['Estatistica' 'Matematica']
```

## 8. NumPy e Pandas: ideias compartilhadas

As máscaras que você aprendeu aqui são a base dos filtros no Pandas:

| NumPy | Pandas |
|---|---|
| `notas[notas >= 7]` | `df[df["nota"] >= 7]` |
| `(a >= 7) & (a <= 9)` | `(df["nota"] >= 7) & (df["nota"] <= 9)` |
| `np.where(cond, "Sim", "Não")` | `np.where(cond, "Sim", "Não")` |

A diferença é que o Pandas adiciona rótulos e nomes de coluna. O raciocínio booleano é o mesmo.

## Para praticar

1. Crie `v = np.array([3, 8, 1, 9, 4, 7, 2, 10])` e filtre valores maiores que 5.
2. Quantos valores estão entre 4 e 9 (inclusive)? Calcule também a média desses valores.
3. Selecione valores menores que 3 ou maiores que 8.
4. Use `np.where` para classificar as notas `[8.5, 6.0, 9.2, 5.5, 7.0]` como “Aprovado” ou “Revisar”.
5. Crie uma matriz 3 × 3 e selecione apenas as linhas cuja primeira coluna seja maior que 5.
6. Use `np.isin` para selecionar `["BD", "SQL", "Python"]` dentro de `["BD", "Redes", "Python"]`.

## Resumo

- Comparações geram máscaras booleanas; `array[mascara]` filtra valores.
- `&`, `|` e `~` combinam condições e exigem parênteses.
- `np.where` transforma valores condicionalmente; sem os valores alternativos, retorna posições.
- `np.nonzero` localiza índices; `np.isin` testa pertencimento a uma lista.
- Em 2D, cuidado com o formato da máscara para filtrar linhas ou valores isolados.

## Fontes e leituras

- [NumPy — indexing with boolean arrays](https://numpy.org/doc/stable/user/basics.indexing.html#boolean-array-indexing)
- [NumPy — np.where](https://numpy.org/doc/stable/reference/generated/numpy.where.html)
- [NumPy — np.nonzero](https://numpy.org/doc/stable/reference/generated/numpy.nonzero.html)
- [NumPy — np.isin](https://numpy.org/doc/stable/reference/generated/numpy.isin.html)
