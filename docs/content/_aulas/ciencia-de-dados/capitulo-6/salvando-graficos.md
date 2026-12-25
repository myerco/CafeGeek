---
title: "Salvando gráficos"
excerpt: "Salve figuras com savefig em PNG, SVG e PDF, escolha resolução e área de corte, organize os arquivos e documente cada gráfico."
categories:
  - "ciencia-de-dados"
  - "capitulo-6"
date: 2026-12-24T08:48:05-04:00
order: 606
tags:
  - "Ciência de Dados"
  - "Matplotlib"
  - "Savefig"
sidebar:
  nav: ciencia-de-dados
---

## 1. Por que salvar os gráficos?

Um notebook exibe gráficos na tela, mas um relatório, apresentação ou repositório precisa de arquivos de imagem. Salvar figuras permite:

- reutilizar o gráfico fora do Jupyter;
- documentar a análise com figuras versionadas;
- manter consistência de resolução e formato;
- facilitar revisão por outras pessoas.

O método é `fig.savefig()` (ou `plt.savefig()`, quando se usa a figura atual). Prefira `fig.savefig()` no estilo orientado a objetos.

## 2. Salvando a figura

```python
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(Path("..") / "data" / "raw" / "desempenho_academico.csv")

resumo = (
    df.groupby("disciplina")
      .agg(nota_media=("nota", "mean"))
      .round(2)
      .sort_values("nota_media", ascending=False)
)

fig, ax = plt.subplots(figsize=(8, 4))
barras = ax.bar(resumo.index, resumo["nota_media"], color="#0f766e")
ax.bar_label(barras, fmt="%.2f", padding=3)
ax.set_title("Nota média por disciplina — dados fictícios (n = 10)")
ax.set_ylabel("Nota média")
ax.set_ylim(0, 10)
fig.tight_layout()

saida = Path("..") / "outputs" / "figuras"
saida.mkdir(parents=True, exist_ok=True)

fig.savefig(saida / "nota_media_por_disciplina.png", dpi=300, bbox_inches="tight")
```

Pontos importantes:

- `saida.mkdir(parents=True, exist_ok=True)` cria a pasta se não existir;
- `dpi=300` define a resolução (pontos por polegada);
- `bbox_inches="tight"` corta o espaço em branco ao redor, evitando rótulos cortados;
- o formato é inferido pela extensão do arquivo.

## 3. Salvando antes ou depois de `plt.show()`?

Salve **antes** de exibir a figura:

```python
fig.savefig(saida / "grafico.png", dpi=300, bbox_inches="tight")
plt.show()
```

Em alguns backends interativos, `plt.show()` pode limpar a figura atual; além disso, no JupyterLab a figura já aparece automaticamente ao final da célula. Salvar antes evita descobrir depois que o arquivo saiu em branco.

## 4. Formatos de arquivo

| Formato | Melhor uso | Observações |
|---|---|---|
| **PNG** | web, apresentações, documentos | raster; bom para gráficos com áreas e transparência |
| **SVG** | web, relatórios vetoriais | vetorial; permite editar e ampliar sem perder qualidade |
| **PDF** | artigos, impressão | vetorial; ideal para figuras com texto e linhas |
| **JPG** | fotografias | evite para gráficos; compressão cria artefatos ao redor de textos |

Na prática, PNG em alta resolução (150–300 dpi) atende a maioria dos relatórios e sites. Para publicação acadêmica, prefira PDF ou SVG vetoriais.

```python
fig.savefig(saida / "nota_media_por_disciplina.svg", bbox_inches="tight")
fig.savefig(saida / "nota_media_por_disciplina.pdf", bbox_inches="tight")
```

Ao salvar em SVG/PDF, o texto pode ser convertido em curvas ou permanecer como texto, dependendo da configuração. Para editabilidade, teste no seu ambiente.

## 5. Resolução e tamanho

- `dpi=100` é suficiente para rascunhos e tela;
- `dpi=150` é um bom equilíbrio para documentos;
- `dpi=300` é o padrão para impressão de qualidade.

A resolução em pixels é aproximadamente `largura_em_polegadas × dpi`. Uma figura `figsize=(8, 4)` em 300 dpi gera cerca de 2400 × 1200 pixels. Evite DPI exagerado em figuras que serão exibidas pequenas na web: o arquivo fica pesado sem ganho visual.

Para controlar a área salva:

```python
fig.savefig(
    saida / "grafico.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.1,
    facecolor="white",
)
```

`pad_inches` adiciona uma margem; `facecolor="white"` garante fundo branco em vez de transparente, útil para documentos.

## 6. Nomes de arquivo e organização

Use nomes descritivos, sem espaços e com prefixo numérico quando houver sequência:

```text
outputs/figuras/
├── 01_nota_media_por_disciplina.png
├── 02_frequencia_nota.png
└── 03_distribuicao_notas.png
```

Evite `grafico.png`, `figura_final.png` e `nova_versao2.png`. Se a figura for regenerada com mudanças, o nome estável ajuda a rastrear a origem no código. Registre no README qual script/notebook gera cada arquivo.

## 7. Documentando cada figura

Uma figura sem contexto envelhece mal. Ao salvar para entrega, registre:

- **título e pergunta** que a figura responde;
- **fonte dos dados** (dataset, versão, data de extração);
- **tamanho da amostra** e filtros aplicados;
- **como reproduzir**: notebook ou script que gera o arquivo;
- **limitações** (dados fictícios, grupos pequenos etc.).

Exemplo de legenda:

> **Figura 1.** Nota média por disciplina na base fictícia `desempenho_academico.csv` (n = 10; 2 a 3 estudantes por disciplina). Fonte: DataLab. Gerada por `notebooks/03_analise.ipynb`.

## 8. Erros comuns

- salvar depois de `plt.show()`;
- esquecer de criar a pasta e receber `FileNotFoundError`;
- usar JPG para gráficos com texto pequeno;
- salvar com DPI muito baixo e depois ampliar a imagem;
- sobrescrever figuras sem controle;
- não incluir a figura no README ou no relatório.

## Para praticar

1. Crie e salve um gráfico de barras em PNG com 150 dpi e outro com 300 dpi. Compare o tamanho dos arquivos.
2. Salve o mesmo gráfico em SVG e abra no navegador para observar a qualidade ao ampliar.
3. Organize a pasta `outputs/figuras/` e salve três gráficos com nomes prefixados.
4. Escreva uma legenda completa para uma das figuras, com fonte, `n` e limitações.

## Resumo

- `fig.savefig()` salva a figura; crie a pasta com `Path.mkdir(parents=True, exist_ok=True)`.
- Salve antes de `plt.show()`.
- PNG é prático para web/relatórios; SVG e PDF são vetoriais; evite JPG para gráficos.
- `dpi`, `bbox_inches` e `facecolor` controlam resolução, corte e fundo.
- Nomes descritivos e legendas completas tornam as figuras reutilizáveis.

## Fontes e leituras

- [Matplotlib — API: savefig](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html)
- [Matplotlib — quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Pathlib — Python](https://docs.python.org/3/library/pathlib.html)
