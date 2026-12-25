---
title: "Comandos de teclado e boas práticas"
excerpt: "Ganhe produtividade no JupyterLab com atalhos essenciais de comando e edição e adote rotinas para manter seus notebooks reproduzíveis."
categories:
  - "ciencia-de-dados"
  - "capitulo-3"
date: 2026-12-24T08:48:05-04:00
order: 303
tags:
  - "Ciência de Dados"
  - "JupyterLab"
  - "Atalhos"
sidebar:
  nav: ciencia-de-dados
---

## 1. Por que aprender atalhos?

No JupyterLab, alternar entre modo de comando e modo de edição é constante. Conhecer os atalhos principais reduz o uso do mouse e evita cliques desnecessários. Mais importante do que decorar todos: saber consultar a lista quando precisar.

Para ver ou personalizar atalhos, abra **Settings → Settings Editor → Keyboard Shortcuts**. O JupyterLab também oferece uma **Command Palette** com busca de comandos.

## 2. Atalhos essenciais — modo comando

Pressione `Esc` para entrar no modo comando. A célula selecionada fica com borda cinza.

| Atalho | Ação |
|---|---|
| `Enter` | entra no modo edição da célula |
| `A` | insere célula acima |
| `B` | insere célula abaixo |
| `D` `D` | apaga a célula selecionada |
| `Z` | desfaz a última operação de célula |
| `Y` | transforma a célula em código |
| `M` | transforma a célula em Markdown |
| `R` | transforma a célula em texto bruto |
| `L` | liga/desliga números de linha |
| `O` | liga/desliga a saída da célula |
| `Shift+Enter` | executa e seleciona a próxima célula |
| `Ctrl+Enter` | executa e permanece na célula |
| `Alt+Enter` | executa e insere uma célula abaixo |
| `Ctrl+S` | salva o notebook |

No macOS, `Ctrl` costuma corresponder a `Cmd` em alguns atalhos; confira a lista em Keyboard Shortcuts.

## 3. Atalhos essenciais — modo edição

Pressione `Enter` na célula para editar. A borda fica azul.

| Atalho | Ação |
|---|---|
| `Tab` | autocompleta nomes |
| `Shift+Tab` | mostra ajuda da função ou objeto |
| `Ctrl+/` | comenta/descomenta linhas selecionadas |
| `Ctrl+Z` | desfaz alterações no texto |
| `Ctrl+S` | salva o notebook |
| `Esc` | volta ao modo comando |

Dica: digite o nome de uma função e pressione `Shift+Tab` para ver sua assinatura. É mais rápido do que consultar a documentação a cada dúvida.

## 4. Macetes úteis no dia a dia

- **Renomear uma célula:** no modo comando, pressione `F2` (ou use o menu de contexto com botão direito).
- **Selecionar várias células:** no modo comando, use `Shift+Setas` ou `Shift+clique`.
- **Mover células:** arraste pelo espaço à esquerda da célula ou use a Command Palette.
- **Buscar no notebook:** `Ctrl+F`.
- **Interromper execução:** menu **Kernel → Interrupt Kernel**.
- **Reiniciar kernel:** menu **Kernel → Restart Kernel**.
- **Executar tudo:** menu **Run → Run All Cells**.

## 5. Ordem de execução e reprodutibilidade

Um dos erros mais comuns é executar células fora de ordem e salvar o notebook apenas com o resultado final. Quem abrir depois pode obter outro resultado ou um erro, pois o estado do kernel não é salvo junto com o notebook.

Rotina recomendada antes de compartilhar:

1. Salve o notebook.
2. Reinicie o kernel (**Kernel → Restart Kernel**).
3. Execute tudo de cima para baixo (**Run → Run All Cells**).
4. Confira se não há erros e se os resultados fazem sentido.
5. Salve novamente.

Se o notebook depende de um arquivo externo, verifique se o caminho relativo funciona a partir da pasta correta. Se depende de uma biblioteca, registre-a em `requirements.txt`.

## 6. Boas práticas de escrita

- comece com um título e um objetivo claro;
- separe o notebook em seções com cabeçalhos Markdown;
- mantenha células curtas e com uma responsabilidade;
- evite repetir código: transforme em função em `src/`;
- limpe saídas gigantes ou de depuração antes de entregar;
- cite a fonte dos dados e das figuras;
- não use células para esconder decisões importantes.

## 7. Exemplo de rotina de estudo

```text
1. Abrir o notebook da aula
2. Ler o objetivo em Markdown
3. Executar as células na ordem
4. Alterar um exemplo e observar o resultado
5. Reiniciar o kernel e executar tudo
6. Salvar com um nome descritivo
```

Essa rotina treina o hábito de verificar a reprodutibilidade desde pequeno.

## 8. Atalhos que evitam erros

- `Esc` antes de `D D`: evita apagar caracteres dentro da célula.
- `Shift+Enter` em célula Markdown renderiza o texto.
- `Ctrl+Z` no modo comando recupera uma célula apagada por engano.
- `Ctrl+S` frequentemente: notebooks não salvam automaticamente a cada execução em todas as configurações.

## Para praticar

1. Crie três células (Markdown, código e Markdown) usando apenas atalhos de teclado.
2. Apague a célula do meio com `D D`, desfaça com `Z` e converta a primeira célula para Markdown com `M`.
3. Use `Shift+Tab` sobre uma função da biblioteca padrão, como `len`, e leia a ajuda exibida.
4. Reinicie o kernel e execute o notebook inteiro. Corrija qualquer célula que dependa de ordem indevida.

## Resumo

- `Esc` ativa o modo comando; `Enter`, o modo edição.
- Os atalhos mais usados são `A`, `B`, `D D`, `Y`, `M`, `Shift+Enter` e `Ctrl+S`.
- Antes de entregar, reinicie o kernel e execute tudo.
- Boas práticas tornam o notebook fácil de ler, executar e revisar.

## Fontes e leituras

- [JupyterLab — notebooks e atalhos](https://jupyterlab.readthedocs.io/en/latest/user/notebook.html)
- [JupyterLab — interface](https://jupyterlab.readthedocs.io/en/latest/user/interface.html)
- [JupyterLab — comandos](https://jupyterlab.readthedocs.io/en/latest/user/commands.html)
