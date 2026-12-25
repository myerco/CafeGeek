---
title: "Estrutura de pastas do projeto"
excerpt: "Organize dados brutos, dados tratados, notebooks, código, figuras e documentação em uma estrutura de pastas simples e reproduzível."
categories:
  - "ciencia-de-dados"
  - "capitulo-3"
date: 2026-12-24T08:48:05-04:00
order: 302
tags:
  - "Ciência de Dados"
  - "Organização"
  - "Projeto"
sidebar:
  nav: ciencia-de-dados
---

## 1. Por que organizar pastas?

Quando o projeto cresce, a diferença entre “funciona no meu computador” e “qualquer pessoa consegue reproduzir” costuma estar na organização dos arquivos. Uma estrutura previsível ajuda a:

- saber onde está cada coisa;
- evitar sobrescrever dados importantes;
- separar dados brutos de dados transformados;
- localizar figuras e resultados;
- facilitar a revisão e a entrega.

No JupyterLab, a barra lateral de arquivos mostra essa estrutura. No DataLab, o diretório de trabalho visível no JupyterLab é a pasta do projeto montada no contêiner.

## 2. Estrutura sugerida

```text
projeto-ciencia-de-dados/
├── data/
│   ├── raw/                 # dados originais, nunca editados
│   └── processed/           # dados tratados para análise
├── notebooks/
│   ├── 01_exploracao.ipynb
│   ├── 02_limpeza.ipynb
│   └── 03_analise.ipynb
├── src/                     # funções e scripts reutilizáveis
│   └── transformacao.py
├── outputs/
│   ├── figuras/
│   └── tabelas/
├── requirements.txt         # dependências do projeto
├── README.md                # pergunta, dados, decisões e conclusões
└── .gitignore               # evita versionar segredos e dados pesados
```

Cada pasta tem um papel claro:

| Pasta | O que guardar | O que evitar |
|---|---|---|
| `data/raw` | cópia exata dos dados recebidos | editar o arquivo original |
| `data/processed` | dados limpos, tipados e enriquecidos | sobrescrever sem controle |
| `notebooks` | análise exploratória e documentação | funções gigantes repetidas |
| `src` | código reutilizável e testável | notebooks executando funções soltas |
| `outputs` | figuras, tabelas e relatórios gerados | guardar lixo temporário |
| raiz | README, licença, dependências | misturar dados e código |

## 3. Caminhos relativos

Evite caminhos absolutos como `C:\Users\maria\Desktop\dados.csv`. Eles só funcionam na sua máquina. Prefira **caminhos relativos à raiz do projeto**.

Se o notebook está em `notebooks/` e o CSV está em `data/raw/`, o caminho relativo é:

```text
../data/raw/desempenho_academico.csv
```

Em Python, use `pathlib.Path` para montar caminhos que funcionam em Windows, Linux e macOS:

```python
from pathlib import Path

caminho = Path("..") / "data" / "raw" / "desempenho_academico.csv"
print(caminho)
```

No JupyterLab, a célula abaixo ajuda a descobrir o diretório atual:

```python
from pathlib import Path
print(Path.cwd())
```

Se o notebook estiver rodando em `notebooks/`, `Path("..") / "data"` aponta para `projeto/data`; se estiver na raiz, use `Path("data") / "raw"`. Escolha um padrão e documente no README.

## 4. Nomes de arquivos

Use nomes curtos, descritivos e sem espaços:

- Bom: `01_exploracao_desempenho.ipynb`
- Ruim: `Análise final (2) - cópia.ipynb`

Prefixos numéricos indicam a ordem de leitura. Datas no formato `AAAA-MM-DD` ordenam corretamente. Evite acentos em nomes de arquivo para reduzir problemas entre sistemas operacionais.

## 5. Dados brutos e dados tratados

**Nunca edite o arquivo em `data/raw`.** Ele é a evidência do que foi recebido. Se precisar corrigir algo, leia o bruto, transforme e grave uma nova versão em `data/processed`.

Exemplo de organização:

```text
data/raw/desempenho_academico.csv          # original do DataLab
data/processed/desempenho_tratado.csv      # com colunas situacao e faixa_frequencia
```

Assim, se uma regra de limpeza mudar, você reprocessa sem perder a origem. Em projetos maiores, versione os dados com ferramentas específicas ou registre um hash do arquivo.

## 6. Dependências e README

Registre as bibliotecas usadas e suas versões. O DataLab já traz um exemplo em `config/requirements-jupyter.txt` com versões fixadas, como `pandas==2.2.3`, `numpy==2.1.3` e `matplotlib==3.9.3`.

Um `README.md` mínimo deve conter:

- pergunta do projeto;
- fonte e licença dos dados;
- estrutura das pastas;
- como executar a análise;
- principais decisões de tratamento;
- limitações e próximos passos.

## 7. O que não versionar

No Git, evite enviar:

- arquivos `.env` com senhas e tokens;
- dados pessoais ou sensíveis;
- bases muito grandes que podem ser baixadas novamente;
- caches e arquivos temporários;
- resultados que podem ser reproduzidos pelo código.

Um `.gitignore` bem configurado evita vazamentos acidentais.

## Para praticar

1. Crie a estrutura de pastas do seu projeto no JupyterLab.
2. Baixe o [desempenho_academico.csv](/assets/files/ciencia-de-dados/desempenho_academico.csv) e coloque-o em `data/raw/`.
3. Em um notebook dentro de `notebooks/`, use `Path` para montar o caminho até o CSV e exiba o caminho resolvido.
4. Escreva um README curto com pergunta, fonte dos dados e como executar seu notebook.

## Resumo

- Pastas claras separam dados brutos, dados tratados, código, saídas e documentação.
- Use caminhos relativos e `pathlib.Path` em vez de caminhos absolutos.
- Nunca edite os dados em `data/raw`.
- Registre dependências, decisões e instruções no README.

## Fontes e leituras

- [Python — pathlib](https://docs.python.org/3/library/pathlib.html)
- [JupyterLab — working with files](https://jupyterlab.readthedocs.io/en/latest/user/files.html)
- [DataLab — estrutura do projeto](https://github.com/myerco/projeto-ciencia-de-dados)
