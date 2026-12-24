#!/usr/bin/env python3
"""Write the Timeline page, timeline/: the macrohistorical civilisational
process of the metacrisis, from protocrisis to hypercrisis - the diagram that
closes the (hidden) essay of themetacrisis.defined (its drawing kept for
reference as tools/timeline/diagram.svg), redrawn in the style of the site's
diagrams by tools/timeline_html.py.

It shares the head of the diagrams pages (tools/make-diagram-pages.py), on
the canvas.

Usage (from the repository root): python3 tools/make-timeline-page.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timeline_html

SITE = 'https://maxramsahoye.github.io/themetacrisis.global/'
DEFINED = 'https://maxramsahoye.github.io/themetacrisis.defined/'

src = open('tools/make-diagram-pages.py', encoding='utf-8').read()
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S).group(1)
HEAD = HEAD.replace('<body class="no-band diagram-page" data-show="overview-main">',
                    '<body class="no-band diagram-page timeline-page desc-wide" data-show="timeline">')
HEAD = re.sub(r'\s*<!-- \?embed:.*?</script>', '', HEAD, flags=re.S)

# the figure's title, subtitle and caption; the timeline itself is drawn by
# tools/timeline_html.py with assets/timeline.css
CSS = '''    .timeline-figure { width: var(--wide-col); margin: 8px 0 140px calc((100% - var(--wide-col)) / 2); }
    .timeline-figure .figure-title { margin: 0; font-family: var(--serif); font-weight: 600; font-size: 28px; line-height: 1.3; text-align: center; text-wrap: balance; }
    .timeline-figure .figure-subtitle { margin: 6px 0 48px; font-family: var(--serif); font-size: 24px; font-style: italic; color: var(--muted); text-align: center; }
    .timeline-figure figcaption { max-width: 640px; margin: 56px auto 0; font-family: var(--serif); font-size: 19px; line-height: 1.45; color: var(--muted); text-align: center; text-wrap: balance; }
    @media (max-width: 700px) { .timeline-figure .figure-title { font-size: 22px; } .timeline-figure .figure-subtitle { font-size: 19px; margin-bottom: 32px; } }
'''

FOOT = '''  </main>
  <a class="site-title" href="{b}">The<br>Metacrisis</a>
  <script src="{b}assets/site.js?v=dg3" data-base="{b}"></script>
  <script src="{b}assets/tools.js?v=nav12" data-hide-until=".diagram-top"></script>
</body>
</html>
'''


b = '../'
page = (HEAD.format(b=b, title='Timeline — The Metacrisis', site=SITE, url=SITE + 'timeline/',
                    desc='The macrohistorical civilisational process of the metacrisis: from protocrisis to hypercrisis.',
                    back='../', back_label='Back to the article') +
        '    <div class="diagram-top wide-top">\n'
        '    <div class="diagram-head">\n'
        '    <h1 class="page-title"><a class="heading-link title-top" href="#">Timeline</a></h1>\n'
        '    <p class="diagram-desc">The macrohistorical civilisational process of <a class="plain-link" href="../"><em>The Metacrisis</em></a>: its early stage, the protocrisis, '
        'and its late stage, the hypercrisis, from the Neolithic Revolution to the (Artificial) Intelligence Revolution.</p>\n'
        '    </div>\n'
        '    </div>\n\n'
        '    <figure class="timeline-figure">\n'
        '      <p class="figure-title">The Macrohistorical Civilisational Process of the Metacrisis:</p>\n'
        '      <p class="figure-subtitle">From Protocrisis to Hypercrisis</p>\n'
        '      ' + timeline_html.render().replace('\n', '\n      ') + '\n'
        '      <figcaption>A diagram introducing the neologisms of the protocrisis and the hypercrisis to indicate the early-stage and '
        'late-stage of the metacrisis and represent a synthesis of the civilisational and modernist views.</figcaption>\n'
        '    </figure>\n' + timeline_html.SCRIPT + '\n' + FOOT.format(b=b))
page = page.replace('  <style>\n', '  <style>\n' + CSS, 1)
page = page.replace('  <style>\n', '  <link rel="stylesheet" href="../assets/timeline.css?v=tl1">\n  <style>\n', 1)
os.makedirs('timeline', exist_ok=True)
open('timeline/index.html', 'w', encoding='utf-8').write(page)
print('Wrote timeline/index.html')
