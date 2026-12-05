---
description: Gera 10 questões de múltipla escolha de Banco de Dados com base nas aulas locais em Markdown
agent: build
---

Leia obrigatoriamente os seguintes arquivos de aula diretamente do repositório
local antes de gerar qualquer questão:

- `docs/content/_aulas/banco-de-dados/03-modelo-de-dados/0310-normalizacao-de-banco-de-dados.md`
- `docs/content/_aulas/banco-de-dados/03-modelo-de-dados/0309-especializacao-e-generalizacao.md`
- `docs/content/_aulas/banco-de-dados/03-modelo-de-dados/0306-dependencia-de-existencia.md`
- `docs/content/_aulas/banco-de-dados/03-modelo-de-dados/0308-auto-relacionamento.md`

*(Nota: caso os arquivos estejam dentro de uma collection como `_aulas/` ou
outra subpasta, localize-os via `glob` antes de prosseguir.)*

### Esquema de Dados Base

Utilize exclusivamente as três estruturas tabulares abaixo como domínio prático
das questões:

1. **Tabela 1 (Alocação de Itens):** `numero_item`, `descricao_item`,
   `quantidade_item`, `cpf_membro_responsavel`, `nome_membro_responsavel`,
   `codigo_funcao_responsavel`, `nome_funcao_responsavel`.
2. **Tabela 2 (Membros e Hierarquia):** `cpf_membro`, `nome_membro`, `sexo`,
   `cpf_chefe`.
3. **Tabela 3 (Registro de Votos):** `cpf_membro_votante`,
   `cpf_membro_votado`.

### Estrutura da Avaliação (10 Questões - Fácil a Difícil)

Elabore 10 questões inéditas de múltipla escolha (`a`, `b`, `c`, `d`, `e`,
apenas uma correta), ordenadas por dificuldade crescente:

- **Q01 [Fácil - Conceitual | Normalização]:** Violação de Forma Normal na
  Tabela 1 por dependências transitivas (conforme o arquivo `0310`).
- **Q02 [Fácil - Conceitual | Auto-relacionamento]:** Papel da chave estrangeira
  recursiva `cpf_chefe` na Tabela 2 e obrigatoriedade de nulabilidade no topo da
  hierarquia (conforme o arquivo `0308`).
- **Q03 [Fácil - SQL PostgreSQL | DDL]:** Comando `CREATE TABLE` no PostgreSQL
  para a Tabela 2 com `PRIMARY KEY` e `FOREIGN KEY` recursiva.
- **Q04 [Médio - Conceitual | Auto-relacionamento N:N]:** Materialização
  relacional na Tabela 3 de auto-relacionamento N:N, chave primária composta e
  restrição de autovoto (conforme o arquivo `0308`).
- **Q05 [Médio - Conceitual | Dependência de Existência]:** Aplicação de
  entidade fraca, chave parcial e relacionamento identificador sobre os
  itens/votos das tabelas (conforme o arquivo `0306`).
- **Q06 [Médio - SQL PostgreSQL | DML/Normalização]:** Script SQL (PostgreSQL)
  para decompor e migrar a Tabela 1 para 3FN (`Funcao`, `Membro`, `Item`) usando
  `INSERT INTO ... SELECT DISTINCT`.
- **Q07 [Médio - SQL PostgreSQL | Self-Join]:** Consulta com `LEFT JOIN` na
  Tabela 2 listando membro e respectivo chefe imediato (incluindo quem não tem
  chefe).
- **Q08 [Difícil - Conceitual | Especialização/Generalização]:** Extensão da
  Tabela 2 em subtipos, estratégias de mapeamento relacional e restrições de
  disjunção/completude (conforme o arquivo `0309`).
- **Q09 [Difícil - SQL PostgreSQL | Agregação]:** Consulta com `LEFT JOIN`,
  `COALESCE` e `GROUP BY` entre Tabela 2 e Tabela 3 para contar votos recebidos
  (incluindo zero votos) filtrando por chefes ou agrupando por sexo.
- **Q10 [Difícil - SQL PostgreSQL | CTE Recursiva]:** Consulta `WITH RECURSIVE`
  na Tabela 2 para percorrer toda a cadeia hierárquica de comando e calcular o
  nível hierárquico.

### Saída Esperada

Salve o resultado completo (enunciados + gabarito comentado explicando a correta
e o erro de cada distrator) em um novo arquivo Markdown no caminho
`avaliacoes/$1.md` (ou `avaliacoes/prova-bd.md` caso nenhum nome seja
informado).
