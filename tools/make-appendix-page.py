#!/usr/bin/env python3
"""Write the Appendix page, appendix/: the essay 'What is the Metacrisis and
What Should it Be?', kept hidden on themetacrisis.defined, set in the site's
text column. Its closing figure is the site's timeline (tools/timeline_html.py),
the same drawing as the Timeline page.

The essay is kept as tools/appendix/essay.html. Given a checkout of
themetacrisis.defined, it is first taken afresh from there.

It shares the head of the diagrams pages (tools/make-diagram-pages.py), on
the canvas.

Usage (from the repository root):
  python3 tools/make-appendix-page.py [path/to/themetacrisis.defined/index.html]
"""
import os
import html
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timeline_html

SITE = 'https://maxramsahoye.github.io/themetacrisis.global/'
DEFINED = 'https://maxramsahoye.github.io/themetacrisis.defined/'
ESSAY = 'tools/appendix/essay.html'

if len(sys.argv) > 1:
    src = open(sys.argv[1], encoding='utf-8').read()
    m = re.search(r'<article class="essay" id="essay" hidden>\n(.*?)\n\s*</article>', src, re.S)
    body = m.group(1)
    # four spaces less, so that the essay starts at the margin of the file
    body = '\n'.join(l[6:] if l.startswith('      ') else l.lstrip() for l in body.split('\n'))
    open(ESSAY, 'w', encoding='utf-8').write(body.strip() + '\n')

essay = open(ESSAY, encoding='utf-8').read()

# the essay's title and subtitle head the page (as its title and
# description); its byline stays at the top of the essay
TITLE = re.search(r'<h2 class="essay-title">(.*?)</h2>', essay, re.S).group(1)
SUBTITLE = re.search(r'<p class="essay-subtitle">(.*?)</p>', essay, re.S).group(1)
# (the last word and the mark kept together)
TITLE = re.sub(r'(\S+)(<sup class="essay-mark">.*?</sup>)$', r'<span class="nowrap">\1\2</span>', TITLE)
essay = re.sub(r'\s*<h2 class="essay-title">.*?</h2>', '', essay, count=1, flags=re.S)
essay = re.sub(r'\s*<p class="essay-subtitle">.*?</p>', '', essay, count=1, flags=re.S)
# the byline goes up into the page's head, under the subtitle; the essay's own
# head, then empty, goes
BYLINE = re.search(r'<p class="essay-byline">.*?</p>', essay, re.S).group(0)
# (in the article's form: the author's name in italics)
BYLINE = ('<p class="essay-byline">By <a class="author-link" href="https://maxramsahoye.github.io/max/" target="_blank" rel="noopener"><em>Max Ramsahoye</em></a></p>')
essay = re.sub(r'\s*<header class="essay-head">.*?</header>\s*', '', essay, count=1, flags=re.S)
# the notes under the abstract: a band across the window
essay = essay.replace('<div class="essay-notes">', '<div class="essay-notes on-band">', 1)

# the contents menu (as in the article): one item for each of the essay's
# headings, and one for the diagram
TOC = []
def _id_heading(m):
    text = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    slug = re.sub(r'[^a-z0-9]+', '-', html.unescape(text).lower()).strip('-')
    TOC.append((slug, text))
    return '<h3 id="%s">%s</h3>' % (slug, m.group(1))
essay = re.sub(r'<h3>(.*?)</h3>', _id_heading, essay, flags=re.S)
TOC.append(('diagram', 'The Diagram'))
TOC_HTML = ('  <nav class="toc" aria-label="Contents">\n    <p class="toc-label">Appendix</p>\n    <ol>\n' +
            ''.join('      <li><a href="#%s">%s</a></li>\n' % x for x in TOC) + '    </ol>\n  </nav>\n')


# the closing figure: the site's timeline in place of the drawing
fig = re.search(r'<div class="figure-scroll">.*?</div>\n', essay, re.S)
essay = essay[:fig.start()] + timeline_html.render(hint=False, views=True) + '\n' + essay[fig.end():]
# the figure: its title and subtitle, then the Timeline page's description; no caption
heads = re.search(r'  <p class="figure-title">.*?</p>\n  <p class="figure-subtitle">.*?</p>\n', essay, re.S).group(0)
essay = essay.replace(heads, '', 1)
# (the title without its colon)
heads = heads.replace('of the Metacrisis:</p>', 'of the Metacrisis</p>')
TONE = ('  <button class="fig-tone" type="button" aria-label="Switch the diagram between dark and light">'
        '<svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/>'
        '<path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.5 4.5l2 2M17.5 17.5l2 2M4.5 19.5l2-2M17.5 6.5l2-2"/></svg>'
        '<svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/></svg><span class="fig-tone-label">Light</span></button>\n')
essay = essay.replace('<figure class="essay-figure">\n', '<figure class="essay-figure" data-tone="dark" data-tl-views>\n  <div class="fig-controls">' + timeline_html.switch() + TONE.strip() + '</div>\n' + heads +
                      '  <p class="figure-desc">' + timeline_html.DESC + '</p>\n', 1)
essay = re.sub(r'\s*<figcaption>.*?</figcaption>', '', essay, flags=re.S)
# links within themetacrisis.defined lead there
essay = re.sub(r'href="(?!https?:|mailto:|#)([^"]*)"', lambda m: 'href="%s%s"' % (DEFINED, m.group(1)), essay)
essay = '\n'.join(('      ' + l) if l else l for l in essay.split('\n'))

src = open('tools/make-diagram-pages.py', encoding='utf-8').read()
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S).group(1)
HEAD = HEAD.replace('<body class="no-band diagram-page" data-show="overview-main">',
                    '<body class="no-band diagram-page appendix-page desc-wide" data-show="appendix">')
HEAD = re.sub(r'\s*<!-- \?embed:.*?</script>', '', HEAD, flags=re.S)

# the essay in the article's text column: serif prose, Inter headings, quotes
# set in with a rule down the left, notes and proponents in the muted ink
CSS = '''    /* the essay in the article's text column: as wide (760px, 660px at 1180px
       and below), centred in the window, in its type sizes */
    .essay { --col: min(760px, 100vw - 48px); width: var(--col); margin: 88px 0 160px calc(50% - var(--col) / 2); font-family: var(--serif); font-size: clamp(20px, 0.485vw + 14.3px, 23px); line-height: 1.3; color: var(--canvas-ink); }
    @media (max-width: 1180px) { .essay { --col: min(660px, 100vw - 48px); font-size: 23px; } }
    @media (max-width: 960px) { .essay { font-size: 22px; } }
    @media (max-width: 600px) { .essay { font-size: 20px; margin-top: 64px; } }
    @media (min-width: 1181px) and (min-resolution: 1.25dppx) { .essay { font-size: clamp(19px, 0.485vw + 13.3px, 22px); } }
    .essay p { margin: 15px 0; text-wrap: pretty; }
    .essay a { color: inherit; font-weight: 600; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
    .essay a:hover { color: var(--link-blue); }
    .essay-head { margin: 0 0 28px; }
    .page-title .nowrap { white-space: nowrap; }
    .appendix-page .page-title { text-wrap: balance; }
    /* the contents menu, as in the article: fixed at the middle left, shown
       once the notes' band is passed, fading after 1.5 seconds and back while
       the pointer is in the column left of the text; light over a band or a
       dark figure */
    .toc { position: fixed; top: 50%; transform: translateY(-50%); left: 40px; z-index: 45; width: clamp(180px, 50vw - 460px, 280px);
      opacity: 0; visibility: hidden; transition: opacity 0.5s ease, visibility 0s linear 0.5s; }
    body.toc-open .toc { opacity: 1; visibility: visible; transition: opacity 0.3s ease, visibility 0s; }
    @media (max-width: 1279px) { .toc { display: none; } }
    .toc-label { margin: 0 0 14px; font: 500 16px/1.3 Inter, sans-serif; letter-spacing: -0.01em; color: var(--ink); }
    .toc ol { list-style: none; margin: 0; padding: 0; counter-reset: toc; }
    .toc li { counter-increment: toc; margin-bottom: 7px; font: 14px/1.35 Inter, sans-serif; }
    .toc li::before { content: counter(toc) '. '; color: var(--link-blue); }
    .toc a { color: var(--ink); text-decoration: none; border-bottom: 1px solid transparent; }
    .toc a:hover { border-bottom-color: currentColor; }
    .toc li.is-here a { border-bottom-color: currentColor; }
    .toc :is(.toc-label, li).toc-on-band, .toc li.toc-on-band::before, .toc li.toc-on-band a { color: var(--inverse-ink, #fbf6ec); transition: color 0.2s ease; }
    .toc :is(.toc-label, li).toc-on-dark, .toc li.toc-on-dark::before, .toc li.toc-on-dark a { color: #fff; transition: color 0.2s ease; }
    .toc :is(.toc-label, li).toc-on-light, .toc li.toc-on-light::before, .toc li.toc-on-light a { color: #000; transition: color 0.2s ease; }
    @media (min-width: 1181px) and (min-resolution: 1.25dppx) { .toc-label { font-size: 22px; } .toc li { font-size: 17px; } }
    /* no grey text on this page: the muted colour is the ink, in the page and
       in the figure (the menu and the figure's controls keep it, to show what
       is not chosen) */
    body.appendix-page { --muted-ui: var(--muted); }
    .appendix-page .page-main { --muted: var(--ink); }
    .appendix-page .essay-figure { --muted: var(--canvas-ink); }
    .appendix-page .fig-controls, .appendix-page .tl-switch { --muted: var(--muted-ui); }
    /* (the title in one face: its Metacrisis in the title's own font, not the serif italic) */
    .appendix-page .page-title :is(i, em) { font-family: inherit; font-style: normal; font-weight: inherit; letter-spacing: inherit; font-size: inherit; }
    /* the title and the subtitle each on one line: like the article's title,
       running up to 240px into the right margin (and clear of the window's
       edge), the type scaled down to fit where it must */
    @media (min-width: 700px) {
      .appendix-page .diagram-head { --fit: var(--wide-col); }
      .appendix-page .page-title, .appendix-page .page-subtitle { width: max-content; max-width: none; white-space: nowrap; text-wrap: nowrap; }
      .appendix-page .page-title { font-size: min(52px, var(--fit) / 21.8); }
      .appendix-page .page-subtitle { font-size: min(20px, var(--fit) / 39); }
    }
    /* the title section in the essay's text column */
    /* (the title and subtitle on the wide column, as on the Timeline and the Genealogy) */
    .page-title i { font-family: var(--serif); font-weight: 400; font-size: 1.08em; letter-spacing: 0; }
    .page-title .essay-mark { font-size: 0.45em; vertical-align: 1.1em; line-height: 0; margin-left: 0.08em; font-weight: 500; }
    .essay-title { margin: 0; font-family: 'Inter', sans-serif; font-weight: 600; font-size: clamp(28px, 3.2vw, 38px); letter-spacing: -0.02em; line-height: 1.15; text-wrap: balance; }
    .essay-title i { font-family: var(--serif); font-weight: 400; font-size: 1.08em; letter-spacing: 0; }
    .essay-mark { font-size: 0.55em; vertical-align: 0.9em; line-height: 0; margin-left: 0.05em; }
    .essay-notes .essay-mark { font-size: 1em; vertical-align: 0; margin: 0; }
    .essay-head .essay-subtitle { margin: 14px 0 0; font-style: italic; font-size: 1.05em; line-height: 1.35; color: var(--muted); text-wrap: balance; }
    /* the subtitle as on the Timeline: Inter, grey */
    .appendix-page .page-subtitle { margin: 14px 0 0; font-family: var(--sans); font-weight: 400; font-style: normal; line-height: 1.3; color: var(--muted); }
    @media (max-width: 699.98px) { .appendix-page .page-subtitle { font-size: 19px; } }
    .appendix-page .diagram-head .essay-byline { margin: 28px 0 0; font-family: 'IBM Plex Sans', sans-serif; font-size: 17px; color: var(--muted); }
    .diagram-head .essay-byline a { color: inherit; white-space: nowrap; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; text-decoration-color: transparent; }
    .diagram-head .essay-byline a:hover { text-decoration-color: currentColor; }
    .essay-abstract { font-size: 1.04em; }
    .essay h3 { margin: 56px 0 14px; font-family: 'Inter', sans-serif; font-weight: 500; font-size: 0.9em; letter-spacing: -0.01em; line-height: 1.25; }
    .essay-notes, .essay-note, .essay-proponents { font-size: 0.8em; line-height: 1.45; color: var(--muted); }
    /* the notes: a band of the band colour across the window */
    .essay-notes { position: relative; isolation: isolate; margin: 56px 0 72px; padding: 48px 0 38px; }
    .essay-notes::before { content: ""; position: absolute; z-index: -1; top: 0; bottom: 0; left: 50%; width: 100vw; transform: translateX(-50%); background: var(--band-bg); }
    .essay .essay-notes { color: var(--canvas-ink); }
    .essay .essay-notes a { color: inherit; text-decoration-color: color-mix(in srgb, currentColor 55%, transparent); }
    .essay .essay-notes a:hover { text-decoration-color: currentColor; }
    @media (max-width: 600px) { .essay-notes { margin: 40px 0 56px; padding: 36px 0 28px; } }
    .essay-notes p { margin-bottom: 10px; }
    .essay-views { margin: 22px 0 26px; padding-left: 28px; border-left: 2px solid currentColor; }
    .essay-views .essay-proponents { margin-top: -8px; }
    .essay blockquote { margin: 28px 0; padding-left: 28px; border-left: 2px solid currentColor; }
    .essay blockquote p { margin: 0 0 12px; font-size: 0.9em; line-height: 1.4; }
    .essay blockquote p:last-child { margin-bottom: 0; }
    .essay-cite { margin-top: 10px !important; font-family: 'IBM Plex Sans', sans-serif; font-size: 0.72em !important; line-height: 1.5; opacity: 0.75; }
    .essay-cite::before { content: '\\2013\\00a0'; }
    .essay-cite a { font-weight: 400; }
    /* the diagram: a section across the window in its own theme, dark unless
       its toggle (top right) says otherwise; it runs on to the footer */
    .essay-figure { width: var(--wide-col); max-width: calc(100vw - 48px); margin: 120px 0 0; padding: 112px 0 128px; position: relative; left: 50%; transform: translateX(-50%); color: var(--canvas-ink); }
    .essay-figure::before { content: ''; position: absolute; z-index: -1; top: 0; bottom: 0; left: 50%; width: 100vw; transform: translateX(-50%); background: var(--canvas-bg); }
    .essay-figure[data-tone="dark"] { --canvas-bg: #000; --canvas-ink: #fff; --muted-ui: #8c8c8c; --muted: var(--canvas-ink); --link-blue: #ffb3bf; --track-tint: rgba(255, 255, 255, 0.15); --selection-bg: rgba(255, 138, 156, 0.35); }
    html[data-theme="dark"] .essay-figure[data-tone="light"], html[data-theme="midnight"] .essay-figure[data-tone="light"] { --canvas-bg: #fff; --canvas-ink: #000; --muted-ui: #8c8c8c; --muted: var(--canvas-ink); --link-blue: #dc143c; --track-tint: rgba(0, 0, 0, 0.08); --selection-bg: rgba(220, 20, 60, 0.18); }
    .appendix-page .essay { margin-bottom: 0; }
    .appendix-page .page-main { padding-bottom: 0; }
    .fig-controls { position: absolute; top: 36px; right: 0; display: flex; align-items: center; gap: 22px; }
    .fig-tone { display: flex; align-items: center; gap: 8px; padding: 6px 0; border: 0; background: none; color: var(--muted); font: 500 13px/1 Inter, sans-serif; cursor: pointer; transition: color 0.2s ease; }
    .fig-tone:hover, .fig-tone:focus-visible { color: var(--canvas-ink); }
    .fig-tone svg { width: 18px; height: 18px; }
    .essay-figure[data-tone="dark"] .fig-tone .icon-moon, .essay-figure[data-tone="light"] .fig-tone .icon-sun { display: none; }
    .essay-figure .figure-desc { max-width: 760px; margin: 0 0 56px; }
    .essay-figure .plain-link { font-weight: inherit; }
    .essay-figure .figure-title { margin: 0; font-family: var(--sans); font-weight: 600; letter-spacing: -0.015em; font-size: 28px; line-height: 1.3; text-align: left; text-wrap: balance; }
    .essay-figure .figure-subtitle { margin: 10px 0 20px; font-family: var(--sans); font-size: 24px; font-style: normal; color: var(--muted); text-align: left; }
    .essay-figure figcaption { max-width: 640px; margin: 56px auto 0; font-size: 19px; line-height: 1.45; color: var(--muted); text-align: center; text-wrap: balance; }
    @media (max-width: 700px) {
      .essay-figure { margin-top: 88px; padding: 88px 0 96px; }
      .fig-controls { top: 24px; left: 0; right: 0; justify-content: space-between; }
      .essay-figure .figure-title { font-size: 22px; }
      .essay-figure .figure-subtitle { font-size: 20px; margin-bottom: 16px; }
      .essay-views, .essay blockquote { padding-left: 18px; }
    }
'''

# the diagram's own theme: dark by default, kept between visits
TOC_SCRIPT = '''  <script>
    // the contents menu (as in the article): shown once the notes' band is
    // scrolled past (not over the footer), fading after 1.5 seconds, back
    // while the pointer is in the column left of the text or on the menu;
    // each line light over a band or a dark figure, dark over a light one;
    // the section in view underlined
    (function () {
      var toc = document.querySelector('.toc');
      if (!toc) return;
      var start = document.querySelector('.essay-notes'), essay = document.querySelector('.essay');
      var footer = document.querySelector('.site-footer');
      var active = false, hovering = false, timer = null;
      function setOpen(on) { document.body.classList.toggle('toc-open', on); }
      function fadeLater() { clearTimeout(timer); timer = setTimeout(function () { if (!hovering) setOpen(false); }, 1500); }
      var links = [].slice.call(toc.querySelectorAll('a'));
      var targets = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
      function paint() {
        var darkPage = /^(dark|midnight)$/.test(document.documentElement.getAttribute('data-theme') || '');
        var rect = function (b) { return b.getBoundingClientRect(); };
        var bands = [].map.call(document.querySelectorAll('.essay-notes'), rect);
        var fig = document.querySelector('.essay-figure'), fr = fig ? [rect(fig)] : [];
        var tone = fig ? fig.getAttribute('data-tone') : '';
        var darks = (tone === 'dark' && !darkPage) ? fr : [], lights = (tone === 'light' && darkPage) ? fr : [];
        toc.querySelectorAll('.toc-label, li').forEach(function (el) {
          var r = el.getBoundingClientRect(), y = r.top + Math.min(r.height, 22) / 2;
          var over = function (b) { return b.top <= y && b.bottom >= y; };
          el.classList.toggle('toc-on-band', bands.some(over));
          el.classList.toggle('toc-on-dark', darks.some(over));
          el.classList.toggle('toc-on-light', lights.some(over));
        });
        var here = -1;
        targets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top < innerHeight * 0.4) here = i; });
        links.forEach(function (a, i) { a.parentNode.classList.toggle('is-here', i === here); });
      }
      function check() {
        // (not over the diagram, which takes the full width)
        var f = document.querySelector('.essay-figure'), fr = f && f.getBoundingClientRect();
        var overFig = fr && fr.top < innerHeight * 0.75 && fr.bottom > innerHeight * 0.25;
        var now = start.getBoundingClientRect().bottom < 0 && !overFig && !(footer && footer.getBoundingClientRect().top < innerHeight);
        paint();
        if (now === active) return;
        active = now;
        if (active) { setOpen(true); fadeLater(); } else { clearTimeout(timer); setOpen(false); }
      }
      document.addEventListener('mousemove', function (e) {
        var inColumn = (e.clientX < essay.getBoundingClientRect().left && !e.target.closest('.essay-figure')) || toc.contains(e.target);
        if (inColumn === hovering) return;
        hovering = inColumn;
        if (!active) return;
        if (hovering) { clearTimeout(timer); setOpen(true); } else fadeLater();
      });
      document.addEventListener('mouseleave', function () { if (hovering && active) fadeLater(); hovering = false; });
      new MutationObserver(paint).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
      document.addEventListener('click', function (e) { if (e.target.closest('.fig-tone')) setTimeout(paint, 0); });
      addEventListener('scroll', check, { passive: true });
      addEventListener('resize', check);
      check();
    })();
  </script>
'''

TONE_SCRIPT = '''  <script>
    (function () {
      var fig = document.querySelector('.essay-figure'), btn = fig && fig.querySelector('.fig-tone');
      if (!btn) return;
      var label = btn.querySelector('.fig-tone-label');
      function set(t) {
        fig.setAttribute('data-tone', t);
        label.textContent = t === 'dark' ? 'Light' : 'Dark';
        btn.setAttribute('aria-pressed', t === 'light' ? 'true' : 'false');
      }
      var saved = null;
      try { saved = localStorage.getItem('tmc.diagramTone'); } catch (e) {}
      set(saved === 'light' ? 'light' : 'dark');
      btn.addEventListener('click', function () {
        var t = fig.getAttribute('data-tone') === 'dark' ? 'light' : 'dark';
        set(t);
        try { localStorage.setItem('tmc.diagramTone', t); } catch (e) {}
      });
    })();
  </script>'''

FOOT = '''  </main>
  <a class="site-title" href="{b}">The<br>Metacrisis</a>
  <script src="{b}assets/site.js?v=dg5" data-base="{b}"></script>
  <script src="{b}assets/tools.js?v=nav20" data-hide-until=".diagram-top"></script>
</body>
</html>
'''

b = '../'
page = (HEAD.format(b=b, title='Appendix — The Metacrisis', site=SITE, url=SITE + 'appendix/',
                    desc='What is the Metacrisis and What Should it Be? Using conceptual engineering to arrive at a clearer definition of the metacrisis.',
                    back='../', back_label='Back to the article') +
        '    <div class="diagram-top wide-top">\n'
        '    <div class="diagram-head">\n'
        '    <h1 class="page-title"><a class="heading-link title-top" href="#">' + TITLE + '</a></h1>\n'
        '    <p class="page-subtitle">' + SUBTITLE + '</p>\n'
        '    </div>\n'
        '    </div>\n\n'
        '    <article class="essay" id="essay">\n' + essay.rstrip() + '\n    </article>\n' +
        timeline_html.SCRIPT + '\n' + TONE_SCRIPT + '\n' + TOC_HTML + TOC_SCRIPT + FOOT.format(b=b))
page = page.replace('<figure class="essay-figure" data-tone', '<figure class="essay-figure" id="diagram" data-tone', 1)
page = page.replace('  <style>\n', '  <style>\n' + CSS, 1)
page = page.replace('  <style>\n', '  <link rel="stylesheet" href="../assets/timeline.css?v=tl27">\n  <style>\n', 1)
os.makedirs('appendix', exist_ok=True)
open('appendix/index.html', 'w', encoding='utf-8').write(page)
print('Wrote appendix/index.html')
