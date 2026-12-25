---
title: "Ferramentas do projeto de dados"
excerpt: "Conheça o papel de Python, JupyterLab, Pandas, NumPy, Matplotlib, PostgreSQL, Docker, Airflow e Git em um projeto de Ciência de Dados."
categories:
  - "ciencia-de-dados"
  - "capitulo-2"
date: 2026-12-24T08:48:05-04:00
order: 202
tags:
  - "Ciência de Dados"
  - "Ferramentas"
  - "DataLab"
sidebar:
  nav: ciencia-de-dados
---

## 1. Por que tantas ferramentas?

Um projeto de dados raramente usa uma ferramenta só. Cada uma resolve uma parte do problema: escrever código, explorar dados, armazenar, transformar, visualizar e automatizar. Entender **para que serve** cada peça evita tratar tudo como “mais uma coisa para decorar”.

## 2. O ecossistema do DataLab

O DataLab integra um conjunto de ferramentas didáticas. Veja o papel de cada uma:

| Ferramenta | Papel no projeto | Onde aparece |
|---|---|---|
| **Python 3.12** | linguagem para análise e automação | notebooks, scripts e DAGs |
| **JupyterLab** | ambiente interativo para notebooks | interface em `localhost:8888` |
| **Pandas** | manipulação de dados tabulares | leitura e transformação do CSV |
| **NumPy** | arrays e operações numéricas | base do Pandas e de cálculos |
| **Matplotlib** | visualização de dados | gráficos e figuras |
| **PostgreSQL** | banco relacional para dados das atividades | `postgres-dw` |
| **Docker Compose** | sobe os serviços de forma reproduzível | `docker-compose.yml` |
| **Airflow** | orquestração de pipelines | DAGs em `dags/` |
| **pgAdmin** | administração visual do PostgreSQL | perfil opcional `tools` |
| **Git** | versionamento do código e da documentação | repositório do projeto |

## 3. Python e as bibliotecas de dados

**Python** é a linguagem comum que conecta as etapas. Com ele escrevemos desde uma célula no notebook até um pipeline agendado.

As bibliotecas têm papéis complementares:

- **Pandas:** trabalha com tabelas (`DataFrame`) e séries (`Series`), com rótulos de linha e coluna. É a ferramenta principal deste curso para ler, filtrar, agrupar e transformar dados.
- **NumPy:** fornece arrays homogêneos e operações vetorizadas. Por baixo, boa parte das colunas do Pandas é armazenada em arrays NumPy.
- **Matplotlib:** desenha gráficos a partir de listas, arrays, Series e DataFrames. É a base de visualização mais usada no ecossistema Python.

## 4. JupyterLab

JupyterLab é uma interface no navegador para criar notebooks que misturam texto, código e resultados. Ele é ideal para:

- explorar dados passo a passo;
- documentar decisões em células Markdown;
- mostrar gráficos imediatamente;
- experimentar antes de transformar o código em script.

Um notebook não substitui um pipeline automatizado. Quando a análise amadurece, partes do código podem virar funções em `src/` e depois tarefas de um DAG.

## 5. Docker e reprodutibilidade

**Docker** executa serviços em contêineres isolados. O **Docker Compose** descreve vários contêineres em um arquivo e sobe todos com um comando.

Sem contêineres, cada estudante poderia ter versões diferentes de Python e bibliotecas, além de precisar instalar PostgreSQL e Airflow manualmente. Com o DataLab, o ambiente vem definido nos `Dockerfile`, `docker-compose.yml` e `config/requirements-jupyter.txt`.

Isso não elimina todos os problemas de reprodutibilidade, mas reduz bastante a variação entre máquinas.

## 6. PostgreSQL, Airflow e Git

- **PostgreSQL:** banco relacional onde os dados tratados são gravados para consulta. No DataLab, o banco de atividades é separado do banco de metadados do Airflow.
- **Airflow:** agenda e monitora pipelines. Cada DAG descreve tarefas e dependências; logs e histórico ajudam a investigar falhas.
- **Git:** registra alterações no código e na documentação. Um repositório com commits claros permite voltar atrás e colaborar.

## 7. Como as ferramentas se conectam

<div class="mermaid">
flowchart LR
    A["Docker Compose"] --> B["JupyterLab"]
    A --> C["PostgreSQL"]
    A --> D["Airflow"]
    B --> E["Pandas + NumPy + Matplotlib"]
    D --> F["DAG ETL"]
    F --> E
    E --> C
</div>

Nem todo projeto usa todas as ferramentas ao mesmo tempo. Em uma análise exploratória simples, JupyterLab + Pandas + Matplotlib bastam. O SQL entra quando os dados estão em um banco; o Airflow, quando é preciso automatizar e monitorar a execução.

## 8. O que você vai usar nesta etapa

Nos próximos capítulos, o foco será:

- **JupyterLab** para organizar e executar notebooks;
- **Pandas** para análise tabular;
- **NumPy** para operações numéricas;
- **Matplotlib** para visualização.

Docker, PostgreSQL e Airflow aparecem como contexto e serão aprofundados depois, na parte de engenharia de dados da ementa.

## Para praticar

1. Associe cada tarefa à ferramenta mais adequada: (a) filtrar linhas de um CSV; (b) criar um gráfico de barras; (c) guardar dados tratados em tabelas relacionais; (d) executar uma análise interativa; (e) agendar um pipeline.
2. Explique, em uma frase, por que o Docker ajuda na reprodutibilidade do laboratório.
3. Dê um exemplo de tarefa em que usar apenas um notebook seja suficiente e outra em que um pipeline automatizado seja necessário.

## Resumo

- Cada ferramenta resolve uma parte do fluxo de dados.
- Pandas trabalha com tabelas; NumPy, com arrays; Matplotlib, com gráficos.
- JupyterLab é o ambiente interativo; Docker padroniza o ambiente; PostgreSQL armazena; Airflow orquestra.
- Git registra a evolução do projeto.

## Fontes e leituras

- [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados)
- [Pandas — documentação](https://pandas.pydata.org/docs/)
- [NumPy — documentação](https://numpy.org/doc/stable/)
- [Matplotlib — documentação](https://matplotlib.org/stable/)
- [PostgreSQL — documentação](https://www.postgresql.org/docs/)
- [Apache Airflow — documentação](https://airflow.apache.org/docs/apache-airflow/stable/)
