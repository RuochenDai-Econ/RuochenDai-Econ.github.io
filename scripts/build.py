"""Build the static homepage and three research category pages using Python's standard library.

Edit content/papers.json for research entries and content/profile.json for the
biography. Run python3 scripts/build.py, then commit the generated HTML too.
GitHub Pages serves the files directly; it does not need Python or JavaScript.
"""
import json
from html import escape
from pathlib import Path
from cer_open_data import render_index

ROOT = Path(__file__).resolve().parents[1]
papers = json.loads((ROOT / 'content/papers.json').read_text())
earlier_research = json.loads((ROOT / 'content/earlier-research.json').read_text())
coverage = json.loads((ROOT / 'content/coverage.json').read_text())
profile = json.loads((ROOT / 'content/profile.json').read_text())
SITE = 'https://ruochendai-econ.github.io'


def page(title, body, current, prefix='', path='/'):
    navigation = []
    for label, nav_path, key in [('Home', '', 'home'), ('Research', 'research/', 'research'),
                             ('CER Open Data', 'cer-open-data/', 'cer-open-data'),
                             (profile['cv_label'], profile['cv'], 'cv')]:
        active = ' aria-current="page"' if key == current else ''
        label_html = '<em>' + escape(label) + '</em>' if key == 'cv' else escape(label)
        navigation.append(f'<a href="{prefix}{nav_path or "./"}"{active}>{label_html}</a>')
    description = ('Ruochen Dai, economist at the Central University of Finance and Economics. '
                   'Research on entrepreneurship, firm dynamics, and development economics.')
    if current == 'cer-open-data':
        description = 'Data sources used in China Economic Review, with access information, article DOIs and paired Dataverse replication package DOIs.'
    extra_style = ('<link rel="stylesheet" href="' + prefix + 'assets/cer-open-data.css">'
                   if current == 'cer-open-data' else '')
    url = SITE + path
    document_title = ('Ruochen Dai 戴若尘 | Economist at CUFE' if current == 'home'
                      else title + ' | Ruochen Dai')
    person = {
        '@context': 'https://schema.org', '@type': 'Person',
        'name': 'Ruochen Dai', 'alternateName': '戴若尘', 'url': SITE + '/',
        'jobTitle': profile['position'],
        'affiliation': {'@type': 'CollegeOrUniversity',
                        'name': 'Central University of Finance and Economics'},
        'sameAs': ['https://econ.cufe.edu.cn/info/1033/6641.htm'],
    }
    structured_data = ('<script type="application/ld+json">' + json.dumps(person, ensure_ascii=False)
                       + '</script>') if current == 'home' else ''
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(document_title)}</title>
  <meta name="description" content="{description}">
{structured_data}
  <meta name="theme-color" content="#8c202a">
  <meta property="og:title" content="{escape(document_title)}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/ruochen-dai.jpg">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}assets/style.css">
  {extra_style}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="wordmark" href="{prefix or './'}">Ruochen Dai <span lang="zh-CN">戴若尘</span></a>
      <nav aria-label="Main navigation">{' '.join(navigation)}</nav>
    </div>
  </header>
  {body}
  <footer class="site-footer">
    <span>Ruochen Dai · Central University of Finance and Economics</span>
    <a href="mailto:{profile['email']}">{profile['email']}</a>
  </footer>
</body>
</html>
'''


def publication_details(paper):
    details = paper.get('volume', '')
    if paper.get('number'):
        details += f'({paper["number"]})'
    locator = paper.get('pages', '').replace('--', '–') or paper.get('article_number', '')
    if locator:
        details += (', ' if details else '') + locator
    return details or paper.get('note', '')


def coverage_rows(paper_id):
    rows = []
    for group in coverage.get(paper_id, []):
        label = group['label']
        citation = label in ('Policy citation', 'Review article')
        if citation and len(group['links']) > 1:
            label += 's'
        links = [f'<a href="{escape(link["url"])}" title="{escape(link["title"])}">'
                 f'{escape(link["label"])}</a>' for link in group['links']]
        separator = '<br>' if citation else ' · '
        rows.append(f'<div><span class="coverage-label">{escape(label)}</span>'
                    + '<span>' + separator.join(links) + '</span></div>')
    return '        <div class="paper-coverage">' + ''.join(rows) + '</div>\n' if rows else ''


def paper_row(paper, prefix):
    chinese = paper['language'] == 'zh'
    coauthors = [name for name in paper['authors'] if name not in ('Ruochen Dai', '戴若尘')]
    if chinese:
        authors = '与' + '、'.join(coauthors) + '合作'
    elif len(coauthors) > 1:
        authors = 'with ' + ', '.join(coauthors[:-1]) + ' and ' + coauthors[-1]
    else:
        authors = 'with ' + coauthors[0]
    journal = ''
    if paper['journal']:
        journal = (f'<p class="journal"><em>{escape(paper["journal"])}</em>, '
                   f'{paper["year"]}. {escape(publication_details(paper))}.</p>')
    if paper.get('review_status'):
        journal = (f'<p class="journal"><em>{escape(paper["review_journal"])}</em>'
                   f' — {escape(paper["review_status"])}.</p>')
    if paper.get('display_note'):
        journal += f'<p class="journal">{escape(paper["display_note"])}</p>'
    links = []
    if paper.get('pdf'):
        links.append(f'<a href="{prefix}{paper["pdf"]}">Paper</a>')
    elif paper.get('paper_url'):
        links.append(f'<a href="{escape(paper["paper_url"])}">Paper</a>')
    if paper['doi']:
        links.append(f'<a href="https://doi.org/{escape(paper["doi"])}">Journal</a>')
    links.append(f'<a href="{prefix}papers/{paper["id"]}.bib" download>BibTeX</a>')
    language = 'zh-CN' if chinese else 'en'
    abstract_label = '摘要' if chinese else 'Abstract'
    abstract = ''
    if paper.get('abstract'):
        abstract = (f'      <details class="paper-abstract"><summary>{abstract_label}</summary>\n'
                    f'        <p class="abstract">{escape(paper["abstract"])}</p>\n'
                    '      </details>\n')
    return f'''<article class="paper" id="{paper['id']}" lang="{language}">
      <div class="paper-info">
        <h3>{escape(paper['title'])}</h3>
        <p class="coauthors">{escape(authors)}</p>
        {journal}
        <p class="paper-links">{' <span aria-hidden="true">|</span> '.join(links)}</p>
{coverage_rows(paper['id'])}      </div>
{abstract}    </article>'''


def write_bibtex(paper):
    fields = {'title': '{' + paper['title'] + '}',
              'author': ' and '.join('{' + a + '}' if paper['language'] == 'zh' else a for a in paper['authors'])}
    if paper.get('year'):
        fields['year'] = str(paper['year'])
    if paper['journal']:
        fields['journal'] = paper['journal']
    if paper['doi']:
        fields['doi'] = paper['doi']
    for key in ('volume', 'number', 'pages', 'note'):
        if paper.get(key):
            fields[key] = paper[key]
    # Standard BibTeX styles print electronic article numbers from pages.
    if paper.get('article_number'):
        fields['pages'] = paper['article_number']
    if paper.get('review_status'):
        fields['note'] = paper['review_status'] + ', ' + paper['review_journal']
    fields['url'] = (SITE + '/' + paper['pdf'] if paper.get('pdf') else
                     paper.get('paper_url', SITE + '/research/working-papers/#' + paper['id']))
    kind = 'article' if paper['status'] == 'publication' else 'unpublished'
    # Escape TeX special characters without changing author order or title case.
    lines = [f'@{kind}{{{paper["id"]},']
    for key, value in fields.items():
        value = value.replace('&', r'\&').replace('%', r'\%').replace('_', r'\_')
        lines.append(f'  {key} = {{{value}}},')
    lines.append('}')
    (ROOT / 'papers' / (paper['id'] + '.bib')).write_text('\n'.join(lines) + '\n')


for paper in papers:
    assert paper['status'] in ('publication', 'working-paper')
    if paper.get('pdf'):
        assert (ROOT / paper['pdf']).is_file(), paper['pdf']
    write_bibtex(paper)
assert len({p['id'] for p in papers}) == len(papers)
for paper in earlier_research:
    assert paper['status'] == 'unpublished'
    write_bibtex(paper)
all_ids = [p['id'] for p in papers + earlier_research]
assert len(set(all_ids)) == len(all_ids)
assert set(coverage).issubset(all_ids)
featured = {'Author commentary': [], 'Media coverage': [], 'Policy citation': []}
for paper_id, groups in coverage.items():
    labels = [group['label'] for group in groups]
    assert set(labels) <= {'Author commentary', 'Media coverage', 'Policy citation', 'Review article'}, paper_id
    assert len(labels) == len(set(labels)), paper_id
    for group in groups:
        assert group['links'], paper_id
        for link in group['links']:
            assert link['url'].startswith('https://'), paper_id
            assert bool(link.get('highlight')) == bool(link.get('outlet')), paper_id
            if link.get('highlight'):
                assert group['label'] in featured, paper_id
                featured[group['label']].append(link)

categories = [
    ('english', 'English Publications', 'research/', 'publication', 'en'),
    ('chinese', '中文发表', 'research/chinese/', 'publication', 'zh'),
    ('working', 'Working Papers', 'research/working-papers/', 'working-paper', 'en'),
]
for category, label, path, status, language in categories:
    prefix = '../' * path.count('/')
    selected = [p for p in papers if p['status'] == status and p['language'] == language]
    navigation = []
    for key, nav_label, nav_path, _, _ in categories:
        active = ' aria-current="page"' if key == category else ''
        navigation.append(f'<a href="{prefix}{nav_path}"{active}>{nav_label}</a>')
    rows = '\n'.join(paper_row(p, prefix) for p in selected)
    archive = ''
    if category == 'working' and earlier_research:
        archive_rows = '\n'.join(paper_row(p, prefix) for p in earlier_research)
        archive = ('    <section class="earlier-research" aria-labelledby="earlier-heading">'
                   '<h2 id="earlier-heading">Earlier unpublished research</h2>'
                   + archive_rows + '</section>\n')
    research = f'''<main id="main" class="research-page">
    <div class="page-heading"><h1>Research</h1>
      <nav class="section-nav" aria-label="Research categories">{' '.join(navigation)}</nav>
    </div>
    <section aria-labelledby="category-heading">
      <h2 id="category-heading">{label}</h2>
      {rows}
    </section>
{archive}    <p class="back-top"><a href="#main">Back to top ↑</a></p>
  </main>'''
    destination = ROOT / path / 'index.html'
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(page(label, research, 'research', prefix, '/' + path))

grants = json.loads((ROOT / 'content/grants.json').read_text())
grant_rows = []
for grant in grants:
    chinese_title = ('<p class="grant-chinese" lang="zh-CN">' + escape(grant['title_zh']) + '</p>') if grant['title_zh'] else ''
    period = (' · ' + escape(grant['period'])) if grant['period'] else ''
    grant_rows.append(f'<article class="grant"><h3>{escape(grant["title"])}</h3>{chinese_title}'
                      f'<p>{escape(grant["funder"])} · {escape(grant["type"])}<br>'
                      f'Grant No. {grant["number"]}{period}</p></article>')

# Reuse the source URLs from the paper pages for the selected links on Home.
highlights = []
for link in featured['Author commentary'] + featured['Media coverage'] + featured['Policy citation']:
    highlights.append(f'<li><span>{escape(link["outlet"])}</span>'
                      f'<a href="{escape(link["url"])}">{escape(link["highlight"])}</a></li>')

biography = '\n'.join('<p>' + escape(paragraph) + '</p>' for paragraph in profile['biography'])
home = f'''<main id="main" class="home-page">
    <section class="profile" aria-labelledby="name">
      <div class="portrait-column">
        <img class="portrait" src="assets/ruochen-dai.jpg" alt="Ruochen Dai punting on a river" width="768" height="1024" fetchpriority="high">
      </div>
      <div class="biography">
        <h1 id="name">Ruochen Dai <span lang="zh-CN">戴若尘</span></h1>
        <p class="position">{escape(profile['position'])}<br>
          <a href="https://econ.cufe.edu.cn/">School of Economics</a><br>
          Central University of Finance and Economics</p>
        {biography}
        <p>I serve as Data Editor at <em>China Economic Review</em>.</p>
        <p class="contact"><a href="mailto:{profile['email']}">{profile['email']}</a></p>
        <p class="profile-links"><a href="research/">Research</a><span aria-hidden="true"> / </span>
          <a href="{profile['cv']}"><em>{escape(profile["cv_label"])}</em> <span class="file-type">PDF</span></a><span aria-hidden="true"> / </span>
          <a href="https://econ.cufe.edu.cn/info/1033/6641.htm">University profile</a></p>
      </div>
    </section>
    <section class="home-research" aria-labelledby="research-heading">
      <div><h2 id="research-heading">Research</h2><p>Entrepreneurship · Firm dynamics · Development economics</p></div>
      <div class="research-intro"><p>My work examines how entrepreneurs create and grow firms, and how networks, institutions, and technology shape these decisions.</p>
        <a href="research/">Publications &amp; working papers →</a></div>
    </section>
    <section class="home-coverage" aria-labelledby="coverage-heading">
      <h2 id="coverage-heading">Selected Media &amp; Citations</h2>
      <ul>{''.join(highlights)}</ul>
    </section>
    <section class="home-grants" aria-labelledby="grants-heading">
      <h2 id="grants-heading">Research Grants</h2>
      {''.join(grant_rows)}
    </section>
  </main>'''

(ROOT / 'index.html').write_text(page('Home', home, 'home'))
print(f'Built Home and three research categories with {len(papers)} papers and BibTeX files.')


# CER Open Data contains source descriptions and references, never research records.
catalog = json.loads((ROOT / 'content/cer_open_data.json').read_text())
cer_directory = ROOT / 'cer-open-data'
cer_directory.mkdir(exist_ok=True)
(cer_directory / 'index.html').write_text(page('CER Open Data', render_index(catalog), 'cer-open-data', '../', '/cer-open-data/'))
print('Built CER Open Data.')
