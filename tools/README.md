# Ferramentas do Clube do Livro

Requisitos:

```powershell
py -m pip install -r tools/requirements.txt
```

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
