# Ferramentas do Clube do Livro

Requisitos:

```powershell
py -m pip install -r tools/requirements.txt
```

Importar temas, artigos e fichas a partir da pasta sincronizada do Google Drive:

```powershell
py tools/importar_clube.py
py tools/importar_clube.py --force
```

O importador usa a pasta pública do Drive (ou os IDs já existentes), gera
`fontes/_drive_ids.yml` e `fontes/_manifest.csv` e cria/atualiza as fichas em
`docs/content/_clube/fontes/`.

Gerar/atualizar as fichas a partir da pasta sincronizada do Google Drive:

```powershell
py tools/gerar_fontes.py
```

Validar IDs, licenças, referências entre temas e hashes:

```powershell
py tools/validar_fontes.py
```

A pasta de fontes fica em `fontes/` na raiz do repositório (ignorada pelo git).
Veja `docs/_modelos/clube/README.md` para o fluxo completo.
