#!/usr/bin/env python3
"""Write the Pages page, list/: every page of the site with a line on each,
on the band colour across the whole window (after the Pages page of
complexemergencemodel.systems). The article's hamburger opens it, as does
the M key on any page.

It shares the head of the diagrams pages (tools/make-diagram-pages.py).

Usage (from the repository root): python3 tools/make-list-page.py
"""
import os
import re

SITE = 'https://maxramsahoye.github.io/themetacrisis.global/'

src = open('tools/make-diagram-pages.py', encoding='utf-8').read()
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S).group(1)
HEAD = HEAD.replace('<body class="no-band diagram-page" data-show="overview-main">',
                    '<body class="on-band list-page">')
HEAD = re.sub(r'\s*<!-- \?embed:.*?</script>', '', HEAD, flags=re.S)

PAGES = [
    ('Article', '', '<em>The Metacrisis: as Problem Complex, Generative Dynamics and Attractor States</em>'),
    ('Diagrams', 'diagrams/', 'The problem complex, generative dynamics and attractor states, drawn as interactive diagrams'),
    ('Dynamics', 'dynamics/', 'How the generative dynamics produce the problem complex and drive towards the attractor states'),
    ('Decomposed', 'decomposed/', 'Each generator of the generative dynamics decomposed through the Complex Emergence Model'),
    ('Appendix', 'appendix/', '<em>What is the Metacrisis and What Should it Be?</em> &ndash; an essay'),
    ('Timeline', 'timeline/', 'The macrohistorical civilisational process of the metacrisis, from protocrisis to hypercrisis'),
    ('Genealogy', 'genealogy/', 'The intellectual histories of the three attractors model and the multi-polar trap'),
    ('Readings', 'https://maxramsahoye.github.io/civilisationresearch.paradigm/readings/', 'A reading list for civilisation research, from <em>The Civilisation Research Paradigm</em>'),
    ('PDF', 'pdf/', 'The article as a PDF'),
]

# the whole page on the band; the title and the pages in the middle of the
# screen, set left, in two columns read across
CSS = '''    html, body.list-page { background: var(--band-bg); }
    .list-page .site-footer, .list-page .top-nav { display: none !important; }
    .list-page .page-main { min-height: 100vh; min-height: 100svh; box-sizing: border-box; display: flex; align-items: center; justify-content: center; max-width: none; padding: 112px 24px 80px; }
    .pages-box { width: min(1040px, 100%); }
    .list-page .page-title { margin: 0 0 48px; }
    .list-page .page-title a { color: inherit; text-decoration: none; }
    .menu { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 72px; list-style: none; margin: 0; padding: 0; }
    @media (max-width: 760px) { .menu { grid-template-columns: minmax(0, 1fr); } }
    .menu a { display: block; padding: 22px 0; font-family: var(--sans); font-weight: 600; letter-spacing: -0.02em; font-size: 24px; line-height: 1.2; color: inherit; text-decoration: none; }
    .menu-desc { display: block; margin-top: 6px; font-family: var(--serif); font-weight: 400; letter-spacing: 0; font-size: 20px; line-height: 1.35; color: var(--canvas-ink); }
    .menu a:hover .menu-title, .menu a:focus-visible .menu-title { text-decoration: underline; text-decoration-thickness: 1.5px; text-underline-offset: 5px; }
    .menu a:focus { outline: none; }
    @media (max-width: 600px) { .list-page .page-main { padding-top: 96px; } .menu a { font-size: 21px; padding: 18px 0; } .menu-desc { font-size: 18px; } }
'''

FOOT = '''  </main>
  <a class="site-title over-band" href="{b}">The<br>Metacrisis</a>
  <script src="{b}assets/site.js?v=dg6" data-base="{b}"></script>
  <script src="{b}assets/tools.js?v=nav20"></script>
</body>
</html>
'''

b = '../'
# pages on other sites (the Readings, on the Civilisation Research Paradigm)
# open in a new tab
items = ''.join('      <li><a href="%s"%s><span class="menu-title">%s</span><span class="menu-desc">%s</span></a></li>\n'
                % (((href, ' target="_blank" rel="noopener"') if href.startswith('http') else (b + href, '')) + (title, desc))
                for title, href, desc in PAGES)
page = (HEAD.format(b=b, title='Pages — The Metacrisis', site=SITE, url=SITE + 'list/',
                    desc='All the pages of The Metacrisis.', back='../', back_label='Back to the article') +
        '    <div class="pages-box on-band">\n'
        '    <h1 class="page-title"><a class="heading-link title-top" href="#">Pages</a></h1>\n'
        '    <ul class="menu">\n' + items + '    </ul>\n'
        '    </div>\n' + FOOT.format(b=b))
page = page.replace('  <style>\n', '  <style>\n' + CSS, 1)
os.makedirs('list', exist_ok=True)
open('list/index.html', 'w', encoding='utf-8').write(page)
print('Wrote list/index.html')
