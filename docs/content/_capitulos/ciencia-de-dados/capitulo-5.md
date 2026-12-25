---
title: "Capítulo 5 — NumPy"
categories:
  - "ciencia-de-dados"
excerpt: "Entenda arrays, crie estruturas numéricas, realize operações vetorizadas, selecione elementos e aplique filtros com NumPy."
num: 5
order: 5
total_aulas: 5
duracao: "4 horas"
sidebar:
  nav: ciencia-de-dados
---

NumPy é a base numérica do ecossistema Python. Seus arrays alimentam o Pandas, o Matplotlib e praticamente todo o aprendizado de máquina. Aqui você aprende o modelo mental de arrays e operações vetorizadas.

## Objetivos de aprendizagem

Ao final do capítulo, você deverá ser capaz de:

- explicar o que é um `ndarray` e compará-lo a listas;
- criar arrays com diferentes formas, tipos e intervalos;
- somar, subtrair, multiplicar e agregar arrays por eixo;
- selecionar elementos e subconjuntos com indexação e fatiamento;
- filtrar valores com máscaras booleanas e condições combinadas.

## Aulas

| Aula | Tema |
|---|---|
| [5.1 O que são arrays](/curso/ciencia-de-dados/capitulo-5/o-que-sao-arrays/) | `ndarray`, forma, tipo e vetorização. |
| [5.2 Criando arrays](/curso/ciencia-de-dados/capitulo-5/criando-arrays/) | `array`, `zeros`, `ones`, `arange`, `linspace` e `reshape`. |
| [5.3 Somando e operando arrays](/curso/ciencia-de-dados/capitulo-5/somando-e-operando-arrays/) | Operações elemento a elemento, eixos e broadcasting. |
| [5.4 Selecionando dados](/curso/ciencia-de-dados/capitulo-5/selecionando-dados/) | Índices, fatias, arrays 2D, views e cópias. |
| [5.5 Filtrando dados](/curso/ciencia-de-dados/capitulo-5/filtrando-dados/) | Máscaras booleanas, `where` e `nonzero`. |

## Conexão com Pandas

Sempre que você usa uma coluna de um DataFrame, há um array NumPy por trás. Entender eixos e máscaras booleanas ajuda a prever o resultado das operações no Pandas.
