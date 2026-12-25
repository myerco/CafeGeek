---
title: "Dados transacionais e dados em SQL"
excerpt: "Diferencie dados transacionais de dados analíticos, entenda o papel do SQL e veja como um banco relacional organiza informações em tabelas."
categories:
  - "ciencia-de-dados"
  - "capitulo-1"
date: 2026-12-24T08:48:05-04:00
order: 103
tags:
  - "Ciência de Dados"
  - "SQL"
  - "Banco de Dados"
sidebar:
  nav: ciencia-de-dados
---

## 1. Dados transacionais

Um sistema transacional registra operações do dia a dia: uma venda, uma matrícula, um pagamento, uma alteração de cadastro. Cada operação precisa ser rápida, íntegra e consistente.

No modelo relacional, esses dados ficam em tabelas com linhas e colunas. Por exemplo, uma tabela de matrículas:

| matricula_id | aluno_id | disciplina_id | semestre | nota | frequencia |
|---|---|---|---|---|---|
| 1 | 1001 | 10 | 2026.1 | 8.5 | 92 |
| 2 | 1002 | 10 | 2026.1 | 6.0 | 80 |
| 3 | 1003 | 20 | 2026.1 | 9.2 | 96 |

Cada linha é um **registro** (ou tupla) e cada coluna é um **atributo**. A chave primária `matricula_id` identifica a linha de forma única; as chaves estrangeiras `aluno_id` e `disciplina_id` apontam para outras tabelas.

Sistemas transacionais são chamados de **OLTP** (*Online Transaction Processing*). Eles priorizam muitas operações pequenas de leitura e escrita, com integridade e baixa latência.

## 2. Dados analíticos e OLAP

A análise costuma exigir outro tipo de consulta: em vez de alterar um registro, queremos somar, contar e comparar milhares de registros. Esse é o mundo **OLAP** (*Online Analytical Processing*).

| Característica | OLTP | OLAP |
|---|---|---|
| Objetivo | registrar operações | analisar padrões |
| Operação típica | inserir, atualizar, consultar um registro | agregações e cruzamentos |
| Volume por consulta | pequeno | grande |
| Modelo comum | normalizado | dimensional (fatos e dimensões) |
| Exemplo | matrícula de um aluno | média de notas por disciplina e semestre |

Na prática, os dados nascem em sistemas transacionais e são copiados para um ambiente analítico — um data warehouse, um data lake ou um banco separado — antes de serem explorados.

## 3. O que é SQL?

**SQL** (*Structured Query Language*) é a linguagem declarativa para consultar e manipular dados em bancos relacionais. Você descreve **o que quer** e o SGBD decide como executar.

Exemplo: recuperar as matrículas de uma disciplina com nota maior ou igual a 7.

```sql
SELECT aluno_id, disciplina_id, nota, frequencia
FROM matriculas
WHERE disciplina_id = 10
  AND nota >= 7
ORDER BY nota DESC;
```

Outro exemplo, com agregação:

```sql
SELECT disciplina_id,
       COUNT(*) AS total,
       AVG(nota) AS media_nota
FROM matriculas
GROUP BY disciplina_id
ORDER BY media_nota DESC;
```

Repare que essas ideias — filtrar, ordenar e agrupar — reaparecem no Pandas. No capítulo 4 você fará operações equivalentes com `query`, `sort_values` e `groupby`.

## 4. Por que o cientista de dados precisa entender SQL?

Mesmo quando a análise é feita em Python, os dados raramente chegam prontos em um CSV. Saber SQL permite:

- **extrair apenas o necessário:** filtrar período, campos e registros antes de carregar tudo na memória;
- **entender a modelagem:** saber quais chaves ligam as tabelas e por que um `JOIN` pode multiplicar linhas;
- **conversar com a equipe de dados:** compreender consultas e documentar métricas;
- **evitar erros:** reconhecer valores nulos, duplicidades e tipos inadequados.

## 5. Como isso aparece no DataLab?

O DataLab tem um PostgreSQL didático com o banco de dados de atividades. O DAG `02_etl_desempenho_academico` transforma o CSV em registros e grava em uma tabela:

```sql
SELECT aluno_id, disciplina, nota, frequencia, situacao
FROM desempenho_academico
ORDER BY aluno_id;
```

O CSV de exemplo tem uma linha por aluno e disciplina, o que simplifica o estudo. Em um sistema real, normalizaríamos em pelo menos três tabelas: `alunos`, `disciplinas` e `matriculas`. Essa normalização evita repetir o nome da disciplina em cada matrícula e facilita a manutenção.

## 6. Cuidados com dados transacionais

Dados transacionais podem conter informações pessoais e sensíveis. Antes de copiá-los para análise:

- questione se cada campo é realmente necessário;
- prefira identificadores pseudonimizados ou anonimizados;
- limite o acesso por perfil;
- registre a finalidade da extração;
- não use dados reais de estudantes em exercícios didáticos.

## Para praticar

1. Dê dois exemplos de operações OLTP e dois de consultas OLAP em uma biblioteca escolar.
2. Escreva em português a consulta SQL que retornaria alunos com frequência menor que 75.
3. Explique a diferença entre chave primária e chave estrangeira usando as tabelas `alunos`, `disciplinas` e `matriculas`.
4. Por que copiar uma tabela transacional gigante para o Pandas pode ser pior do que filtrar antes no SQL?

## Resumo

- Dados transacionais registram operações; dados analíticos são organizados para consulta e agregação.
- OLTP prioriza transações; OLAP prioriza análise.
- SQL é a linguagem para consultar e manipular dados relacionais.
- O analista filtra, ordena e agrupa tanto em SQL quanto em Pandas.

## Fontes e leituras

- [PostgreSQL — documentação oficial](https://www.postgresql.org/docs/)
- [DataLab — arquitetura](https://github.com/myerco/projeto-ciencia-de-dados)
- [Pandas — comparação com SQL](https://pandas.pydata.org/docs/getting_started/comparison/comparison_with_sql.html)
