#!/usr/bin/env python3
"""Build procedure pages + harmonizacao facial for dracamilapinelli.com.br.

Preview for January 2027 publication (audit 18/12/2026 + devolutiva).
Self-contained: FAQ content lives here, HTML and JSON-LD come from the
same data. FAQPage schema only where questions are unique to the page
(harmonizacao); repeated questions stay as visible HTML only.
Rules: no long dashes, no 'online', no prices, no promises, no 180568,
no geo, neutral WhatsApp message without complaints in the URL,
evaluation first, in-person care only.
"""
import json, re, os, html
from urllib.parse import quote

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

WA = 'https://wa.me/5571981160014?text=' + quote(
    'Olá! Vim pelo site e gostaria de agendar uma avaliação presencial no STIEP.')
WA_NOTE = 'Se quiser, conte na conversa o que motivou sua visita.'

FAQ_AVALIACAO = ("A avaliação é obrigatória?",
  ["Sim. É na avaliação que te escuto, entendo sua queixa principal, analiso sua pele e conversamos sobre o procedimento que você deseja e sobre o que faz mais sentido para o seu caso. Sem essa etapa, não há como montar, junto com você, um plano seguro e personalizado."])
FAQ_NATURAL = ("O resultado fica natural?",
  ["Essa é a proposta do meu trabalho: realçar sua beleza natural, respeitando suas características e proporções. O plano é montado para que você se reconheça no espelho, só que na sua melhor versão. Você pode ver como esse cuidado aparece na prática nos resultados que compartilho no Instagram."])
FAQ_DURACAO = ("Quanto tempo dura o resultado?",
  ["Depende do procedimento, do produto utilizado e de como o seu organismo responde. Na avaliação, explico a duração esperada para o seu plano, quando uma manutenção costuma ser indicada e o que influencia esse tempo."])

COMPARE = """
      <section id="comparar">
        <div class="wrap">
          <p class="kicker">Para conversar na avaliação</p>
          <h2>Fios de PDO e bioestimulador, <em>perguntas para a consulta</em></h2>
          <p class="section-intro">Esses recursos têm características diferentes. A avaliação pode indicar outra conduta ou a decisão de não realizar um procedimento. As perguntas abaixo ajudam a organizar a conversa, sem substituir a avaliação presencial.</p>
          <table class="compare">
            <thead><tr><th scope="col">Tema</th><th scope="col">Fios de PDO</th><th scope="col">Bioestimulador de colágeno</th></tr></thead>
            <tbody>
              <tr><th scope="row">Objetivo</th><td>Que finalidade tem o tipo de fio considerado para o meu caso?</td><td>Que mudança se pretende acompanhar ao longo do tempo?</td></tr>
              <tr><th scope="row">Acompanhamento</th><td>Quais cuidados e revisões se aplicam à modalidade discutida?</td><td>Como será observada a evolução e quando reavaliar o plano?</td></tr>
              <tr><th scope="row">Limites</th><td>O que esse recurso não consegue modificar e quais riscos discutir?</td><td>Quais expectativas são inadequadas e quais riscos discutir?</td></tr>
            </tbody>
          </table>
          <p class="note">Veja também <a href="/fios-de-pdo">fios de PDO</a>, <a href="/bioestimulador-de-colageno">bioestimulador de colágeno</a> e <a href="/harmonizacao-facial">harmonização facial</a>.</p>
        </div>
      </section>
"""

PAGES = [
 {
  "slug": "harmonizacao-facial", "name": "Harmonização facial", "faq_schema": True,
  "title": "Harmonização facial em Salvador | Dra. Camila Pinelli",
  "desc": "Entenda como a Dra. Camila Pinelli planeja a harmonização facial no STIEP, em Salvador, a partir das suas queixas e do que você quer preservar.",
  "h1": "Harmonização facial em Salvador com foco na naturalidade",
  "intro": "Você pode chegar à consulta sabendo só o que te incomoda. Se o seu rosto parece cansado, por exemplo, quero saber quando você percebe isso e quais características gostaria de preservar. Só depois conversamos sobre as opções e sobre o que pode ficar para outro momento.",
  "who": ["Quem percebe o rosto com aspecto de cansaço", "Quem quer melhorar o perfil nas fotos", "Quem não sabe qual procedimento pedir", "Quem quer preservar suas características"],
  "extra": """
      <section id="avaliacao-facial" class="section-soft">
        <div class="wrap">
          <p class="kicker">Primeira pauta</p>
          <h2>Meu rosto parece cansado, mas não sei qual procedimento pedir. <em>Como funciona a avaliação?</em></h2>
          <p class="section-intro">Você não precisa chegar sabendo o nome do procedimento. Na avaliação presencial, conversamos sobre o que você percebe, quando percebe e o que gostaria de manter exatamente como está. A partir daí, explico o que vale avaliar primeiro, o que pode esperar e quando prefiro não indicar um procedimento.</p>
          <p>Queixas sobre o queixo, as maçãs do rosto e as olheiras são avaliadas em conjunto, porque uma região influencia a leitura das outras. Isso não significa que a resposta seja preenchimento, nem que tudo precise ser tratado. A decisão é construída com você, com limites e acompanhamento combinados antes de qualquer etapa.</p>
          <p>Na primeira conversa, faço duas perguntas. O que você gostaria de mudar? E o que gostaria de manter exatamente como está? A partir daí, explico o que vale avaliar primeiro, o que pode esperar e quando prefiro não indicar um procedimento.</p>
          <p class="note">Leia também sobre <a href="/toxina-botulinica">toxina botulínica</a>, <a href="/preenchimento-labial">preenchimento labial</a> e <a href="/bioestimulador-de-colageno">bioestimulador de colágeno</a>.</p>
        </div>
      </section>
""",
  "faqs": [
    ("Preciso fazer tudo no mesmo dia?", ["Não. O plano pode ser organizado por etapas, e parte dele pode ficar para outro momento ou nem ser indicada. Na avaliação, conversamos sobre prioridades, intervalos e acompanhamento antes de decidir qualquer etapa."]),
    ("Posso avaliar apenas o perfil?", ["Pode. Você pode trazer uma queixa específica, como o perfil nas fotos, e a avaliação parte dela. Eu te explico o que influencia essa região e o que faz sentido avaliar, sem obrigar um plano completo."]),
    ("Como evitar mudanças que não desejo?", ["Contando na avaliação o que você quer preservar. Esse limite entra no planejamento desde o início, junto com as opções, os limites de cada recurso e a possibilidade de não realizar um procedimento."]),
    ("A avaliação é presencial?", ["Sim. O atendimento é presencial, no STIEP, em Salvador, na Rua Arthur de Azevêdo Machado, 1459. O agendamento é pelo WhatsApp."]),
  ],
 },
 {
  "slug": "toxina-botulinica", "name": "Toxina botulínica",
  "title": "Toxina botulínica em Salvador | Dra. Camila Pinelli",
  "desc": "Toxina botulínica em Salvador com a Dra. Camila Pinelli: suaviza linhas de expressão e ajuda na prevenção de rugas, com avaliação individual e resultado natural.",
  "h1": "Toxina botulínica em Salvador",
  "intro": "A toxina botulínica suaviza as linhas de expressão, como testa, glabela e pés de galinha, e ajuda na prevenção de rugas, mantendo a expressão natural do rosto. Nada aqui é feito sem avaliação, é nela que entendo sua queixa e definimos juntas o plano para o seu caso.",
  "who": ["Linhas de expressão na testa", "Linhas entre as sobrancelhas, a glabela", "Pés de galinha, ao redor dos olhos", "Prevenção de rugas permanentes"],
  "extra": '<section><div class="wrap"><p class="note">Se a sua dúvida é sobre o rosto como um todo, veja <a href="/harmonizacao-facial">harmonização facial</a> e compare com <a href="/preenchimento-labial">preenchimento labial</a>.</p></div></section>',
  "faqs": [
    ("Quanto tempo dura o efeito da toxina botulínica?",
     ["O efeito é temporário e tende a diminuir aos poucos. A duração pode variar conforme o produto utilizado, a região tratada e a resposta individual. Na avaliação, explico a expectativa para o seu caso. O retorno serve para observar a evolução. Ele não significa que seja hora de uma nova aplicação."]),
    ("Posso perder a expressão do rosto?",
     ["A toxina reduz a atividade dos músculos tratados e pode mudar a forma como algumas expressões aparecem. Antes de decidir, conversamos sobre os movimentos que você gostaria de preservar, o que pode mudar e os possíveis efeitos indesejados. Não é possível garantir que sua expressão permaneça exatamente igual."]),
    FAQ_NATURAL, FAQ_AVALIACAO,
  ],
 },
 {
  "slug": "preenchimento-labial", "name": "Preenchimento labial",
  "title": "Preenchimento labial em Salvador | Dra. Camila Pinelli",
  "desc": "Preenchimento labial em Salvador com a Dra. Camila Pinelli: volume e contorno natural dos lábios com ácido hialurônico, definido na avaliação.",
  "h1": "Preenchimento labial em Salvador",
  "intro": "O preenchimento labial usa ácido hialurônico para devolver volume e definir o contorno dos lábios, sempre respeitando as proporções do seu rosto. A quantidade e o formato são definidos na avaliação, para um resultado natural, sem exagero.",
  "who": ["Lábios com perda de volume ao longo do tempo", "Contorno dos lábios pouco definido", "Boca que parece menor no sorriso e nas fotos", "Quem busca volume natural, sem exagero"],
  "extra": '<section><div class="wrap"><p class="note">Sua dúvida é sobre o queixo, as maçãs do rosto ou as olheiras? <a href="/harmonizacao-facial#avaliacao-facial">Veja como avaliamos o rosto como um todo</a>.</p></div></section>',
  "faqs": [
    ("Como funciona o preenchimento labial?",
     ["O preenchimento labial usa ácido hialurônico para devolver volume e definir o contorno dos lábios, sempre respeitando as proporções do seu rosto. A quantidade e o formato são definidos na avaliação, para um resultado natural, sem exagero."]),
    FAQ_NATURAL, FAQ_DURACAO, FAQ_AVALIACAO,
  ],
 },
 {
  "slug": "bioestimulador-de-colageno", "name": "Bioestimulador de colágeno",
  "title": "Bioestimulador de colágeno em Salvador | Dra. Camila Pinelli",
  "desc": "Bioestimulador de colágeno em Salvador com a Dra. Camila Pinelli: estímulo natural do colágeno para firmeza e sustentação da pele, com avaliação individual.",
  "h1": "Bioestimulador de colágeno em Salvador",
  "intro": "O bioestimulador de colágeno estimula a produção natural de colágeno ao longo do tempo, contribuindo para firmeza, sustentação e qualidade da pele de forma gradual. A indicação depende da avaliação, é nela que vemos se ele faz sentido para o seu caso e como entra no seu plano.",
  "who": ["Pele mais flácida", "Rosto com aspecto de cansaço", "Quem quer estimular a produção de colágeno"],
  "extra": COMPARE,
  "faqs": [
    ("Bioestimulador de colágeno: para quem é indicado?",
     ["Para quem sente a pele mais flácida ou o rosto com aspecto de cansaço e quer estimular a produção de colágeno. A indicação depende da avaliação: é nela que vemos se ele faz sentido para o seu caso e como entra no seu plano."]),
    ("O que muda ao longo do acompanhamento?",
     ["A evolução é observada ao longo do tempo, nos retornos combinados na avaliação. É neles que reavaliamos o plano e decidimos juntas se alguma etapa adicional faz sentido."]),
    FAQ_NATURAL, FAQ_AVALIACAO,
  ],
 },
 {
  "slug": "fios-de-pdo", "name": "Fios de PDO",
  "title": "Fios de PDO em Salvador | Dra. Camila Pinelli",
  "desc": "Fios de PDO em Salvador com a Dra. Camila Pinelli: sustentação e estímulo de colágeno para firmeza da pele, com indicação avaliada caso a caso.",
  "h1": "Fios de PDO em Salvador",
  "intro": "Os fios de PDO são fios absorvíveis que ajudam na sustentação dos tecidos e também estimulam o colágeno na região tratada. A indicação, e se eles fazem sentido para a sua queixa, é definida na avaliação, caso a caso.",
  "who": ["Flacidez e aspecto de rosto caído", "Quem busca sustentação dos tecidos do rosto", "Quem quer estimular o colágeno na região tratada"],
  "extra": COMPARE,
  "faqs": [
    ("Fios de PDO: o que são?",
     ["São fios absorvíveis que estimulam a produção de colágeno e ajudam na firmeza da pele. A indicação, e se eles fazem sentido para a sua queixa, é definida na avaliação."]),
    ("O que os fios não conseguem corrigir?",
     ["Os fios não substituem cirurgia e não corrigem toda queixa de flacidez ou contorno. Na avaliação, explico os limites do recurso para o seu caso e quais outras condutas, ou a decisão de não realizar, fazem mais sentido."]),
    FAQ_DURACAO, FAQ_AVALIACAO,
  ],
 },
 {
  "slug": "saude-capilar", "name": "Saúde capilar",
  "title": "Saúde capilar em Salvador | Dra. Camila Pinelli",
  "desc": "Saúde capilar em Salvador com a Dra. Camila Pinelli: avaliação dos fios e do couro cabeludo, histórico e cuidados, com acompanhamento no consultório.",
  "h1": "Saúde capilar em Salvador",
  "intro": "Na avaliação capilar, conversamos sobre as mudanças que você percebeu nos fios e no couro cabeludo, seu histórico e os cuidados que já faz. Explicamos o que pode ser acompanhado no consultório e quando é importante procurar outro profissional de saúde.",
  "who": ["Queda de cabelo", "Couro cabeludo sensível, com coceira ou descamação", "Fios frágeis e quebradiços"],
  "faqs": [
    ("O que é saúde capilar?",
     ["Na avaliação capilar, conversamos sobre as mudanças que você percebeu nos fios e no couro cabeludo, seu histórico e os cuidados que já faz. Explicamos o que pode ser acompanhado no consultório e quando é importante procurar outro profissional de saúde."]),
    ("A consulta identifica a causa da queda?",
     ["A consulta não garante a identificação da causa. Se a queixa exigir investigação além do atendimento que oferecemos, orientamos o encaminhamento antes de definir os próximos passos."]),
    ("O que devo levar à avaliação capilar?",
     ["Se tiver, traga a lista de produtos que usa nos fios e no couro cabeludo e conte há quanto tempo percebeu as mudanças. Isso ajuda a organizar a conversa sobre histórico e cuidados."]),
    FAQ_AVALIACAO,
  ],
 },
 {
  "slug": "limpeza-de-pele", "name": "Limpeza de pele", "cta": "Agendar com a equipe",
  "title": "Limpeza de pele em Salvador | Dra. Camila Pinelli",
  "desc": "Limpeza de pele em Salvador, no STIEP: cuidado de base para a pele saudável, com hidratação e orientação para a rotina em casa.",
  "h1": "Limpeza de pele em Salvador",
  "intro": "A limpeza de pele é o cuidado de base para manter a pele saudável: remoção de impurezas e cravos, com hidratação e orientação para a sua rotina em casa. O atendimento é presencial, no consultório do STIEP, em Salvador.",
  "who": ["Cravos e impurezas", "Pele oleosa", "Quem quer manter a pele saudável no dia a dia"],
  "faqs": [
    ("Quem realiza a limpeza de pele?",
     ["O atendimento é feito pela equipe da clínica, no consultório do STIEP, em Salvador. Ao agendar pelo WhatsApp, confirmamos quem fará o seu atendimento e os horários presenciais disponíveis."]),
    ("Quem precisa de limpeza de pele?",
     ["Quem tem cravos, impurezas ou pele oleosa, e quem quer manter a pele saudável. Na avaliação, vemos o que a sua pele precisa e como a limpeza de pele entra no seu plano."]),
    ("Com que frequência fazer limpeza de pele?",
     ["Depende do seu tipo de pele e da sua rotina. A frequência ideal é combinada na avaliação, de acordo com o seu caso."]),
  ],
 },
]

STEPS = [
 ("1. Avaliação", "É nela que te escuto, entendo sua queixa principal e analiso sua pele. Sem essa etapa, não há como montar um plano seguro e personalizado."),
 ("2. Plano", "Te explico qual caminho faz mais sentido para o seu caso e, se outro procedimento, ou uma combinação, atender melhor à sua queixa, te apresento essa possibilidade com transparência. Decidimos juntas o que faz sentido para você."),
 ("3. Acompanhamento", "Após o procedimento, acompanhamos sua evolução com calma e atenção, e combinamos quando uma manutenção costuma ser indicada."),
]

def faq_block(items):
    out = ['<div class="faq">']
    for q, paras in items:
        body = ''.join(f'<p>{p}</p>' for p in paras)
        out.append('<details>\n'
            f'<summary>{q}\n'
            '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>\n'
            '</summary>\n'
            f'<div class="answer">{body}</div>\n</details>')
    out.append('</div>')
    return '\n'.join(out)

def page_html(p, others):
    url = f"https://dracamilapinelli.com.br/{p['slug']}"
    cta = p.get('cta', 'Agendar avaliação presencial')
    who_items = ''.join(f'<li>{w}</li>' for w in p['who'])
    step_items = ''.join(f'<article class="service"><h3>{t}</h3><p>{d}</p></article>' for t, d in STEPS)
    other_links = ''.join(f'<li><a href="/{o["slug"]}">{o["name"]}</a></li>' for o in others)
    service_ld = json.dumps({
        "@context": "https://schema.org", "@type": "Service",
        "@id": url + "#servico", "name": p['h1'], "url": url,
        "provider": {"@id": "https://dracamilapinelli.com.br/#negocio",
                     "@type": "HealthAndBeautyBusiness", "name": "Dra. Camila Pinelli",
                     "url": "https://dracamilapinelli.com.br/"},
        "areaServed": "Salvador, BA"}, ensure_ascii=False)
    crumb_ld = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": "https://dracamilapinelli.com.br/"},
            {"@type": "ListItem", "position": 2, "name": p['name'], "item": url}]}, ensure_ascii=False)
    faq_ld = ''
    if p.get('faq_schema'):
        entries = [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": ' '.join(paras)}}
                   for q, paras in p['faqs']]
        faq_ld = ('<script type="application/ld+json">\n' +
                  json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                              "mainEntity": entries}, ensure_ascii=False) + '\n    </script>')
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <title>{html.escape(p['title'])}</title>
    <meta name="description" content="{html.escape(p['desc'])}" />
    <link rel="canonical" href="{url}" />
    <meta property="og:type" content="website" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:site_name" content="Dra. Camila Pinelli" />
    <meta property="og:title" content="{html.escape(p['title'])}" />
    <meta property="og:description" content="{html.escape(p['desc'])}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:image" content="https://dracamilapinelli.com.br/assets/camila-espelho.webp" />
    <meta property="og:image:alt" content="Dra. Camila Pinelli sorrindo em frente ao espelho, vestindo conjunto branco, em ambiente claro e acolhedor" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{html.escape(p['title'])}" />
    <meta name="twitter:description" content="{html.escape(p['desc'])}" />
    <meta name="twitter:image" content="https://dracamilapinelli.com.br/assets/camila-espelho.webp" />
    <link rel="icon" type="image/png" href="/assets/logo_camila_pinelli.png" />
    {gtag}
    <script type="application/ld+json">
    {service_ld}
    </script>
    <script type="application/ld+json">
    {crumb_ld}
    </script>
    {faq_ld}
    <style>{style}</style>
  </head>
  <body>
    <header class="nav">
      <div class="wrap nav-inner">
        <a class="brand" href="/">Dra. Camila Pinelli<span>Estética Avançada • Salvador</span></a>
        <nav class="nav-links" aria-label="Navegação principal">
          <a href="/#sobre">Sobre</a>
          <a href="/harmonizacao-facial">Harmonização facial</a>
          <a href="/#servicos">Serviços</a>
          <a href="/#resultados">Resultados</a>
          <a href="/#faq">Perguntas frequentes</a>
        </nav>
        <a class="btn btn-wa btn-sm" href="{WA}" target="_blank" rel="noopener">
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
          <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">
            {wa_svg}
            {cta}
          </a>
          <p class="wa-note">{WA_NOTE}</p>
        </div>
      </section>

      <section id="para-quem" class="section-soft">
        <div class="wrap">
          <p class="kicker">Para quem é</p>
          <h2>Quando esse cuidado <em>faz sentido</em></h2>
          <ul class="check-list">
            {who_items}
          </ul>
          <p class="note">A indicação é sempre definida na avaliação, a partir da sua queixa principal. Nada é imposto, decidimos juntas o que faz sentido para você.</p>
        </div>
      </section>

      {p.get('extra', '')}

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
              <p>Me chama no WhatsApp e agende sua avaliação presencial. {WA_NOTE}</p>
              <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">
                {wa_svg}
                Chamar no WhatsApp
              </a>
              <p class="cta-phone">WhatsApp <strong>(71) 98116-0014</strong> • Salvador, BA</p>
              <p class="cta-phone" style="margin-top:6px">Endereço: Rua Arthur de Azevêdo Machado, 1459, STIEP, Salvador, BA, CEP 41770-790</p>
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
            <p style="margin-top:12px">Camila Rocha Pinelli | Enfermeira Esteta | COREN-BA 603784-ENF<br />Especialista em Saúde em Estética Avançada</p>
            <p>Rua Arthur de Azevêdo Machado, 1459, STIEP<br />Salvador, BA, CEP 41770-790</p>
          </div>
          <nav class="footer-links" aria-label="Links do rodapé">
            <a href="https://www.instagram.com/dracamilapinelli" target="_blank" rel="noopener">Instagram: @dracamilapinelli</a>
            <a href="{WA}" target="_blank" rel="noopener">WhatsApp: (71) 98116-0014</a>
            <a href="/harmonizacao-facial">Harmonização facial</a>
            <a href="/#servicos">Serviços</a>
            <a href="/#faq">Perguntas frequentes</a>
          </nav>
        </div>
        <p class="footer-small">Conteúdo informativo. Nenhum procedimento é indicado sem avaliação prévia e os resultados variam de pessoa para pessoa.</p>
      </div>
    </footer>

    <a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Agendar avaliação pelo WhatsApp">
      {wa_svg}
      Agendar avaliação
    </a>

  </body>
</html>
"""

for p in PAGES:
    others = [o for o in PAGES if o['slug'] != p['slug']]
    out = page_html(p, others)
    path = os.path.join(OUT, p['slug'] + '.html')
    open(path, 'w').write(out)
    print('wrote', path, len(out), 'bytes')

# Home verbatim from source (source already carries final links and texts)
open(os.path.join(OUT, 'index.html'), 'w').write(home)
print('wrote index.html', len(home), 'bytes')

# Sitemap: existing lastmod kept (2026-12-11); harmonizacao without lastmod
# until the real January publication date. Update all lastmod on publish.
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '  <url>\n    <loc>https://dracamilapinelli.com.br/</loc>\n    <lastmod>2026-12-11</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>1.0</priority>\n  </url>']
for p in PAGES:
    if p['slug'] == 'harmonizacao-facial':
        sm.append(f'  <url>\n    <loc>https://dracamilapinelli.com.br/{p["slug"]}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>')
    else:
        sm.append(f'  <url>\n    <loc>https://dracamilapinelli.com.br/{p["slug"]}</loc>\n    <lastmod>2026-12-11</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>')
sm.append('</urlset>')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')

open(os.path.join(OUT, 'robots.txt'), 'w').write(
    'User-agent: *\nAllow: /\n\nSitemap: https://dracamilapinelli.com.br/sitemap.xml\n')
open(os.path.join(OUT, '_redirects'), 'w').write(
    '/index.html / 301\n'
    '/whatsapp https://wa.me/5571981160014?text=Ol%C3%A1!%20Vim%20pelo%20Instagram%20da%20Dra.%20Camila%20e%20quero%20continuar%20por%20aqui. 301\n')

bad = []
for root, dirs, files in os.walk(OUT):
    if '.git' in root:
        continue
    for f in files:
        if not f.endswith(('.html', '.xml', '.txt')) and f != '_redirects':
            continue
        txt = open(os.path.join(root, f), errors='ignore').read()
        for forbidden in ['—', '–', 'online', 'Ultraformer', 'R$', '180568',
                          '12.9714', '38.5014', 'a decisão é feita juntas',
                          'Quero saber mais', 'qualquer botão']:
            if forbidden.lower() in txt.lower():
                bad.append((f, forbidden))
print('VERIFICATION problems:', bad if bad else 'none')
print('deploy files:', sorted(os.listdir(OUT)))
