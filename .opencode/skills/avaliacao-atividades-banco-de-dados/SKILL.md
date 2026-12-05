---
name: avaliacao-atividades-banco-de-dados
description: Use ao criar, revisar, avaliar ou entregar atividades acadêmicas de Banco de Dados do CafeGeek — modelagem ER em Mermaid, normalização 1FN/2FN/3FN, script SQL PostgreSQL, procedures/functions/triggers, consultas e relatório em Markdown. Cobre rubrica de notas, penalidades, estrutura obrigatória de entrega, nomenclatura e checklist final.
---

# Avaliação de Atividades de Banco de Dados

Skill derivada do documento de regras das atividades (fonte canônica):
`docs/content/_aulas/banco-de-dados/08-atividades/0805-regras-das-atividades.md`
e do modelo de entrega em `.../08-atividades/_README-MODELO.md`.
Sempre que houver dúvida, **leia esses arquivos** — eles prevalecem sobre este resumo.

## Quando usar

- Redigir ou revisar o enunciado/atividade de banco de dados.
- Produzir um diagrama ER (Mermaid) + normalização para um domínio.
- Escrever procedures, functions, triggers e consultas PostgreSQL.
- Gerar o arquivo `.md` de entrega e validar contra a rubrica.
- Atribuir nota a uma entrega, aplicando pesos e penalidades.

## Fluxo de trabalho

1. **Ler a regra negocial completa** antes de qualquer diagrama ou código.
2. **Brainstorm de entidades** e identificação de atributos/relacionamentos.
3. **Modelar em Mermaid** e validar em <https://mermaid.live/> (renderização sem erros).
4. **Normalizar**: 1FN → 2FN → 3FN (mínimo exigido é **3FN**).
5. **Gerar scripts SQL** PostgreSQL (`CREATE TABLE`, `INSERT`, views, functions, procedures, triggers) com comentários.
6. **Executar e testar** (inclusive casos extremos: NULL, 0, string vazia).
7. **Documentar** justificativas técnicas, log da IA e erros corrigidos.
8. **Revisar o checklist** antes de entregar.

## Rubrica — Modelo de Dados (5 × 20% = 100%)

| # | Critério | Penalidade |
|---|---|---|
| 1 | Análise da regra negocial (entidades, atributos, 1FN/2FN/3FN) | -50% se violar qualquer FN |
| 2 | Sintaxe Mermaid renderizável sem erros | -50% se não renderizar |
| 3 | Cardinalidades adequadas (`||`, `o|`, `|}`, `o{`, reflexivos, FK) | -50% se incorretas |
| 4 | Atributos completos (tipos, PK, FK, UK, NOT NULL, sem redundância) | -50% se faltarem/omissos |
| 5 | Documentação e justificativa das decisões de modelagem | -50% se ausente |

## Rubrica — Comandos PostgreSQL (10% + 10% + 80%)

| # | Critério | Peso | Penalidades |
|---|---|---|---|
| 1 | Log da conversa com IA (link ou `.txt`, iterativo e marcado) | 10% | -30% ausente/vago |
| 2 | Detecção e correção de alucinações da IA (documentadas) | 10% | -50% aceitar sem questionar |
| 3 | Código final funcional (sintaxe PG, comentários, execução, EXCEPTION) | 80% | ver abaixo |

Penalidades do critério 3:
- Erro de sintaxe PostgreSQL: **-50%**
- Implementação sobre modelo incorreto: **-50%**
- Falta de comentários explicativos: **-20%**
- Sem comprovação de execução (print/screenshot): **-30%**
- Sem tratamento de erros em procedures complexas: **-15%**

## Estrutura obrigatória do entregável (`.md`)

1. **Cabeçalho** — título, aluno(s), turma, data.
2. **Resumo Executivo** — 2–3 parágrafos sobre a regra negocial.
3. **Diagrama Mermaid** — modelo ER renderizável.
4. **Justificativas Técnicas** — decisões de modelagem e normalização.
5. **Scripts SQL** — `CREATE TABLE`, `INSERT`, procedures/functions comentados.
6. **Testes e Resultados** — screenshots/saída de execução.
7. **Log da Conversa** — link ou histórico da interação com a IA.
8. **Conclusões** — aprendizados e dificuldades.

**Nomenclatura:** `ATIVIDADE-grupo-XX-sobrenome-aluno.md`
(ex.: `03-modelo-dados-grupo-01-silva.md`, `04-sql-procedures-grupo-02-santos.md`).
**Formato:** somente `.md` — nunca `.docx`, `.pdf`, `.zip` ou `.rar`.

## Convenções de código

### Mermaid ER
```mermaid
erDiagram
    CLIENTE ||--o{ PEDIDO : faz
    PEDIDO }o--|| CLIENTE : realizado_por
    CLIENTE {
        int id PK
        string nome UK
        string email
    }
```
Marcadores: `||` um-para-um, `o|` zero-ou-um, `|}` um-para-muitos, `o{` zero-ou-muitos. Marque `PK`, `FK`, `UK` e o tipo em cada atributo.

### Function/Procedure PostgreSQL
```sql
-- Descrição geral, parâmetros e retorno
CREATE OR REPLACE FUNCTION sp_exemplo(p_id INT)
RETURNS DECIMAL AS $$
DECLARE
    v_total DECIMAL := 0; -- evita retorno NULL
BEGIN
    SELECT COALESCE(SUM(valor), 0) INTO v_total
    FROM pedidos WHERE id = p_id;

    RETURN v_total;
EXCEPTION WHEN OTHERS THEN
    RAISE NOTICE 'Erro na execução: %', SQLERRM;
    RETURN NULL;
END;
$$ LANGUAGE plpgsql;

-- Teste de execução
SELECT sp_exemplo(1);
```
Boas práticas: nomes descritivos, `COALESCE`/tratamento de NULL, CTEs para lógica complexa, índices para dados grandes, evitar N+1.

## Erros comuns a evitar

**Modelagem:** tabelas em 1FN/2FN, atributos redundantes, falta de PK/FK, cardinalidades inconsistentes, sintaxe Mermaid inválida.

**SQL:** funções inexistentes na IA (ex.: `STRING_LENGTH` → use `LENGTH`), colunas/tabelas inexistentes, sintaxe MySQL (`LIMIT 5, 10` → `LIMIT 10 OFFSET 5`), falta de `EXCEPTION`, ausência de comentários.

**Documentação:** log da IA sem anotações, código/diagrama sem justificativa.

## Checklist antes da entrega

- [ ] Diagrama renderiza sem erros no Mermaid Live Editor
- [ ] Todas as entidades em 3FN
- [ ] Todos os campos com tipo de dado
- [ ] PK marcadas; FK marcadas
- [ ] Cardinalidades coerentes com a regra negocial
- [ ] Sintaxe PostgreSQL correta
- [ ] Procedures/Functions comentadas
- [ ] Testes executados e resultados documentados (screenshots)
- [ ] Log da conversa com IA incluído
- [ ] Justificativas técnicas explicam as decisões
- [ ] Arquivo `.md` com nome no padrão; sem ZIP/PDF/DOCX
- [ ] Sem erros de ortografia/ digitação

## Ao avaliar uma entrega

- Percorra os critérios do Modelo de Dados e dos Comandos PostgreSQL aplicando os pesos.
- Aplique cada penalidade explicitamente e mostre o cálculo (ex.: "-20% por falta de comentários").
- Aponte alucinações da IA que o aluno **deixou passar** vs. as que **detectou e corrigiu**.
- Cite evidências (arquivo, linha, trecho) ao justificar a nota.
