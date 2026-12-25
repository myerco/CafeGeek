---
title: "Fontes de dados: Brasil e Kaggle"
excerpt: "Conheça portais brasileiros de dados abertos, o Kaggle e um checklist para escolher datasets confiáveis, éticos e adequados à sua pergunta."
categories:
  - "ciencia-de-dados"
  - "capitulo-2"
date: 2026-12-24T08:48:05-04:00
order: 204
tags:
  - "Ciência de Dados"
  - "Datasets"
  - "Dados Abertos"
sidebar:
  nav: ciencia-de-dados
---

## 1. Onde encontrar dados?

Existem milhares de datasets públicos. O desafio não é achar “qualquer dados”, mas escolher uma fonte adequada à pergunta, com licença clara, qualidade conhecida e uso ético.

Nesta aula, organizamos as fontes em dois grupos: portais brasileiros e plataformas internacionais, com destaque para o Kaggle.

## 2. Datasets do Brasil

### dados.gov.br

Portal federal de dados abertos com catálogos de diversos órgãos. Útil para descobrir conjuntos de dados públicos e baixar arquivos em CSV, JSON e outros formatos.

- Site: [dados.gov.br](https://dados.gov.br/)

### Base dos Dados

Organização que mantém uma plataforma pública com dados socioeconômicos tratados, com padronização de variáveis e possibilidade de consulta via SQL e pacotes em Python/R.

- Site: [basedosdados.org](https://basedosdados.org/)

### IBGE

Instituto Brasileiro de Geografia e Estatística. Produz estatísticas populacionais, econômicas, sociais e geográficas, além de APIs de dados.

- Site: [ibge.gov.br](https://www.ibge.gov.br/)
- Estatísticas: [ibge.gov.br/estatisticas](https://www.ibge.gov.br/estatisticas/)

### INEP — Dados Abertos

Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira. Disponibiliza microdados e sinopses do Censo Escolar, Censo da Educação Superior, ENEM, ENADE e outras avaliações.

- Site: [INEP — Dados Abertos](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos)

### DATASUS

Departamento de Informática do SUS. Disponibiliza sistemas de informação e transferência de arquivos sobre saúde no Brasil.

- Site: [datasus.saude.gov.br](https://datasus.saude.gov.br/transferencia-de-arquivos/)

### Portal da Transparência

Controladoria-Geral da União. Publica dados abertos de despesas, contratos, licitações, servidores, viagens e transferências.

- Site: [Portal da Transparência — Dados Abertos](https://portaldatransparencia.gov.br/download-de-dados)

> **Cuidado:** dados abertos não significam dados sem restrições. Microdados podem conter informações pessoais ou permitir reidentificação. Verifique a licença, a finalidade e, sempre que possível, prefira bases agregadas.

## 3. Kaggle e datasets internacionais

O [Kaggle](https://www.kaggle.com/datasets) é uma plataforma com milhares de datasets enviados pela comunidade. Ele oferece também notebooks e competições, mas a qualidade e a licença variam bastante: qualquer pessoa pode publicar uma base.

Dois exemplos úteis:

- [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce): dados públicos de pedidos de e-commerce no Brasil, com cerca de 100 mil pedidos e várias tabelas relacionadas. Ótimo para estudar relacionamentos, mas exige atenção ao tamanho e à licença.
- Termos de busca como *student performance* e *Palmer Penguins* levam a bases menores, comuns em cursos introdutórios. Prefira versões com documentação clara e origem informada.

Outras fontes internacionais conhecidas: UCI Machine Learning Repository, Our World in Data, data.gov (EUA) e portais estatísticos nacionais.

## 4. Checklist para escolher um dataset

Antes de baixar e analisar, faça estas perguntas:

1. **Origem:** quem produziu os dados? Existe documentação?
2. **Licença:** posso usar, adaptar e redistribuir? Preciso citar a fonte?
3. **Dicionário de dados:** cada coluna tem significado e unidade claros?
4. **Atualidade:** qual o período coberto? Os dados estão atualizados?
5. **Qualidade:** há valores ausentes, duplicidades ou inconsistências?
6. **Tamanho:** consigo processar a base no meu ambiente?
7. **Privacidade:** contém dados pessoais ou sensíveis? Posso anonimizar?
8. **Adequação:** a base realmente responde à minha pergunta?

Se faltar informação em vários itens, procure outra fonte ou documente claramente as incertezas.

## 5. Exemplo de registro de fonte

```text
Dataset: desempenho_academico.csv
Origem: DataLab — Laboratório de Ciência de Dados
Licença: MIT (código didático do projeto)
Natureza: dados fictícios, 10 registros
Campos: aluno_id, disciplina, nota, frequencia
Data de obtenção: 2026-12-24
Uso pretendido: exercícios de análise exploratória
Riscos: nenhum dado pessoal real; amostra pequena, sem generalização
```

Esse registro pode ficar no README do projeto ou em uma célula Markdown do notebook.

## 6. Datasets brasileiros e a LGPD

Mesmo em portais oficiais, verifique se a base contém dados pessoais. Ao usar microdados:

- remova ou mascare identificadores diretos;
- avalie o risco de reidentificação por combinação de campos;
- trabalhe com recortes e agregações quando possível;
- não tente identificar pessoas;
- siga a licença e os termos do portal.

## Para praticar

1. Escolha uma pergunta de dados e encontre duas fontes candidatas: uma brasileira e uma no Kaggle. Compare pelo checklist.
2. Preencha uma ficha de registro de fonte para o dataset escolhido.
3. Explique por que uma base “aberta” pode ainda exigir cuidados de privacidade.

## Resumo

- O Brasil tem portais ricos em dados abertos: dados.gov.br, Base dos Dados, IBGE, INEP, DATASUS e Portal da Transparência.
- O Kaggle é útil, mas a qualidade e a licença dos datasets variam.
- Avalie origem, licença, dicionário, qualidade, tamanho, privacidade e adequação.
- Registre sempre a fonte e as condições de uso.

## Fontes e leituras

- [dados.gov.br](https://dados.gov.br/)
- [Base dos Dados](https://basedosdados.org/)
- [IBGE](https://www.ibge.gov.br/)
- [INEP — Dados Abertos](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos)
- [DATASUS](https://datasus.saude.gov.br/transferencia-de-arquivos/)
- [Portal da Transparência](https://portaldatransparencia.gov.br/download-de-dados)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
