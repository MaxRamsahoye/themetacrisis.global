"""The timeline of the metacrisis, from protocrisis to hypercrisis, drawn in
the style of the site's diagrams: cards on hairlines, the periods as tall
cards beside the stages, small-capital column heads, and a selected card in
the accent. Used by the Timeline page (make-timeline-page.py) and the
Appendix (make-appendix-page.py), with assets/timeline.css.

The content follows the figure that closes the essay of
themetacrisis.defined (kept for reference as tools/timeline/diagram.svg).
"""
from html import escape

# top (latest) to bottom (earliest)
STAGES = [
    ('S3', '(Artificial) Intelligence Revolution', '2025+', ['AI-Exterminism']),
    ('S2', 'The Great Acceleration', '1950', ['Twin Nuclei Problem (Nuclear, Bio tech)', 'World War I &amp; II']),
    ('S1', 'Technological Modernity', '1800', ['Industrial Revolution', 'Age of Enlightenment']),
    ('S.0', 'Proto-Globalisation', '1500', ['Peace of Westphalia', 'East India Company']),
    ('', 'Classical Antiquity &amp; The Axial Age', '', ['Ancient Philosophy: Western, Eastern',
                                                       'World-Religions: Buddhism, Confucianism, Judaism, Christianity, Islam']),
    ('', 'Urban Revolution', '', ['Ancient Civilisations: Egypt, India, China']),
    ('', 'Neolithic (Agricultural) Revolution', '&minus;12,000', []),
]

# (name, first row, last row, small line)
PERIODS = [
    ('Hypercrisis', 1, 4, 'Late stage', '1500 &ndash; 2025+'),
    ('Protocrisis', 5, 7, 'Early stage', '&minus;12,000 &ndash; 1500'),
]

AXIS = 'Military-Economic Adaptationism &amp; Cultural Evolution'


def render(hint=True):
    n = len(STAGES)
    out = ['<div class="tl" data-tl>']
    if hint:
        out.append('  <p class="dg-hint tl-hint">Select a period or a stage; select it again to remove it.</p>')
    out.append('  <div class="tl-grid" style="--tl-rows:%d">' % n)
    out.append('    <p class="tl-head tl-head-period" aria-hidden="true">Period</p>')
    out.append('    <p class="tl-head tl-head-date" aria-hidden="true">Date</p>')
    out.append('    <p class="tl-head tl-head-stage" aria-hidden="true">Stage</p>')
    out.append('    <button class="tl-card tl-period tl-meta" type="button" aria-pressed="false" data-rows="1-%d" style="--r0:2;--r1:%d">'
               '<span class="tl-name">Metacrisis</span><small class="tl-span">&minus;12,000 &ndash; 2025+</small></button>' % (n, n + 2))
    for name, a, b, stage, span in PERIODS:
        out.append('    <button class="tl-card tl-period tl-%s" type="button" aria-pressed="false" data-rows="%d-%d" style="--r0:%d;--r1:%d">'
                   '<span class="tl-name">%s</span><small>%s</small><small class="tl-span">%s</small></button>'
                   % (name.lower(), a, b, a + 1, b + 2, name, stage, span))
    out.append('    <div class="tl-axis" aria-hidden="true" style="--r0:2;--r1:%d"></div>' % (n + 2))
    for i, (num, title, date, notes) in enumerate(STAGES, 1):
        r = i + 1
        out.append('    <p class="tl-date" style="--r:%d">%s</p>' % (r, date))
        out.append('    <span class="tl-dot" aria-hidden="true" style="--r:%d"></span>' % r)
        card = ['<button class="tl-card tl-stage" type="button" aria-pressed="false" data-row="%d" style="--r:%d">' % (i, r)]
        eb = ''.join('<span class="%s">%s</span>' % (c, x) for c, x in (('tl-num', num), ('tl-edate', date)) if x)
        if eb:
            card.append('<small class="tl-eyebrow%s">%s</small>' % ('' if num else ' tl-only-date', eb))
        card.append('<span class="tl-title">%s</span>' % title)
        if notes:
            card.append('<span class="tl-notes">' + ''.join('<span>%s</span>' % x for x in notes) + '</span>')
        card.append('</button>')
        out.append('    ' + ''.join(card))
    out.append('    <div class="tl-arrow" aria-hidden="true" style="--r0:2;--r1:%d"><span>%s</span></div>' % (n + 2, AXIS))
    out.append('  </div>')
    out.append('  <p class="tl-axis-note">&uarr; %s</p>' % AXIS)
    out.append('</div>')
    return '\n'.join(out)


SCRIPT = '''<script>
  // the timeline: a period selects its stages; a stage selects itself and
  // its periods; selecting the same card again clears it
  document.querySelectorAll('[data-tl]').forEach(function (tl) {
    var cards = [].slice.call(tl.querySelectorAll('.tl-card'));
    function range(c) { var r = (c.getAttribute('data-rows') || '').split('-'); return [+r[0], +r[1]]; }
    function clear() { cards.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); c.classList.remove('is-near'); }); tl.classList.remove('has-sel'); }
    cards.forEach(function (card) {
      card.addEventListener('click', function () {
        var was = card.getAttribute('aria-pressed') === 'true';
        clear();
        if (was) return;
        tl.classList.add('has-sel');
        card.setAttribute('aria-pressed', 'true');
        if (card.classList.contains('tl-period')) {
          var r = range(card);
          cards.forEach(function (c) { var k = +c.getAttribute('data-row'); if (k >= r[0] && k <= r[1]) c.classList.add('is-near'); });
        } else {
          var k = +card.getAttribute('data-row');
          cards.forEach(function (c) { if (c.classList.contains('tl-period')) { var r = range(c); if (k >= r[0] && k <= r[1]) c.classList.add('is-near'); } });
        }
      });
    });
  });
</script>'''
