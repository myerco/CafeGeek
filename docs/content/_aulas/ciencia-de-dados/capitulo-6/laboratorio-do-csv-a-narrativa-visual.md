---
title: "Laboratório: do CSV à narrativa visual"
excerpt: "Construa três gráficos com Matplotlib a partir da base de desempenho acadêmico, salve as figuras e escreva uma conclusão com achados e limitações."
categories:
  - "ciencia-de-dados"
  - "capitulo-6"
date: 2026-12-24T08:48:05-04:00
order: 607
tags:
  - "Ciência de Dados"
  - "Matplotlib"
  - "Laboratório"
sidebar:
  nav: ciencia-de-dados
---

## 1. Objetivo

Vamos transformar a análise da base fictícia `desempenho_academico.csv` em três figuras claras e em um pequeno texto de comunicação. O foco não é fazer muitos gráficos, mas escolher poucos que respondam à pergunta e sustentem uma conclusão honesta.

**Pergunta motriz:** como frequência e nota se distribuem entre as disciplinas e se relacionam na amostra?

Ao final, você terá:

- um notebook com o código reproduzível;
- três figuras salvas em `outputs/figuras/`;
- um resumo com achados e limitações.

## 2. Preparação

Em um notebook na pasta `notebooks/`:

```python
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

caminho = Path("..") / "data" / "raw" / "desempenho_academico.csv"
df = pd.read_csv(caminho)

df_analise = df.copy()
aprovado = (df_analise["nota"] >= 7) & (df_analise["frequencia"] >= 75)
df_analise["situacao"] = np.where(aprovado, "Aprovado", "Revisar")

saida = Path("..") / "outputs" / "figuras"
saida.mkdir(parents=True, exist_ok=True)

print("Registros:", len(df_analise))
print(df_analise["situacao"].value_counts())
```

Resultado: 10 registros, sendo 6 Aprovado e 4 Revisar.

## 3. Figura 1 — nota média por disciplina

**Pergunta:** quais disciplinas apresentam maiores médias nesta amostra?

```python
resumo = (
    df_analise.groupby("disciplina")
      .agg(alunos=("aluno_id", "count"), nota_media=("nota", "mean"))
      .round(2)
      .sort_values("nota_media", ascending=False)
)

rotulos = [
    f"{disciplina}\n(n={alunos})"
    for disciplina, alunos in zip(resumo.index, resumo["alunos"])
]

fig, ax = plt.subplots(figsize=(8, 4.5))
barras = ax.bar(rotulos, resumo["nota_media"], color="#0f766e")
ax.bar_label(barras, fmt="%.2f", padding=3)

ax.set_title("Nota média por disciplina — dados fictícios (n = 10)")
ax.set_ylabel("Nota média (0 a 10)")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

fig.tight_layout()
fig.savefig(saida / "01_nota_media_por_disciplina.png", dpi=300, bbox_inches="tight")
plt.show()
```

**Leitura:** Banco de Dados tem a maior média (7,83) e Matemática a menor (6,15). Os rótulos `(n=3)` e `(n=2)` lembram que os grupos são muito pequenos.

## 4. Figura 2 — frequência × nota

**Pergunta:** estudantes com maior frequência tendem a ter notas maiores nesta amostra?

```python
cores = {"Aprovado": "#0f766e", "Revisar": "#d97706"}

fig, ax = plt.subplots(figsize=(7, 5))

for situacao, cor in cores.items():
    grupo = df_analise[df_analise["situacao"] == situacao]
    ax.scatter(
        grupo["frequencia"],
        grupo["nota"],
        label=situacao,
        color=cor,
        s=80,
        edgecolor="white",
    )

ax.axvline(75, color="#64748b", linestyle="--", linewidth=1, label="Frequência mínima (75%)")
ax.axhline(7, color="#64748b", linestyle=":", linewidth=1, label="Nota mínima (7)")

ax.set_title("Frequência × nota — dados fictícios (n = 10)")
ax.set_xlabel("Frequência (%)")
ax.set_ylabel("Nota")
ax.set_xlim(55, 100)
ax.set_ylim(4, 10)
ax.legend(loc="lower right", fontsize=8)
ax.grid(linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

fig.tight_layout()
fig.savefig(saida / "02_frequencia_nota.png", dpi=300, bbox_inches="tight")
plt.show()
```

**Leitura:** os pontos seguem uma tendência positiva — frequências mais altas aparecem junto com notas mais altas. As linhas tracejadas mostram os critérios de aprovação. Os quatro estudantes em “Revisar” ficam fora de pelo menos um dos critérios.

## 5. Figura 3 — distribuição das notas

**Pergunta:** como as notas se distribuem na amostra?

```python
fig, ax = plt.subplots(figsize=(8, 4))

ax.hist(
    df_analise["nota"],
    bins=[4, 5.5, 7, 8.5, 10],
    color="#0ea5e9",
    edgecolor="white",
)

ax.set_title("Distribuição das notas — dados fictícios (n = 10)")
ax.set_xlabel("Nota")
ax.set_ylabel("Quantidade de estudantes")
ax.set_xticks([4, 5.5, 7, 8.5, 10])
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

fig.tight_layout()
fig.savefig(saida / "03_distribuicao_notas.png", dpi=300, bbox_inches="tight")
plt.show()
```

**Leitura:** a amostra tem notas entre 4,5 e 9,2, com maior concentração entre 7 e 9,2. Com poucos dados, a forma do histograma depende dos intervalos escolhidos; por isso os limites dos bins foram informados explicitamente.

## 6. Escrevendo a narrativa

Um relatório curto pode seguir esta estrutura:

```markdown
## Pergunta
Como frequência e nota se distribuem entre as disciplinas e se relacionam
na base fictícia de desempenho acadêmico?

## Dados
DataLab — desempenho_academico.csv, 10 registros fictícios, sem valores ausentes.
Critério de aprovação adotado: nota >= 7 e frequência >= 75%.

## Achados
- 6 estudantes atendem aos dois critérios e 4 ficam em revisão.
- Banco de Dados tem a maior média (7,83) e Matemática a menor (6,15),
  com 2 a 3 estudantes por disciplina.
- Estudantes com nota >= 7 têm frequência média de 89,5%, contra 74,5%
  entre os com nota < 7.

## Limitações
- Amostra pequena e fictícia; não representa estudantes reais.
- Não há informação sobre tempo de estudo, metodologia ou contexto.
- Os resultados são descritivos e não estabelecem causalidade.

## Figuras
1. outputs/figuras/01_nota_media_por_disciplina.png
2. outputs/figuras/02_frequencia_nota.png
3. outputs/figuras/03_distribuicao_notas.png
```

## 7. Checklist de qualidade

Antes de considerar o laboratório concluído, verifique:

- [ ] o notebook executa de cima para baixo após reiniciar o kernel;
- [ ] os dados são lidos de um caminho relativo funcional;
- [ ] as figuras têm título, eixos com unidade, legenda quando necessário e fonte/`n`;
- [ ] as cores têm significado e não dependem apenas delas para comunicar;
- [ ] as três imagens foram salvas em `outputs/figuras/` e abrem corretamente;
- [ ] a conclusão separa achado de interpretação e apresenta limitações;
- [ ] nenhum dado pessoal real foi usado.

## 8. Desafio extra

1. Adicione uma quarta figura comparando a frequência média entre Aprovado e Revisar.
2. Refaça a Figura 1 em barras horizontais com uma única cor de destaque para a maior média.
3. Escreva uma legenda de figura com fonte, `n` e limitação.
4. Troque a paleta de cores da Figura 2 por outra paleta acessível e compare a legibilidade em escala de cinza.

## Fontes e leituras

- [Matplotlib — quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Matplotlib — API: savefig](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html)
- [Pandas — chart visualization](https://pandas.pydata.org/docs/user_guide/visualization.html)
- [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados)
