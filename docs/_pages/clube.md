---
title: "Clube do Livro"
excerpt: "Leituras por tema, artigos, resenhas e encontros de discussão do Clube do Livro do CafeGeek."
layout: archive
permalink: /clube/
author_profile: false
sidebar:
  nav: clube-do-livro
---

{% assign temas = site.clube | where_exp: "d", "d.categories contains 'temas'" | sort: "order" %}
{% assign artigos = site.clube | where_exp: "d", "d.categories contains 'artigos'" | sort: "date" | reverse %}
{% assign resenhas = site.posts | where_exp: "p", "p.categories contains 'resenhas'" %}
{% assign encontros = site.posts | where_exp: "p", "p.categories contains 'encontros'" %}

<p>O Clube do Livro do CafeGeek organiza a leitura por <strong>temas</strong>: cada tema reúne livros, artigos, capítulos e links que servem de base para os encontros de discussão. As fontes ficam na biblioteca e os encontros são registrados como resenhas e atas.</p>

<p>
  <a class="btn btn--primary" href="{{ '/clube/temas/' | relative_url }}">Explorar temas</a>
  <a class="btn btn--inverse" href="{{ '/clube/trilhas/teoria-critica-da-sociedade/' | relative_url }}">Ver trilha completa</a>
  <a class="btn btn--inverse" href="{{ '/clube/fontes/' | relative_url }}">Ver biblioteca</a>
</p>

{% assign tema_atual_id = site.data.clube.atual.tema %}
{% if tema_atual_id and tema_atual_id != "" %}
  {% assign tema_atual = temas | where: "tema_id", tema_atual_id | first %}
  {% if tema_atual %}
  <div class="notice notice--info">
    <h2>Lendo agora: <a href="{{ tema_atual.url | relative_url }}">{{ tema_atual.title }}</a></h2>
    {% if site.data.clube.atual.encontro and site.data.clube.atual.encontro != "" %}<p><strong>Próximo encontro:</strong> {{ site.data.clube.atual.encontro | date: "%d/%m/%Y" }}</p>{% endif %}
    {% if tema_atual.excerpt %}<p>{{ tema_atual.excerpt }}</p>{% endif %}
  </div>
  {% endif %}
{% endif %}

{% if site.data.clube.calendario.size > 0 %}
<h2>Calendário</h2>
<ul>
  {% for item in site.data.clube.calendario %}
    <li><strong>{{ item.data | date: "%d/%m/%Y" }}</strong> — {{ item.titulo }}</li>
  {% endfor %}
</ul>
{% endif %}

{% if temas.size > 0 %}
<h2>Temas</h2>
<div class="grid__wrapper">
  {% for post in temas %}
    {% include archive-single.html type="grid" %}
  {% endfor %}
</div>
{% else %}
<p class="notice notice--info">Nenhum tema publicado ainda. Em breve!</p>
{% endif %}

{% if artigos.size > 0 %}
<h2>Artigos recentes</h2>
<div class="grid__wrapper">
  {% for post in artigos limit:3 %}
    {% include archive-single.html type="grid" %}
  {% endfor %}
</div>
{% endif %}

{% if resenhas.size > 0 %}
<h2>Últimas resenhas</h2>
<div class="grid__wrapper">
  {% for post in resenhas limit:3 %}
    {% include archive-single.html type="grid" %}
  {% endfor %}
</div>
{% endif %}

{% if encontros.size > 0 %}
<h2>Encontros recentes</h2>
<ul>
  {% for post in encontros limit:5 %}
    <li><a href="{{ post.url | relative_url }}">{{ post.title }}</a>{% if post.date %} - {{ post.date | date: "%d/%m/%Y" }}{% endif %}</li>
  {% endfor %}
</ul>
{% endif %}

{% if site.data.clube.links.drive and site.data.clube.links.drive != "" %}
<h2>Pasta de fontes</h2>
<p>Os arquivos ficam no Google Drive, acessíveis aos membros do clube.</p>
<p><a class="btn btn--inverse" href="{{ site.data.clube.links.drive }}" target="_blank" rel="noopener">Abrir pasta no Drive</a></p>
{% endif %}
