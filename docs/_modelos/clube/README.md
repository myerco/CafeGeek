# Modelos do Clube do Livro

Estes arquivos não são publicados pelo Jekyll (a pasta `_modelos` é ignorada).
Use-os como base para criar conteúdo em `docs/content/_clube/`.

## 1. Fontes (PDFs no Google Drive)

A pasta `fontes/` na raiz do repositório é sincronizada com o Google Drive e
ignorada pelo git. Organize por tema:

```
fontes/
├── _drive_ids.yml
└── teoria-critica/
    ├── adorno-dialetica.pdf
    └── benjamin-teses.pdf
```

Opcionalmente, mapeie IDs do Drive em `fontes/_drive_ids.yml`:

```yaml
adorno-dialetica: "1AbCdEfGhIjKlMnOpQrStUvWxYz"
```

## 2. Gerar as fichas

```powershell
py tools/gerar_fontes.py
py tools/validar_fontes.py
```

O gerador cria/atualiza `docs/content/_clube/fontes/<id>.md` com `bytes`,
`sha256`, `mtime` e `arquivo`, preservando os campos manuais.

## 3. Escrever um artigo

Copie `artigo.md` para `docs/content/_clube/artigos/<id>.md`, mantendo
`categories: [artigos]` e preenchendo `tema` e `fontes`.

## 4. Criar um tema

Copie `tema.md` para `docs/content/_clube/temas/<id>.md`, ajuste `tema_id`,
`title`, `objetivos` e `fontes` (lista de `fonte_id`).

## 5. Criar uma trilha

Copie `trilha.md` para `docs/content/_clube/trilhas/<id>.md` e liste os
`tema_id` em `temas`.

## 6. Publicar uma resenha

Copie `resenha.md` para `docs/content/_posts/AAAA-MM-DD-<slug>.md`, mantendo
`categories: [clube-do-livro, resenhas]` e preenchendo `tema` e `fonte`.

## 7. Encontros

Copie `encontro.md` para `docs/content/_posts/AAAA-MM-DD-<slug>.md`, mantendo
`categories: [clube-do-livro, encontros]` e preenchendo `tema` e `date`.

## 8. Comentários (giscus)

1. No GitHub, habilite **Discussions** em *Settings > General > Features*.
2. Instale o app <https://github.com/apps/giscus> no repositório.
3. Crie a categoria **Comments** (ou ajuste `category_name` em `_config.yml`).
4. Em <https://giscus.app>, informe `myerco/CafeGeek`, selecione a categoria e
   copie o valor de `data-category-id`.
5. Cole em `comments.giscus.category_id` no `_config.yml`.

Enquanto o `category_id` estiver vazio, o bloco de comentários não é exibido.
