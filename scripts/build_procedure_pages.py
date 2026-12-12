#!/usr/bin/env python3
"""Build the 6 procedure pages for dracamilapinelli.com.br.

Reads the home HTML, reuses its <style> block, GA tag and WhatsApp icon,
and generates lean standalone pages (no base64 images) plus an updated
home (index.html), sitemap and _redirects into the deploy/ folder.
Rules: no long dashes, no 'online', no prices, no promises, evaluation first.
"""
import json, re, os, html

SRC = os.path.expanduser('~/workspace/goals/dra-camila-pinelli-website/files/dra-camila-pinelli/dra-camila-pinelli.html')
OUT = os.path.expanduser('~/workspace/goals/dra-camila-pinelli-website/files/deploy')
os.makedirs(OUT, exist_ok=True)

home = open(SRC).read()

style = re.search(r'<style>(.*?)</style>', home, re.S).group(1)
style += """
      .check-list{list-style:none;margin:0;padding:0;display:grid;gap:10px}
      .check-list li{padding-left:26px;position:relative}
      .check-list li::before{content:"✓";position:absolute;left:0;color:var(--brand);font-weight:700}
      .check-list a{color:inherit}
"""
gtag = re.search(r'(<script async src="https://www\.googletagmanager\.com/gtag/js\?id=G-KLCFGYX030"></script>\s*<script>.*?</script>)', home, re.S).group(1)
wa_svg = re.search(r'(<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17\.472 14\.382.*?</svg>)', home, re.S).group(1)

data = json.load(open('/tmp/faq-services.json'))
FAQ = {f['q']: f['a'] for f in data['faqs']}
WA = 'https://wa.me/5571981160014'
WA_HOME = WA + '?text=' + 'Ol%C3%A1!%20Vim%20pelo%20site%20da%20Dra.%20Camila%20e%20quero%20agendar%20uma%20avalia%C3%A7%C3%A3o.'

def wa_link(text):
    from urllib.parse import quote
    return WA + '?text=' + quote(text)

def faq_block(items):
    out = ['<div class="faq">']
    for q, paras in items:
        body = ''.join(f'<p>{p}</p>' for p in paras)
        out.append(
            '<details>\n'
            f'<summary>{q}\n'
            '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>\n'
            '</summary>\n'
            f'<div class="answer">{body}</div>\n'
            '</details>')
    out.append('</div>')
    return '\n'.join(out)

def faq_jsonld(items, url):
    entries = []
    for q, paras in items:
        ans = ' '.join(paras)
        entries.append({"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": ans}})
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                       "mainEntity": entries}, ensure_ascii=False)

PAGES = [
 {
  "slug": "toxina-botulinica", "name": "Toxina botulínica",
  "title": "Toxina botulínica em Salvador | Dra. Camila Pinelli",
  "desc": "Toxina botulínica em Salvador com a Dra. Camila Pinelli: suaviza linhas de expressão e ajuda na prevenção de rugas, com avaliação individual e resultado natural.",
  "h1": "Toxina botulínica em Salvador",
  "intro": "A toxina botulínica, conhecida popularmente como botox, suaviza as linhas de expressão, como testa, glabela e pés de galinha, e ajuda na prevenção de rugas, mantendo a expressão natural do rosto. Nada aqui é feito sem avaliação, é nela que entendo sua queixa e definimos juntas o plano para o seu caso.",
  "who": ["Linhas de expressão na testa", "Linhas entre as sobrancelhas, a glabela", "Pés de galinha, ao redor dos olhos", "Prevenção de rugas permanentes"],
  "faqs": [
    ("Quanto tempo dura o efeito da toxina botulínica?", FAQ["Quanto tempo dura o efeito da toxina botulínica?"]),
    ("A toxina botulínica deixa o rosto parado ou sem expressão?", ["Não. O objetivo é suavizar as linhas mantendo a sua expressão natural. A dose e os pontos de aplicação são definidos na avaliação, para o seu rosto, sem exagero."]),
    ("O resultado fica natural?", FAQ["O resultado fica natural?"]),
    ("A avaliação é obrigatória?", FAQ["A avaliação é obrigatória?"]),
  ],
  "wa_text": "Olá! Quero saber mais sobre toxina botulínica com a Dra. Camila.",
 },
 {
  "slug": "preenchimento-labial", "name": "Preenchimento labial",
  "title": "Preenchimento labial em Salvador | Dra. Camila Pinelli",
  "desc": "Preenchimento labial em Salvador com a Dra. Camila Pinelli: volume e contorno natural dos lábios com ácido hialurônico, definido na avaliação.",
  "h1": "Preenchimento labial em Salvador",
  "intro": "O preenchimento labial usa ácido hialurônico para devolver volume e definir o contorno dos lábios, sempre respeitando as proporções do seu rosto. O preenchimento também pode tratar outras áreas do rosto, como mento, malar e olheiras, e a indicação é definida na avaliação, para cada caso.",
  "who": ["Lábios com perda de volume ao longo do tempo", "Contorno dos lábios pouco definido", "Boca que parece menor no sorriso e nas fotos", "Quem busca volume natural, sem exagero"],
  "faqs": [
    ("Como funciona o preenchimento labial?", FAQ["Como funciona o preenchimento labial?"]),
    ("O resultado fica natural?", FAQ["O resultado fica natural?"]),
    ("Quanto tempo dura o resultado?", FAQ["Quanto tempo dura o resultado?"]),
    ("A avaliação é obrigatória?", FAQ["A avaliação é obrigatória?"]),
  ],
  "wa_text": "Olá! Quero saber mais sobre preenchimento labial com a Dra. Camila.",
 },
 {
  "slug": "bioestimulador-de-colageno", "name": "Bioestimulador de colágeno",
  "title": "Bioestimulador de colágeno em Salvador | Dra. Camila Pinelli",
  "desc": "Bioestimulador de colágeno em Salvador com a Dra. Camila Pinelli: estímulo natural do colágeno para firmeza e sustentação da pele, com avaliação individual.",
  "h1": "Bioestimulador de colágeno em Salvador",
  "intro": "O bioestimulador de colágeno estimula a produção natural de colágeno ao longo do tempo, contribuindo para firmeza, sustentação e qualidade da pele de forma gradual. A indicação depende da avaliação, é nela que vemos se ele faz sentido para o seu caso e como entra no seu plano.",
  "who": ["Pele mais flácida", "Rosto com aspecto de cansaço", "Quem quer estimular a produção de colágeno"],
  "faqs": [
    ("Bioestimulador de colágeno: para quem é indicado?", FAQ["Bioestimulador de colágeno: para quem é indicado?"]),
    ("Quanto tempo dura o resultado?", FAQ["Quanto tempo dura o resultado?"]),
    ("O resultado fica natural?", FAQ["O resultado fica natural?"]),
    ("A avaliação é obrigatória?", FAQ["A avaliação é obrigatória?"]),
  ],
  "wa_text": "Olá! Quero saber mais sobre bioestimulador de colágeno com a Dra. Camila.",
 },
 {
  "slug": "fios-de-pdo", "name": "Fios de PDO",
  "title": "Fios de PDO em Salvador | Dra. Camila Pinelli",
  "desc": "Fios de PDO em Salvador com a Dra. Camila Pinelli: sustentação e estímulo de colágeno para firmeza da pele, com indicação avaliada caso a caso.",
  "h1": "Fios de PDO em Salvador",
  "intro": "Os fios de PDO são fios absorvíveis que ajudam na sustentação dos tecidos e também estimulam o colágeno na região tratada. A indicação, e se eles fazem sentido para a sua queixa, é definida na avaliação, caso a caso.",
  "who": ["Flacidez e aspecto de rosto caído", "Quem busca sustentação dos tecidos do rosto", "Quem quer estimular o colágeno na região tratada"],
  "faqs": [
    ("Fios de PDO: o que são?", FAQ["Fios de PDO: o que são?"]),
    ("Quanto tempo dura o resultado?", FAQ["Quanto tempo dura o resultado?"]),
    ("O resultado fica natural?", FAQ["O resultado fica natural?"]),
    ("A avaliação é obrigatória?", FAQ["A avaliação é obrigatória?"]),
  ],
  "wa_text": "Olá! Quero saber mais sobre fios de PDO com a Dra. Camila.",
 },
 {
  "slug": "saude-capilar", "name": "Saúde Capilar",
  "title": "Saúde capilar em Salvador | Dra. Camila Pinelli",
  "desc": "Saúde capilar em Salvador com a Dra. Camila Pinelli: avaliação do couro cabeludo e dos fios pela tricologia, com plano personalizado.",
  "h1": "Saúde capilar em Salvador",
  "intro": "A saúde capilar é o cuidado com o couro cabeludo e os fios a partir da tricologia: uma avaliação individual para entender sua queixa capilar, montar um plano personalizado e acompanhar sua evolução com calma e atenção.",
  "who": ["Queda de cabelo", "Couro cabeludo sensível, com coceira ou descamação", "Fios frágeis e quebradiços"],
  "faqs": [
    ("O que é saúde capilar?", FAQ["O que é saúde capilar?"]),
    ("Quando procurar a tricologia?", ["Quando há queda de cabelo, mudança na textura dos fios, coceira ou desconforto no couro cabeludo. Na avaliação, identificamos a causa da sua queixa e montamos um plano personalizado de cuidado e acompanhamento."]),
    ("A avaliação é obrigatória?", FAQ["A avaliação é obrigatória?"]),
  ],
  "wa_text": "Olá! Quero saber mais sobre saúde capilar com a Dra. Camila.",
 },
 {
  "slug": "limpeza-de-pele", "name": "Limpeza de pele",
  "title": "Limpeza de pele em Salvador | Dra. Camila Pinelli",
  "desc": "Limpeza de pele em Salvador com a Dra. Camila Pinelli: cuidado de base para a pele saudável, com hidratação e orientação para a rotina em casa.",
  "h1": "Limpeza de pele em Salvador",
  "intro": "A limpeza de pele é o cuidado de base para manter a pele saudável: remoção de impurezas e cravos, com hidratação e orientação para a sua rotina em casa. É um cuidado de manutenção, que pode fazer parte do seu plano.",
  "who": ["Cravos e impurezas", "Pele oleosa", "Quem quer manter a pele saudável no dia a dia"],
  "faqs": [
    ("Quem precisa de limpeza de pele?", ["Quem tem cravos, impurezas ou pele oleosa, e quem quer manter a pele saudável. Na avaliação, vemos o que a sua pele precisa e como a limpeza de pele entra no seu plano."]),
    ("Com que frequência fazer limpeza de pele?", ["Depende do seu tipo de pele e da sua rotina. A frequência ideal é combinada na avaliação, de acordo com o seu caso."]),
    ("A avaliação é obrigatória?", FAQ["A avaliação é obrigatória?"]),
  ],
  "wa_text": "Olá! Quero saber mais sobre limpeza de pele com a Dra. Camila.",
 },
]

STEPS = [
 ("1. Avaliação", "É nela que te escuto, entendo sua queixa principal e analiso sua pele. Sem essa etapa, não há como montar um plano seguro e personalizado."),
 ("2. Plano", "Te explico qual caminho faz mais sentido para o seu caso e, se outro procedimento, ou uma combinação, atender melhor à sua queixa, te apresento essa possibilidade com transparência. A decisão é construída junto com você."),
 ("3. Acompanhamento", "Após o procedimento, acompanhamos sua evolução com calma e atenção, e combinamos quando uma manutenção costuma ser indicada."),
]

def page_html(p, others):
    url = f"https://dracamilapinelli.com.br/{p['slug']}"
    who_items = ''.join(f'<li>{w}</li>' for w in p['who'])
    step_items = ''.join(
        f'<article class="service"><h3>{t}</h3><p>{d}</p></article>' for t, d in STEPS)
    other_links = ''.join(
        f'<li><a href="/{o["slug"]}">{o["name"]}</a></li>' for o in others)
    faq_ld = faq_jsonld(p['faqs'], url)
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Início",
               "item": "https://dracamilapinelli.com.br/"},
              {"@type": "ListItem", "position": 2, "name": p['name'], "item": url}]
    crumb_ld = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList",
                           "itemListElement": crumbs}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{html.escape(p['title'])}</title>
    <meta name="description" content="{html.escape(p['desc'])}" />
    <link rel="canonical" href="{url}" />
    <meta property="og:type" content="website" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Dra. Camila Pinelli" />
    <meta property="og:title" content="{html.escape(p['title'])}" />
    <meta property="og:description" content="{html.escape(p['desc'])}" />
    <meta property="og:url" content="{url}" />
    <meta name="twitter:card" content="summary" />
    <meta name="twitter:title" content="{html.escape(p['title'])}" />
    <meta name="twitter:description" content="{html.escape(p['desc'])}" />
    <link rel="icon" href="data:," />
    {gtag}
    <script type="application/ld+json">
    {faq_ld}
    </script>
    <script type="application/ld+json">
    {crumb_ld}
    </script>
    <style>{style}</style>
  </head>
  <body>
    <header class="nav">
      <div class="wrap nav-inner">
        <a class="brand" href="/">Dra. Camila Pinelli<span>Estética Avançada • Salvador</span></a>
        <nav class="nav-links" aria-label="Navegação principal">
          <a href="/#sobre">Sobre</a>
          <a href="/#como-funciona">Como funciona</a>
          <a href="/#servicos">Serviços</a>
          <a href="/#resultados">Resultados</a>
          <a href="/#faq">Perguntas frequentes</a>
        </nav>
        <a class="btn btn-wa btn-sm" href="{WA_HOME}" target="_blank" rel="noopener">
          {wa_svg}
          Agendar avaliação
        </a>
      </div>
    </header>

    <main id="topo">
      <section>
        <div class="wrap">
          <p class="kicker">Salvador • Estética Avançada</p>
          <h1>{html.escape(p['h1'])}</h1>
          <p class="section-intro">{html.escape(p['intro'])}</p>
          <a class="btn btn-wa" href="{wa_link(p['wa_text'])}" target="_blank" rel="noopener">
            {wa_svg}
            Agendar avaliação no WhatsApp
          </a>
        </div>
      </section>

      <section id="para-quem" class="section-soft">
        <div class="wrap">
          <p class="kicker">Para quem é</p>
          <h2>Quando esse procedimento <em>faz sentido</em></h2>
          <ul class="check-list">
            {who_items}
          </ul>
          <p class="note">A indicação é sempre definida na avaliação, a partir da sua queixa principal. Nada é imposto, a decisão é feita juntas.</p>
        </div>
      </section>

      <section id="como-funciona">
        <div class="wrap">
          <p class="kicker">Como funciona</p>
          <h2>Tudo começa <em>na avaliação</em></h2>
          <div class="services">
            {step_items}
          </div>
        </div>
      </section>

      <section id="faq" class="section-soft">
        <div class="wrap">
          <p class="kicker">Perguntas frequentes</p>
          <h2>Dúvidas sobre <em>{html.escape(p['name'].lower())}</em></h2>
          {faq_block(p['faqs'])}
        </div>
      </section>

      <section>
        <div class="wrap">
          <p class="kicker">Veja também</p>
          <ul class="check-list">
            {other_links}
          </ul>
        </div>
      </section>

      <section style="padding-top:0">
        <div class="wrap">
          <div class="cta-box">
            <div class="cta-text">
              <p class="kicker" style="color:#e2b98d">Agendamento</p>
              <h2>Quer descobrir o plano <em>ideal para você?</em></h2>
              <p>Me chama no WhatsApp e agende sua avaliação. Você me conta o que te incomoda e, juntas, montamos o plano certo para realçar sua beleza natural.</p>
              <a class="btn btn-wa" href="{wa_link(p['wa_text'])}" target="_blank" rel="noopener">
                {wa_svg}
                Chamar no WhatsApp
              </a>
              <p class="cta-phone">WhatsApp <strong>(71) 98116-0014</strong> • Salvador, BA</p>
              <p class="cta-phone" style="margin-top:6px">Endereço: Rua Arthur de Azevêdo Machado, 1459 - STIEP, Salvador - BA</p>
            </div>
          </div>
        </div>
      </section>
    </main>

    <footer>
      <div class="wrap">
        <div class="footer-grid">
          <div>
            <a class="brand" href="/" style="font-size:1.3rem">Dra. Camila Pinelli<span>Estética Avançada • Salvador</span></a>
            <p style="margin-top:12px">Especialista em Saúde em Estética Avançada<br />COREN-BA 603784-ENF • Enfermeira Esteta 180568</p>
            <p>Rua Arthur de Azevêdo Machado, 1459 - STIEP<br />Salvador - BA</p>
          </div>
          <nav class="footer-links" aria-label="Links do rodapé">
            <a href="https://www.instagram.com/dracamilapinelli" target="_blank" rel="noopener">Instagram: @dracamilapinelli</a>
            <a href="{WA_HOME}" target="_blank" rel="noopener">WhatsApp: (71) 98116-0014</a>
            <a href="/#servicos">Serviços</a>
            <a href="/#faq">Perguntas frequentes</a>
          </nav>
        </div>
        <p class="footer-small">Conteúdo informativo. Nenhum procedimento é indicado sem avaliação prévia e os resultados variam de pessoa para pessoa.</p>
      </div>
    </footer>

    <a class="wa-float" href="{WA_HOME}" target="_blank" rel="noopener" aria-label="Agendar avaliação pelo WhatsApp">
      {wa_svg}
      Agendar avaliação
    </a>

  </body>
</html>
"""

# 1. Generate the 6 pages
for p in PAGES:
    others = [o for o in PAGES if o['slug'] != p['slug']]
    out = page_html(p, others)
    path = os.path.join(OUT, p['slug'] + '.html')
    open(path, 'w').write(out)
    print('wrote', path, len(out), 'bytes')

# 2. Home as index.html, with service card links pointing to the new pages
home_new = home
link_map = {
    'toxina%20botul%C3%ADnica': '/toxina-botulinica',
    'preenchimento': '/preenchimento-labial',
    'bioestimulador%20de%20col%C3%A1geno': '/bioestimulador-de-colageno',
    'fios%20de%20PDO': '/fios-de-pdo',
    'sa%C3%BAde%20capilar': '/saude-capilar',
    'limpeza%20de%20pele': '/limpeza-de-pele',
}
for key, dest in link_map.items():
    pat = re.compile(r'https://wa\.me/5571981160014\?text=Ol%C3%A1!%20Quero%20saber%20mais%20sobre%20' + re.escape(key) + r'%20com%20a%20Dra\.%20Camila\.')
    home_new, n = pat.subn(dest, home_new)
    print('home link', key, '->', dest, 'replaced', n)
open(os.path.join(OUT, 'index.html'), 'w').write(home_new)
print('wrote index.html', len(home_new), 'bytes')

# 3. Sitemap with the 6 new URLs
urls = [('https://dracamilapinelli.com.br/', '2026-12-11', '1.0')]
for p in PAGES:
    urls.append((f"https://dracamilapinelli.com.br/{p['slug']}", '2026-12-11', '0.8'))
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for loc, mod, pri in urls:
    sm.append(f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{mod}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{pri}</priority>\n  </url>')
sm.append('</urlset>')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')

# 4. robots.txt unchanged + _redirects preserving /whatsapp
open(os.path.join(OUT, 'robots.txt'), 'w').write(
    'User-agent: *\nAllow: /\n\nSitemap: https://dracamilapinelli.com.br/sitemap.xml\n')
open(os.path.join(OUT, '_redirects'), 'w').write(
    '/whatsapp https://wa.me/5571981160014?text=Ol%C3%A1!%20Vim%20pelo%20Instagram%20da%20Dra.%20Camila%20e%20quero%20continuar%20por%20aqui. 301\n')

# 5. Verification
bad = []
for f in sorted(os.listdir(OUT)):
    txt = open(os.path.join(OUT, f), errors='ignore').read()
    for forbidden in ['—', '–', 'online', 'Ultraformer', 'R$']:
        if forbidden in txt:
            bad.append((f, forbidden))
    if f.endswith('.html') and ('</html>' not in txt or '<style>' not in txt):
        bad.append((f, 'estrutura incompleta'))
print('VERIFICATION problems:', bad if bad else 'none')
print('deploy files:', sorted(os.listdir(OUT)))
