---
title: "JupyterLab: interface, notebooks e kernels"
excerpt: "Conheça a interface do JupyterLab, entenda células de código e Markdown, modos de edição e o papel do kernel na execução."
categories:
  - "ciencia-de-dados"
  - "capitulo-3"
date: 2026-12-24T08:48:05-04:00
order: 301
tags:
  - "Ciência de Dados"
  - "JupyterLab"
  - "Notebook"
sidebar:
  nav: ciencia-de-dados
---

## 1. O que é JupyterLab?

**JupyterLab** é uma interface web para computação interativa. Com ela você cria notebooks (`.ipynb`) que reúnem código executável, texto explicativo, imagens, tabelas e gráficos em um único documento.

No DataLab, o JupyterLab fica disponível em `http://localhost:8888`, protegido pelo token definido em `JUPYTER_TOKEN`. Ao abrir, você já está dentro do diretório de trabalho do contêiner (no projeto, `/home/jovyan/work`).

Um notebook é útil para explorar dados, documentar decisões e compartilhar análises. Ele não é um bom lugar para segredos, senhas ou dados pessoais.

## 2. Componentes da interface

A interface do JupyterLab tem três áreas principais:

- **Barra de menus:** Arquivo, Editar, Exibir, Executar, Kernel, Abas, Configurações e Ajuda.
- **Barra lateral esquerda:** navegador de arquivos, lista de abas e kernels em execução, palette de comandos, índice (table of contents) e gerenciador de extensões.
- **Área de trabalho central:** onde ficam abertos os notebooks, editores de texto, terminais e consoles, organizados em abas que podem ser divididas.

Na barra lateral, o **File Browser** mostra as pastas e arquivos do seu espaço de trabalho. É por ele que você cria, renomeia, move e abre arquivos.

## 3. Notebooks e células

Um notebook é formado por **células**. As duas mais usadas são:

- **Célula de código:** contém Python (ou outra linguagem do kernel). Ao executar, mostra o resultado abaixo.
- **Célula Markdown:** contém texto formatado com títulos, listas, links, tabelas e até equações. Não é executada como código; é renderizada com `Shift+Enter`.

Exemplo de célula de código:

```python
nome = "Ciência de Dados"
print(f"Bem-vindo ao curso de {nome}!")
```

Exemplo de célula Markdown:

```markdown
## Minha primeira análise

Nesta seção vou investigar a relação entre frequência e nota.
```

Use Markdown para explicar **por que** você fez algo. Um notebook com código sem contexto é difícil de revisar e de reproduzir.

## 4. Kernel: o motor de execução

O **kernel** é o processo que executa o código do notebook. No DataLab, o kernel padrão é o Python 3 com `ipykernel`.

Pontos importantes:

- Cada notebook tem seu próprio kernel durante a sessão.
- O kernel mantém o estado das variáveis entre células.
- Se você reiniciar o kernel, todas as variáveis em memória são perdidas.
- A ordem de execução importa: executar a célula 3 antes da 2 pode gerar resultados diferentes.

O número entre colchetes à esquerda da célula (`In [1]`, `In [2]`...) indica a ordem em que ela foi executada, não a posição no caderno.

## 5. Modos: comando e edição

Notebooks têm dois modos:

| Modo | Como entrar | Borda da célula | O que os atalhos fazem |
|---|---|---|---|
| **Edição** | `Enter` na célula selecionada | azul | editam o texto/código da célula |
| **Comando** | `Esc` | cinza | agem sobre a célula inteira |

Se você tentar digitar `dd` dentro do modo edição, vai digitar letras no código. Para apagar uma célula, pressione `Esc` e depois `D` duas vezes.

## 6. Executando células

Os comandos mais usados:

- `Shift+Enter`: executa a célula e seleciona a próxima.
- `Ctrl+Enter`: executa a célula e permanece nela.
- `Alt+Enter`: executa e insere uma nova célula abaixo.

Quando uma célula de código demora muito ou entra em loop infinito, interrompa o kernel pela barra de ferramentas ou pelo menu **Kernel → Interrupt Kernel**. Para começar do zero, use **Kernel → Restart Kernel**.

## 7. Primeiro notebook no DataLab

No JupyterLab:

1. Clique em **File → New → Notebook** ou no botão `+` e escolha o kernel Python 3.
2. Renomeie o notebook para algo descritivo, como `01_primeiro_contato.ipynb`.
3. Na primeira célula de código, execute:

```python
import sys
print(sys.version)
```

4. Crie uma célula Markdown com um título e uma breve descrição.
5. Salve com `Ctrl+S`.

Você verá uma saída parecida com `3.12.x`, confirmando a versão do Python no ambiente.

## 8. Boas práticas desde o início

- execute o notebook de cima para baixo antes de compartilhar;
- use nomes de arquivo sem espaços e sem acentos;
- escreva texto em Markdown para explicar decisões;
- evite instalar bibliotecas dentro do notebook sem registrar;
- não guarde tokens, senhas ou dados pessoais em células;
- feche notebooks que não está usando para liberar memória.

## Para praticar

1. Crie um notebook chamado `exercicio_301.ipynb` com uma célula Markdown de título, uma célula de código que exiba seu nome e outra que calcule `2 + 3`.
2. Execute as células fora de ordem (a de cálculo primeiro), depois reinicie o kernel e execute tudo de cima para baixo. O que muda?
3. Explique a diferença entre `Shift+Enter`, `Ctrl+Enter` e `Alt+Enter`.

## Resumo

- JupyterLab combina arquivos, notebooks e kernels em uma interface web.
- Células de código executam; células Markdown documentam.
- O kernel guarda o estado; reiniciar apaga as variáveis.
- Modo edição edita a célula; modo comando executa ações sobre ela.

## Fontes e leituras

- [JupyterLab — interface](https://jupyterlab.readthedocs.io/en/latest/user/interface.html)
- [JupyterLab — notebooks](https://jupyterlab.readthedocs.io/en/latest/user/notebook.html)
- [Project Jupyter — documentação](https://docs.jupyter.org/en/latest/)
- [DataLab — Laboratório de Ciência de Dados](https://github.com/myerco/projeto-ciencia-de-dados)
