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

# the description of the drawing: on the Timeline page, under its title, and
# in the Appendix, under the figure's heading
DESC = ('A diagram of the macrohistorical civilisational process of <a class="plain-link" href="../"><em>The Metacrisis</em></a>, '
        'from the Neolithic Revolution to the (Artificial) Intelligence Revolution. It introduces the neologisms of the protocrisis and the '
        'hypercrisis to indicate the early-stage and late-stage of the metacrisis and represent a synthesis of the civilisational and modernist views.')

AXIS = 'Military-Economic Adaptationism &amp; Cultural Evolution'

# what the panel beneath says of each period and stage (after the essay of
# themetacrisis.defined, 'What is the Metacrisis and What Should it Be?')
TEXT = {
    'metacrisis': ['The macrohistorical civilisational process of the metacrisis, from the Neolithic Revolution to the '
                   '(Artificial) Intelligence Revolution. On the civilisational view, its root causes were put down when '
                   'the darker angels of human nature met the new conditions of the Holocene; on the modernist view, it '
                   'is a product of modernity, set in motion by the Enlightenment.',
                   'The timeline integrates the two: an early stage, the <em>protocrisis</em>, in which the drivers and '
                   'causes of the metacrisis develop across macrohistorical time, and a late stage, the '
                   '<em>hypercrisis</em>, in which they are amplified into the global, critical and terminal crisis of '
                   'the present.'],
    'hypercrisis': ['The late stage of the metacrisis, from proto-globalisation to the present: the period the modernist '
                    'view takes for the whole. It emphasises amplification and consequences, distinct to the '
                    'contemporary period &ndash; the global, critical and terminal nature of the metacrisis, as '
                    'advanced, technological, globalised civilisation comes to interfere with the biosphere at '
                    'planetary scale.'],
    'protocrisis': ['The early stage of the metacrisis, from the Neolithic Revolution to proto-globalisation: the period '
                    'the civilisational view puts at its root. It emphasises drivers and causes, continuous across '
                    'time &ndash; the evolutionary, developmental and recurring nature of the metacrisis, in the '
                    'economic and evolutionary constraints of the first settled, proto-state-market societies.'],
    's1': ['The present stage, and the one to come: the development of (artificial) intelligence, and with it the '
           'possibility of AI-Exterminism.'],
    's2': ['From the mid-twentieth century, the Great Acceleration of human activity and its impact on the Earth system, '
           'after the two world wars and in the shadow of the twin nuclei problem: nuclear and bio technology.'],
    's3': ['From the nineteenth century, the Industrial Revolution, on the thought of the Age of Enlightenment, sets '
           'technological civilisation on its modern course &ndash; for the modernist view, where the metacrisis begins.'],
    's4': ['From around 1500, the beginnings of a world system: the order of sovereign states of the Peace of '
           'Westphalia, and the chartered trading empires of the East India Company. The threshold between the '
           'protocrisis and the hypercrisis.'],
    's5': ['The age of the ancient philosophies, Western and Eastern, and of the world-religions: Buddhism, '
           'Confucianism, Judaism, Christianity and Islam.'],
    's6': ['The first cities and states: the ancient civilisations of Egypt, India and China.'],
    's7': ['Around twelve thousand years ago, the transition from nomadic hunter-gatherer societies to settled '
           'agricultural civilisations &ndash; where the civilisational view locates the origin of the metacrisis.'],
}


def _period_of(i):
    for name, a, b, stage, span in PERIODS:
        if a <= i <= b:
            return name
    return ''


def panel():
    """The panel beneath the timeline: one entry for each card, the
    Metacrisis's shown until a card is selected."""
    n = len(STAGES)
    out = ['  <div class="dg-panel tl-panel" aria-live="polite">']

    def entry(key, eyebrow, title, paras, heading, items, shown=False):
        h = ['    <div class="tl-entry" data-key="%s"%s>' % (key, '' if shown else ' hidden'),
             '      <p class="dg-eyebrow">%s</p>' % eyebrow,
             '      <h2>%s</h2>' % title]
        h += ['      <p>%s</p>' % x for x in paras]
        if items:
            h.append('      <p class="dg-eyebrow tl-list-head">%s</p>' % heading)
            h.append('      <ul>' + ''.join('<li>%s</li>' % x for x in items) + '</ul>')
        h.append('    </div>')
        out.extend(h)

    def stage_line(num, title, date):
        lead = ' &middot; '.join(x for x in (num, date) if x)
        return ('<strong>%s</strong>' % title) + ((' <span class="tl-li-note">%s</span>' % lead) if lead else '')

    entry('metacrisis', 'Period &middot; &minus;12,000 &ndash; 2025+', 'Metacrisis', TEXT['metacrisis'], 'Its periods',
          ['<strong>%s</strong> <span class="tl-li-note">%s &middot; %s</span>' % (nm, st, sp) for nm, a, b, st, sp in PERIODS],
          shown=True)
    for name, a, b, stage, span in PERIODS:
        entry(name.lower(), '%s &middot; %s' % (stage, span), name, TEXT[name.lower()], 'Its stages',
              [stage_line(*STAGES[i - 1][:3]) for i in range(a, b + 1)])
    for i, (num, title, date, notes) in enumerate(STAGES, 1):
        eyebrow = ' &middot; '.join(x for x in (_period_of(i), num, date) if x)
        entry('s%d' % i, eyebrow, title, TEXT['s%d' % i], 'Within it', notes)
    out.append('  </div>')
    return '\n'.join(out)


def render(hint=True, with_panel=True):
    n = len(STAGES)
    out = ['<div class="tl" data-tl>']
    if hint:
        out.append('  <p class="dg-hint tl-hint">Select a period or a stage; select it again to remove it.</p>')
    out.append('  <div class="tl-grid" style="--tl-rows:%d">' % n)
    out.append('    <p class="tl-head tl-head-period" aria-hidden="true">Period</p>')
    out.append('    <p class="tl-head tl-head-date" aria-hidden="true">Date</p>')
    out.append('    <p class="tl-head tl-head-stage" aria-hidden="true">Stage</p>')
    out.append('    <button class="tl-card tl-period tl-meta" type="button" aria-pressed="false" data-key="metacrisis" data-rows="1-%d" style="--r0:2;--r1:%d">'
               '<span class="tl-name">Metacrisis</span><small class="tl-span">&minus;12,000 &ndash; 2025+</small></button>' % (n, n + 2))
    for name, a, b, stage, span in PERIODS:
        out.append('    <button class="tl-card tl-period tl-%s" type="button" aria-pressed="false" data-key="%s" data-rows="%d-%d" style="--r0:%d;--r1:%d">'
                   '<span class="tl-name">%s</span><small>%s</small><small class="tl-span">%s</small></button>'
                   % (name.lower(), name.lower(), a, b, a + 1, b + 2, name, stage, span))
    out.append('    <div class="tl-axis" aria-hidden="true" style="--r0:2;--r1:%d"></div>' % (n + 2))
    for i, (num, title, date, notes) in enumerate(STAGES, 1):
        r = i + 1
        out.append('    <p class="tl-date" style="--r:%d">%s</p>' % (r, date))
        out.append('    <span class="tl-dot" aria-hidden="true" style="--r:%d"></span>' % r)
        card = ['<button class="tl-card tl-stage" type="button" aria-pressed="false" data-key="s%d" data-row="%d" style="--r:%d">' % (i, i, r)]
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
    if with_panel:
        out.append(panel())
    out.append('</div>')
    return '\n'.join(out)


SCRIPT = '''<script>
  // the timeline: a period selects its stages; a stage selects itself and
  // its periods; selecting the same card again clears it. The panel
  // beneath says what the selected card is
  document.querySelectorAll('[data-tl]').forEach(function (tl) {
    var cards = [].slice.call(tl.querySelectorAll('.tl-card'));
    function range(c) { var r = (c.getAttribute('data-rows') || '').split('-'); return [+r[0], +r[1]]; }
    var entries = [].slice.call(tl.querySelectorAll('.tl-entry'));
    // the panel beneath shows the selected card's entry (the Metacrisis's
    // when nothing is selected)
    function show(key) { entries.forEach(function (e) { e.hidden = e.getAttribute('data-key') !== key; }); }
    function clear() { cards.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); c.classList.remove('is-near'); }); tl.classList.remove('has-sel'); show('metacrisis'); }
    cards.forEach(function (card) {
      card.addEventListener('click', function () {
        var was = card.getAttribute('aria-pressed') === 'true';
        clear();
        if (was) return;
        tl.classList.add('has-sel');
        card.setAttribute('aria-pressed', 'true');
        show(card.getAttribute('data-key'));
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
