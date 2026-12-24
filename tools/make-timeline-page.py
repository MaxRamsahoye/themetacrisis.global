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

# the page's title and subtitle (the diagram's own); the timeline itself is drawn by
# tools/timeline_html.py with assets/timeline.css
CSS = '''    /* the switch between the views, above the diagram on the right */
    .timeline-figure .tl-controls { display: flex; justify-content: flex-end; margin: 0 0 28px; }
    @media (max-width: 700px) { .timeline-figure .tl-controls { justify-content: flex-start; } }
    .timeline-figure { width: var(--wide-col); margin: 8px 0 140px calc((100% - var(--wide-col)) / 2); }
    .timeline-page .page-title { text-wrap: balance; }
    /* no grey text on this page, as in the Appendix's diagram: the muted
       colour is the ink (the menu and the view switch keep it, to show what
       is not chosen) */
    body.timeline-page { --muted-ui: var(--muted); }
    .timeline-page .page-main { --muted: var(--ink); }
    .timeline-page .tl-switch { --muted: var(--muted-ui); }
    /* the subtitle as in the diagram section of the Appendix: Inter */
    .timeline-page .page-subtitle { margin: 14px 0 28px; font-family: var(--sans); font-weight: 400; font-size: 24px; font-style: normal; line-height: 1.3; color: var(--muted); }
    @media (max-width: 700px) { .timeline-page .page-subtitle { font-size: 20px; } }
'''

FOOT = '''  </main>
  <a class="site-title" href="{b}">The<br>Metacrisis</a>
  <script src="{b}assets/site.js?v=dg5" data-base="{b}"></script>
  <script src="{b}assets/tools.js?v=nav20" data-hide-until=".diagram-top"></script>
</body>
</html>
'''


b = '../'
page = (HEAD.format(b=b, title='Timeline — The Metacrisis', site=SITE, url=SITE + 'timeline/',
                    desc='The macrohistorical civilisational process of the metacrisis: from protocrisis to hypercrisis.',
                    back='../', back_label='Back to the article') +
        '    <div class="diagram-top wide-top">\n'
        '    <div class="diagram-head">\n'
        '    <h1 class="page-title"><a class="heading-link title-top" href="#">The Macrohistorical Civilisational Process of the Metacrisis</a></h1>\n'
        '    <p class="page-subtitle">From Protocrisis to Hypercrisis</p>\n'
        '    <p class="diagram-desc">' + timeline_html.DESC + '</p>\n'
        '    </div>\n'
        '    </div>\n\n'
        '    <figure class="timeline-figure" data-tl-views>\n'
        '      <div class="tl-controls">' + timeline_html.switch() + '</div>\n'
        '      ' + timeline_html.render(hint=False, views=True).replace('\n', '\n      ') + '\n'
        '    </figure>\n' + timeline_html.SCRIPT + '\n' + FOOT.format(b=b))
page = page.replace('  <style>\n', '  <style>\n' + CSS, 1)
# the page's own theme: dark unless the visitor changes it here (site.js
# reads the two attributes, and keeps the choice for this page alone)
page = page.replace('<html lang="en">', '<html lang="en" data-theme-key="timeline" data-theme-default="dark">', 1)
page = page.replace('</head>', '''  <script>
    try {
      var t = localStorage.getItem('tmc.theme.timeline') || 'dark';
      if (t === 'light') document.documentElement.removeAttribute('data-theme');
      else document.documentElement.setAttribute('data-theme', t);
    } catch (e) { document.documentElement.setAttribute('data-theme', 'dark'); }
  </script>
</head>''', 1)
page = page.replace('  <style>\n', '  <link rel="stylesheet" href="../assets/timeline.css?v=tl27">\n  <style>\n', 1)
os.makedirs('timeline', exist_ok=True)
open('timeline/index.html', 'w', encoding='utf-8').write(page)
print('Wrote timeline/index.html')
