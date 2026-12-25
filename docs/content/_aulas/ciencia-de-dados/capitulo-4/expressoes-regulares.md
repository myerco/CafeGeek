---
title: "Expressões regulares"
excerpt: "Use regex com Pandas para localizar padrões, extrair partes de textos e padronizar códigos e nomes com str.contains, extract e replace."
categories:
  - "ciencia-de-dados"
  - "capitulo-4"
date: 2026-12-24T08:48:05-04:00
order: 407
tags:
  - "Ciência de Dados"
  - "Pandas"
  - "Regex"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que são expressões regulares?

**Expressões regulares (regex)** são padrões que descrevem texto. Elas permitem responder perguntas como:

- este código começa com letras seguidas de hífen?
- este nome tem espaços extras no início ou no fim?
- como extrair o ano de um código como `BD-2026.1`?

No Pandas, os métodos de texto ficam no acessor `.str` e funcionam em Series de texto.

## 2. Fundamentos de regex

| Padrão | Significado | Exemplo que casa |
|---|---|---|
| `.` | qualquer caractere (exceto quebra de linha) | `a1` |
| `\d` | um dígito | `7` |
| `\w` | letra, dígito ou sublinhado | `a`, `7`, `_` |
| `\s` | espaço em branco | ` ` |
| `+` | uma ou mais repetições | `\d+` casa `2026` |
| `*` | zero ou mais repetições | `ab*` casa `a` e `abbb` |
| `?` | zero ou uma repetição | `colou?r` casa `color` e `colour` |
| `^` | início do texto | `^BD` |
| `$` | fim do texto | `1$` |
| `[abc]` | um caractere entre os listados | `[BD]` |
| `( ... )` | grupo de captura | extrair ano |
| `\|` | alternativa | `BD\|PY` |

Use **strings cruas** (`r"..."`) no Python para evitar que barras invertidas sejam interpretadas duas vezes:

```python
padrao = r"^BD-\d{4}\.\d$"
```

Esse padrão casa com `BD-2026.1` e `BD-2025.2`, mas não com `bd-2026.1` nem com `BD-2026.10`.

## 3. Base de exemplo

Para praticar, crie um DataFrame pequeno com códigos e nomes de cursos:

```python
import pandas as pd

cursos = pd.DataFrame({
    "codigo": ["BD-2026.1", "python-2026.1", "bd-2026.2", "Estat_2026.2", "BD-2026.1 "],
    "nome": ["  Banco de Dados ", "Programação", "banco de dados", "Estatística", "Banco de Dados"],
})
cursos
```

## 4. Localizando padrões com `str.contains`

```python
cursos["nome"].str.contains("banco", case=False, na=False)
```

`case=False` ignora maiúsculas/minúsculas; `na=False` trata ausentes como `False`. Para filtrar as linhas:

```python
cursos[cursos["nome"].str.contains("banco", case=False, na=False)]
```

Com regex mais elaborado:

```python
cursos[cursos["codigo"].str.contains(r"^(BD|PY)-", case=False, na=False)]
```

`str.match` verifica apenas o início; `str.fullmatch`, o texto inteiro; `str.contains`, qualquer posição.

## 5. Limpando textos com `.str`

Antes de comparar ou extrair, normalize:

```python
cursos["nome_limpo"] = (
    cursos["nome"]
    .str.strip()
    .str.lower()
)
cursos[["nome", "nome_limpo"]]
```

Outras operações úteis:

```python
cursos["codigo_limpo"] = cursos["codigo"].str.strip()
cursos["nome_maiusculo"] = cursos["nome_limpo"].str.upper()
```

Na base `desempenho_academico.csv`, os nomes de disciplinas já estão padronizados: `Banco de Dados`, `Estatistica`, `Matematica` e `Programacao`. Em bases reais, é comum encontrar `banco de dados`, `Banco de dados ` e `BD` para a mesma categoria. Normalizar evita grupos duplicados no `groupby`.

## 6. Extraindo partes com grupos nomeados

Use parênteses com `?P<nome>` para nomear as partes que deseja extrair:

```python
padrao = r"^(?P<sigla>[A-Za-z]+)-(?P<ano>\d{4})\.(?P<semestre>\d)$"

partes = cursos["codigo_limpo"].str.extract(padrao)
cursos = pd.concat([cursos, partes], axis=1)
cursos[["codigo_limpo", "sigla", "ano", "semestre"]]
```

Saída esperada (o código `Estat_2026.2` não casa com o padrão e fica com `NaN`):

```text
  codigo_limpo   sigla   ano semestre
0    BD-2026.1      BD  2026        1
1  python-2026.1  python  2026        1
2     bd-2026.2      bd  2026        2
3  Estat_2026.2     NaN   NaN      NaN
4    BD-2026.1      BD  2026        1
```

Depois, padronize a sigla:

```python
cursos["sigla"] = cursos["sigla"].str.upper()
```

Atenção: `str.extract` só captura grupos entre parênteses. Se o padrão não tiver grupos, ocorre erro; se não casar, o resultado é `NaN`.

## 7. Substituindo com `str.replace`

Para remover ou trocar trechos:

```python
cursos["codigo_formatado"] = (
    cursos["codigo_limpo"]
    .str.replace(r"[-_.]", " ", regex=True)
    .str.upper()
)
```

Resultado para o primeiro código: `BD 2026 1`.

Para substituições literais, em versões recentes do Pandas, pode-se usar `regex=False`:

```python
cursos["nome_sem_espacos"] = cursos["nome"].str.replace(" ", "_", regex=False)
```

Mencione sempre `regex=True` quando estiver usando um padrão. Em Pandas 2.x, o parâmetro tem valor padrão diferente de versões mais antigas; ser explícito evita ambiguidade.

## 8. Cuidados com regex

- Comece com padrões simples e teste em poucas linhas antes de aplicar na base inteira.
- Use `na=False` em `contains` para não propagar nulos.
- Lembre que `^` e `$` se referem ao texto completo; espaços extras fazem o padrão falhar.
- Evite regex para tarefas que métodos simples resolvem (como `str.strip`).
- Regex muito complexas são difíceis de manter; documente o padrão.

## Para praticar

1. Na base de cursos, selecione os códigos que terminam com `.1`.
2. Extraia a sigla e o ano de códigos no formato `SIGLA-AAAA.S`. O que acontece com `Estat_2026.2`?
3. Normalize a coluna `nome` removendo espaços e deixando tudo em minúsculas. Quantos nomes ficam iguais?
4. Substitua `-`, `_` e `.` por espaço em todos os códigos e deixe o resultado em maiúsculas.
5. Na base de desempenho, use `str.contains` para filtrar disciplinas que contenham a letra “a” no nome.

## Resumo

- Regex descrevem padrões de texto; no Pandas, use o acessor `.str`.
- `contains` filtra por ocorrência; `match` ancora no início; `extract` captura grupos.
- `strip`, `lower`, `upper` e `replace` padronizam textos.
- Grupos nomeados com `(?P<nome>...)` deixam a extração legível.
- Teste e documente padrões antes de aplicá-los em bases grandes.

## Fontes e leituras

- [Pandas — Working with text data](https://pandas.pydata.org/docs/user_guide/text.html)
- [Python — Regular expression operations](https://docs.python.org/3/library/re.html)
- [Pandas — str.extract](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.extract.html)
- [Pandas — str.replace](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.replace.html)
