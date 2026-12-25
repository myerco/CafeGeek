---
title: "O que é Ciência de Dados e o ciclo de vida dos dados"
excerpt: "Entenda o que é Ciência de Dados, quais são as etapas do ciclo de vida de um projeto e como uma pergunta orienta todo o trabalho."
categories:
  - "ciencia-de-dados"
  - "capitulo-1"
date: 2026-12-24T08:48:05-04:00
order: 101
tags:
  - "Ciência de Dados"
  - "Ciclo de vida"
  - "Introdução"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é Ciência de Dados?

**Ciência de Dados** é a área que combina estatística, programação e conhecimento do negócio para transformar dados em respostas úteis. A pergunta que orienta o trabalho é sempre mais importante do que a ferramenta: não começamos com “vou usar Pandas”, mas com “o que eu preciso descobrir?”.

Um cientista de dados pode ajudar a responder perguntas como:

- quais disciplinas concentram as maiores taxas de reprovação em uma base fictícia de estudantes?
- uma loja virtual vende mais em determinada região do país?
- quais variáveis parecem relacionadas ao consumo de energia em uma cidade?

O resultado do trabalho não é apenas um gráfico bonito ou um modelo complexo. É uma **resposta sustentada por evidências**, com limitações explicadas e decisão possível.

## 2. O ciclo de vida dos dados

Todo projeto de dados percorre etapas parecidas. O caminho não é rigorosamente linear — muitas vezes voltamos para coletar mais dados ou refazer uma transformação — mas organizar as etapas ajuda a saber onde estamos e o que falta.

<div class="mermaid">
flowchart LR
    A["1. Pergunta"] --> B["2. Coleta"]
    B --> C["3. Tratamento"]
    C --> D["4. Análise"]
    D --> E["5. Visualização"]
    E --> F["6. Comunicação"]
    F -. "novas perguntas" .-> A
</div>

### 2.1 Pergunta

A pergunta define o recorte: quais dados são necessários, qual período será analisado e qual critério indica sucesso. Uma pergunta vaga gera análise vaga.

- Vaga: “entender os estudantes”.
- Melhor: “na base fictícia de 2026.1, como a frequência se relaciona com a nota por disciplina?”.

### 2.2 Coleta

É a etapa de obter os dados em formato utilizável. As fontes podem ser arquivos CSV, planilhas, bancos de dados, APIs ou sensores. Na coleta registramos **origem, data de extração, licença e versão** dos dados.

### 2.3 Tratamento

Inclui inspeção, limpeza e transformação. Verificamos tipos, valores ausentes, duplicidades, nomes inconsistentes e regras de negócio. Também criamos variáveis derivadas, como uma coluna de situação (“Aprovado” ou “Revisar”).

### 2.4 Análise

É o momento de calcular indicadores, comparar grupos e investigar relações. A análise deve voltar à pergunta original e reconhecer o que os dados **não** permitem afirmar.

### 2.5 Visualização e comunicação

Gráficos e tabelas não são enfeite: ajudam a mostrar padrões e sustentar a conclusão. A comunicação deve ser honesta, informar a fonte dos dados e separar o que foi observado do que é interpretação.

## 3. Um exemplo aplicado

No DataLab, a base sintética `desempenho_academico.csv` tem quatro colunas:

| Coluna | Significado |
|---|---|
| `aluno_id` | identificador fictício do estudante |
| `disciplina` | nome da disciplina |
| `nota` | nota de 0 a 10 |
| `frequencia` | percentual de presença |

Com essa base, o ciclo ficaria assim:

1. **Pergunta:** estudantes com menor frequência tendem a ter notas menores?
2. **Coleta:** leitura do CSV no JupyterLab.
3. **Tratamento:** conferir tipos, valores ausentes e nomes de disciplinas.
4. **Análise:** calcular nota média por faixa de frequência.
5. **Visualização:** construir um gráfico de dispersão entre frequência e nota.
6. **Comunicação:** escrever a resposta, a força da evidência e as limitações.

Perceba que ainda não usamos sintaxe avançada. O raciocínio vem antes da ferramenta.

## 4. Dados, informação, conhecimento e decisão

A pirâmide DIKW ajuda a diferenciar os níveis:

- **Dado:** `nota = 8,5` e `frequencia = 92`.
- **Informação:** a média das notas de uma disciplina foi 7,5.
- **Conhecimento:** turmas com frequência mais alta apresentaram notas maiores nessa amostra.
- **Decisão:** propor acompanhamento pedagógico para estudantes com frequência inferior a 75%.

A Ciência de Dados atua principalmente na passagem de dados para informação e conhecimento, apoiando a decisão — mas a decisão final é humana e precisa considerar contexto e ética.

## 5. Limites do trabalho

Toda análise tem limites. A base de exemplo tem poucos registros, é fictícia e representa apenas um recorte. Portanto, não podemos generalizar os resultados para todos os estudantes do Brasil. Reconhecer isso não enfraquece a análise: torna a conclusão mais confiável.

## Para praticar

1. Escolha um tema de seu interesse e escreva uma pergunta de dados que comece com “Como...”, “Quais...” ou “Existe relação entre...”.
2. Para essa pergunta, indique quais dados você precisaria coletar e quais seriam os riscos de privacidade.
3. Classifique cada frase como dado, informação, conhecimento ou decisão:
   - “A frequência média foi 84%.”
   - “A nota do aluno 1001 é 8,5.”
   - “Parece haver associação entre frequência e nota.”
   - “Vamos oferecer reforço aos estudantes com frequência abaixo de 75%.”

## Resumo

- Ciência de Dados transforma dados em respostas úteis e verificáveis.
- O ciclo pergunta → coleta → tratamento → análise → visualização → comunicação é iterativo.
- A pergunta e o contexto vêm antes da ferramenta.
- Toda conclusão deve explicitar seus limites.

## Fontes e leituras

- [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados)
- [Projeto Jupyter — documentação](https://docs.jupyter.org/en/latest/)
- [Pandas — User Guide](https://pandas.pydata.org/docs/user_guide/index.html)
