# Sol & Lua Imbé

Site dos apartamentos Lua, Sol e Kitnet em Imbé (RS). As reservas vão direto para os anúncios do Airbnb.

**Endereço depois de publicado:** https://vinisvinig.github.io/sol-e-lua-imbe/

## O que tem
- Abertura: o mar de Imbé do meio-dia até a noite lilás conforme a pessoa rola, com botos saltando, brilho no canto superior direito (sem disco de sol), lua e estrelas piscando.
- Visual: Bricolage Grotesque + Plus Jakarta Sans, logo própria (sol nascendo do mar com lua), paleta branco, azul-noite, mar e coral.
- A casa (mosaico + galeria com 15 fotos dos anúncios), as 3 acomodações com nota e botão do Airbnb de cada anúncio.
- "O que fazer em Imbé": 6 historinhas em rolagem horizontal (botos da Barra, praia, rio dos pescadores, Braço Morto, foz, vizinho de Tramandaí).
- Localização: mapa ilustrado e animado + lista com distâncias reais (Google Maps) que, ao tocar, mostra o lugar num mapa do Google embutido e muda o botão para "Como chegar".
- Avaliações (dados reais do Airbnb), dúvidas e combinados da casa, reserva final.
- SEO local: title/description com Imbé, Barra, praia, piscina; schema.org LodgingBusiness + FAQPage; sitemap.xml, robots.txt, imagem de compartilhamento (og.jpg).
- Botão de música opcional (só toca se a pessoa apertar). Aparece sozinho quando existir `assets/musica.mp3`.

## Pastas
- `src/index.src.html` – fonte (edite aqui). `src/build.py` gera `site/`.
- `assets/` – fotos em webp. `previews/` – capturas.
- `site/` – o que vai pro GitHub Pages.

## Publicar no GitHub Pages
1. Criar o repositório público: https://github.com/new?name=sol-e-lua-imbe (sem README).
2. Subir o conteúdo de `site/` na branch `main`.
3. Settings > Pages > Branch `main`, pasta `/ (root)`.

## Domínio
- **Recomendado:** `soleluaimbe.com.br` no registro.br, cerca de R$ 40 por ano. É o que mais ajuda no Google e passa confiança. Exige CPF ou CNPJ.
- **Grátis:** DigitalPlat FreeDomain (github.com/DigitalPlatDev/FreeDomain), ex.: `soleluaimbe.dpdns.org`. Funciona com GitHub Pages, mas é domínio "de projeto", menos confiável para Google e hóspedes.
- Em qualquer caso: no GitHub, Settings > Pages > Custom domain, e no painel do domínio um registro CNAME apontando para `vinisvinig.github.io`. Depois trocar a URL em `src/index.src.html` (canonical, og) e `src/build.py`.

## Maior ganho de SEO local
Criar o **Perfil da Empresa no Google** (google.com/business) com o nome "Sol & Lua Imbé", categoria "Apartamento de temporada" e o link do site. É isso que faz aparecer no Google Maps quando alguém busca "pousada Imbé".

## Créditos das fotos
Fotos da casa: anúncios no Airbnb. Fotos de Imbé e da Barra via Wikimedia Commons (licenças CC BY-SA, créditos no rodapé do site).
