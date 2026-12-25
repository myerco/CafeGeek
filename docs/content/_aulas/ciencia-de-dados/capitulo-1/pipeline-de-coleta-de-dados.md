---
title: "Pipeline de coleta de dados"
excerpt: "Conheça as etapas de um pipeline de dados, das fontes de origem ao armazenamento, e entenda onde entram ETL, ELT e qualidade de dados."
categories:
  - "ciencia-de-dados"
  - "capitulo-1"
date: 2026-12-24T08:48:05-04:00
order: 102
tags:
  - "Ciência de Dados"
  - "Pipeline de dados"
  - "ETL"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é um pipeline de dados?

Um **pipeline de dados** é a sequência organizada de operações que leva os dados de uma ou mais fontes até um destino onde possam ser analisados. Pense em uma linha de montagem: cada etapa recebe uma entrada, realiza uma transformação e entrega uma saída para a próxima etapa.

<div class="mermaid">
flowchart LR
    A["Fontes<br/>CSV, API, banco, logs"] --> B["Coleta"]
    B --> C["Armazenamento bruto"]
    C --> D["Transformação<br/>limpeza, tipos, regras"]
    D --> E["Armazenamento tratado"]
    E --> F["Análise e visualização"]
</div>

O pipeline precisa ser **reprodutível**: qualquer pessoa com os mesmos dados e o mesmo código deve conseguir chegar ao mesmo resultado.

## 2. Fontes de dados

As fontes podem ter naturezas muito diferentes:

- **Arquivos:** CSV, JSON, Excel, Parquet.
- **Bancos relacionais:** PostgreSQL, MySQL, SQL Server.
- **APIs:** serviços que devolvem dados em JSON mediante requisição.
- **Logs e eventos:** registros gerados por sistemas e aplicações.
- **Sensores e dispositivos:** medições de temperatura, localização, consumo.

Cada fonte tem particularidades de formato, frequência de atualização, qualidade e licenciamento. Um CSV recebido por e-mail e uma API autenticada exigem cuidados diferentes.

## 3. Coleta

Na coleta, os dados são trazidos da origem para o ambiente de trabalho. Duas formas comuns:

- **Coleta em lote (batch):** os dados chegam em intervalos, por exemplo um arquivo diário ou mensal.
- **Coleta em fluxo (streaming):** os dados chegam continuamente, como eventos de uma aplicação.

No DataLab, a coleta é simples: o arquivo `desempenho_academico.csv` é lido da pasta `data/samples/`. Em um projeto real, a coleta poderia ser um download autenticado, uma consulta a uma API ou um job agendado.

### O que registrar na coleta

- origem exata do dado (URL, tabela, arquivo);
- data e hora da extração;
- versão ou identificador do arquivo;
- licença e restrições de uso;
- responsável pela coleta.

Sem esse registro, a análise perde rastreabilidade.

## 4. Armazenamento e camadas

Um pipeline costuma separar os dados em camadas:

| Camada | Conteúdo | Exemplo no projeto |
|---|---|---|
| Bruta (*raw*) | dados como chegaram, sem alteração | `data/raw/desempenho_academico.csv` |
| Tratada (*processed*) | dados limpos, tipados e enriquecidos | `data/processed/desempenho_tratado.csv` |
| Consumo | tabelas prontas para análise ou painéis | tabela no PostgreSQL |

Guardar a camada bruta é uma boa prática: se uma regra de limpeza estiver errada, você pode reprocessar sem precisar coletar tudo de novo.

## 5. ETL e ELT

Duas siglas aparecem sempre:

- **ETL — Extract, Transform, Load:** extrai, transforma e só depois carrega no destino.
- **ELT — Extract, Load, Transform:** extrai, carrega no destino e transforma lá dentro, aproveitando o poder do banco ou data warehouse.

O DataLab usa a ideia de ETL no DAG `02_etl_desempenho_academico`: lê o CSV, valida e transforma com Pandas e grava o resultado no PostgreSQL. Em projetos com grandes volumes, o ELT é comum em plataformas analíticas.

## 6. Transformação e qualidade

Transformar é ajustar os dados para o uso analítico:

- converter texto em número;
- padronizar nomes de disciplinas;
- remover duplicidades;
- tratar valores ausentes;
- aplicar regras de negócio, como “aprovado se nota ≥ 7 e frequência ≥ 75%”.

Qualidade de dados pode ser avaliada por dimensões como **completude**, **consistência**, **validade**, **unicidade** e **atualidade**. Um pipeline confiável verifica essas dimensões e interrompe ou avisa quando algo foge do esperado.

## 7. Exemplo aplicado

Observe o fluxo do arquivo didático:

```text
desempenho_academico.csv
        │
        ▼
extrair: pd.read_csv(...)
        │
        ▼
transformar: nota e frequencia numéricas,
             remover ausentes,
             padronizar disciplina,
             criar situação
        │
        ▼
carregar: INSERT ... ON CONFLICT no PostgreSQL
```

A cláusula `ON CONFLICT` torna a carga **idempotente**: executar o pipeline duas vezes não duplica registros. Esse conceito será retomado no capítulo de Airflow.

## 8. Reprodutibilidade

Um pipeline reproduzível depende de:

- dependências com versão fixada (por exemplo, `requirements.txt`);
- código versionado em Git;
- configuração separada do código (variáveis de ambiente);
- dados de entrada identificados;
- execução documentada.

O DataLab fixa versões de bibliotecas e serviços no Docker Compose justamente para que o ambiente funcione de forma parecida em computadores diferentes.

## Para praticar

1. Desenhe um pipeline para uma pergunta sua: quais são as fontes, o que é coletado, onde os dados são armazenados e como são transformados?
2. Classifique cada tarefa como coleta, transformação ou carga: (a) baixar um CSV; (b) converter notas para número; (c) inserir registros no PostgreSQL; (d) padronizar o nome de uma disciplina.
3. Explique com suas palavras por que guardar a camada bruta ajuda na reprodutibilidade.

## Resumo

- Pipeline é a sequência fonte → coleta → armazenamento → transformação → análise.
- ETL transforma antes de carregar; ELT carrega antes de transformar.
- Camadas raw e processed preservam rastreabilidade.
- Qualidade e reprodutibilidade são responsabilidades do pipeline, não apenas do analista.

## Fontes e leituras

- [DataLab — README e arquitetura](https://github.com/myerco/projeto-ciencia-de-dados)
- [Pandas — IO tools](https://pandas.pydata.org/docs/user_guide/io.html)
- [Apache Airflow — documentação](https://airflow.apache.org/docs/apache-airflow/stable/)
