---
title: "DataLab: ambiente reproduzível com Docker"
excerpt: "Aprenda a clonar, configurar, iniciar e acessar o DataLab com Docker Compose, conhecendo seus serviços, portas e cuidados básicos."
categories:
  - "ciencia-de-dados"
  - "capitulo-2"
date: 2026-12-24T08:48:05-04:00
order: 203
tags:
  - "Ciência de Dados"
  - "Docker"
  - "DataLab"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é o DataLab?

O [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados) é um ambiente didático reproduzível que integra Apache Airflow 3, JupyterLab, Python, Pandas, PostgreSQL e pgAdmin com Docker Compose.

Ele foi projetado para ensino, experimentação e atividades acadêmicas. **Não é uma configuração de produção** e não deve ser exposta diretamente à internet.

## 2. Requisitos

- Docker Desktop atualizado (Windows/macOS) ou Docker Engine + Docker Compose v2 (Linux).
- No Windows, WSL2 é recomendado.
- 8 GB de RAM disponíveis para uma experiência confortável; 4 GB é um mínimo apertado.
- Espaço livre em disco para imagens, volumes, logs e dados.

## 3. Clonar o repositório

```bash
git clone https://github.com/myerco/projeto-ciencia-de-dados.git
cd projeto-ciencia-de-dados
```

Se você recebeu o projeto como arquivo compactado, extraia e entre na pasta pelo terminal.

## 4. Configurar as variáveis de ambiente

O projeto usa um arquivo `.env` para guardar senhas e configurações. Copie o modelo:

**Linux, macOS ou Git Bash:**

```bash
cp .env.example .env
```

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

Depois edite `.env` e substitua todos os valores `CHANGE_ME` por senhas e chaves fortes. Nunca publique o `.env`.

Para gerar uma chave Fernet, com Python e a biblioteca `cryptography` instalados:

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Use o resultado em `AIRFLOW_FERNET_KEY`. Em Linux, defina também `AIRFLOW_UID` com `id -u`, se necessário.

## 5. Preparar e iniciar o ambiente

Na primeira execução, construa as imagens e inicialize o Airflow:

```bash
docker compose build
docker compose up airflow-init
```

Se a inicialização terminar com código 0, suba os serviços em segundo plano:

```bash
docker compose up -d
```

Verifique o estado:

```bash
docker compose ps
docker compose logs -f airflow-apiserver
```

O comando `logs -f` acompanha os registros em tempo real; use `Ctrl+C` para sair.

## 6. Acessar os serviços

| Serviço | URL ou endereço | Credenciais |
|---|---|---|
| Airflow | `http://localhost:8080` | valores `AIRFLOW_ADMIN_*` do `.env` |
| JupyterLab | `http://localhost:8888` | token definido em `JUPYTER_TOKEN` |
| PostgreSQL | `localhost:5432` | valores `DW_DB_*` do `.env` |
| pgAdmin | `http://localhost:5050` | perfil opcional `tools` |

Para iniciar também o pgAdmin:

```bash
docker compose --profile tools up -d
```

No pgAdmin, cadastre um servidor com host `postgres-dw`, porta `5432`, banco e usuário/senha definidos no `.env`. O host `postgres-dw` funciona dentro da rede Docker; a partir do computador, use `localhost` e a porta publicada.

## 7. Serviços do DataLab

O Compose sobe vários serviços:

- `airflow-apiserver`: interface e API do Airflow;
- `airflow-scheduler`: agenda e coordena tarefas;
- `airflow-dag-processor`: interpreta os arquivos de DAG;
- `airflow-triggerer`: executa tarefas adiadas;
- `postgres-airflow`: banco exclusivo de metadados do Airflow;
- `postgres-dw`: banco usado nas atividades;
- `jupyterlab`: notebooks e análise interativa;
- `pgadmin`: administração opcional, ativada pelo profile `tools`.

Os bancos de metadados do Airflow e de atividades são separados. Não use o banco do Airflow para exercícios.

## 8. Parar e reiniciar

Parar sem apagar dados:

```bash
docker compose down
```

Iniciar novamente:

```bash
docker compose up -d
```

> **Atenção:** `docker compose down -v` remove os volumes e apaga os dados persistidos dos bancos. Use somente quando quiser reiniciar o laboratório do zero.

## 9. Primeiros testes

1. Abra o JupyterLab em `http://localhost:8888` e execute `notebooks/01_primeiros_passos.ipynb`.
2. Abra o Airflow em `http://localhost:8080`.
3. Localize e execute manualmente o DAG `01_primeiro_pipeline`.
4. Execute o DAG `02_etl_desempenho_academico`.
5. No PostgreSQL, consulte:

```sql
SELECT *
FROM desempenho_academico
ORDER BY aluno_id;
```

## 10. Boas práticas de segurança

- não exponha as portas do Airflow, Jupyter ou PostgreSQL à internet;
- não compartilhe a conta administrativa do Airflow;
- não use um token Jupyter comum para toda a turma;
- não envie o arquivo `.env` para o Git;
- em uso online com turma grande, prefira JupyterHub institucional.

## Para praticar

1. Liste os comandos para: configurar o `.env`, iniciar o ambiente pela primeira vez, subir os serviços e verificar o estado.
2. Qual é a diferença entre `docker compose down` e `docker compose down -v`?
3. Por que o banco de metadados do Airflow não deve ser usado para as atividades?

## Resumo

- DataLab é um ambiente local reproduzível com Docker Compose.
- O fluxo básico é: clonar → copiar `.env` → preencher segredos → `build` → `airflow-init` → `up -d`.
- JupyterLab fica em `localhost:8888`; Airflow em `localhost:8080`.
- Nunca exponha o laboratório diretamente à internet.

## Fontes e leituras

- [DataLab — repositório e README](https://github.com/myerco/projeto-ciencia-de-dados)
- [Docker Compose — documentação](https://docs.docker.com/compose/)
- [Jupyter Docker Stacks — documentação](https://jupyter-docker-stacks.readthedocs.io/en/latest/)
- [Apache Airflow — Docker Compose](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/)
