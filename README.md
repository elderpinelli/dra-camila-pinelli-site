# Site Dra. Camila Pinelli

Código do site [dracamilapinelli.com.br](https://dracamilapinelli.com.br), publicado via Netlify.

## Estrutura

- `index.html`: página inicial
- `harmonizacao-facial.html`, `toxina-botulinica.html`, `preenchimento-labial.html`, `bioestimulador-de-colageno.html`, `fios-de-pdo.html`, `saude-capilar.html`, `limpeza-de-pele.html`: páginas de procedimentos
- `assets/`: imagens públicas referenciadas por schema e Open Graph
- `robots.txt` e `sitemap.xml`: SEO
- `_redirects`: redirecionamentos do Netlify (por exemplo, `/whatsapp`)
- `scripts/build_procedure_pages.py`: gerador das páginas de procedimentos

## Publicação

Deploy manual no Netlify a partir desta pasta. Cada alteração no site deve ser commitada neste repositório, para manter o histórico de versões.

## Prévia de janeiro de 2027

A branch `previa-janeiro-2027` guarda a prévia da auditoria de 18/12/2026 e da devolutiva técnica, sem publicação. Publicar somente a partir de 04/01/2027, após confirmar créditos da Netlify, aprovação dos textos clínicos e pendências do relatório. Na publicação, atualizar o `lastmod` do sitemap para a data real nas páginas alteradas e incluir a data da página de harmonização facial. Reversão: voltar ao commit anterior da branch `main` e refazer o deploy manual dessa versão.
