# Ambiente local de preview do CafeGeek (Jekyll + tema Minimal Mistakes).
# Fica na raiz do repositorio, FORA de docs/, para nao interferir no
# GitHub Pages, que publica somente o conteudo de docs/.
FROM ruby:3.3

WORKDIR /workspace/docs

# Copia apenas o necessario para resolver as dependencias (camada em cache).
# O curinga Gemfile* inclui o Gemfile.lock quando ele existir localmente.
COPY docs/Gemfile* docs/minimal-mistakes-jekyll.gemspec ./

# Mesma versao de Bundler registrada em docs/Gemfile.lock (BUNDLED WITH 4.1.1)
RUN gem install bundler -v 4.1.1 --no-document \
    && bundle install

EXPOSE 4000 35729

CMD ["bundle", "exec", "jekyll", "serve", "--host", "0.0.0.0", "--port", "4000", "--livereload", "--livereload-port", "35729", "--force_polling"]
