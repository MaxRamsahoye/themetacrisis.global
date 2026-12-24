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
    ('', 'Neolithic (Agricultural) Revolution', '&minus;12,000', ['Nomad Hunter-Gatherer Tribes to Settled Agricultural Civilisations']),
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

AXIS = 'Military-Economic &amp; Cultural-Psychological Adaptationism'
# (the spine sets it across, on three lines)
AXIS_LINES = ('Military-Economic &amp;', 'Cultural-Psychological', 'Adaptationism')

# what the panel beneath says of each period and stage (after the essay of
# themetacrisis.defined, 'What is the Metacrisis and What Should it Be?')
TEXT = {
    'metacrisis': ['The macrohistorical civilisational process of the metacrisis, from the Neolithic Revolution to the '
                   '(Artificial) Intelligence Revolution: one process, in two stages.',
                   'On the civilisational view, its root causes were put down when the darker angels of human nature met '
                   'the new conditions of the Holocene. On the modernist view, it is a product of modernity, set in '
                   'motion by the period and thought of the Enlightenment.',
                   'The timeline integrates the two: an early stage, the <em>protocrisis</em>, in which its drivers and '
                   'causes develop across macrohistorical time, and a late stage, the <em>hypercrisis</em>, in which '
                   'they are amplified into the global, critical and terminal crisis of the present.'],
    'hypercrisis': ['The late stage of the metacrisis, from proto-globalisation to the present: the stage the modernist '
                    'view describes, and takes for the whole.',
                    'It emphasises amplification and consequences, distinct to the contemporary period &ndash; the '
                    'global, critical and terminal nature of the metacrisis.',
                    'Its mark is the rise of an advanced, technological, globalised civilisation: its planetary-scale '
                    'interference with the biosphere, and the first civilisation-terminating technology.'],
    'protocrisis': ['The early stage of the metacrisis, from the Neolithic Revolution to around 1500: the stage the '
                    'civilisational view describes, in which the drivers of the metacrisis develop.',
                    'It emphasises drivers and causes, continuous across time &ndash; the evolutionary, developmental '
                    'and recurring nature of the metacrisis.',
                    'Its roots lie in the economic and evolutionary constraints of the early proto-state-market '
                    'complexes. Those most adept at status competition and conquest were selected for, as individuals '
                    'and as groups, and societies fell into competitive traps: arms races, races to the bottom and '
                    'status races.'],
    'drive': ['Civilisations under sustained competitive pressure selectively favour institutions, technologies and '
              'strategies optimised for military and economic dominance, regardless of their broader costs to wellbeing '
              'or sustainability.',
              'The same selection pressure operates on minds and cultures, favouring dispositions &ndash; tribalism, '
              'status-seeking, short-termism &ndash; that succeed at competition even when they degrade long-run '
              'collective welfare.',
              'It runs beneath both stages. On the civilisational view, the races it sets going, for status, security '
              'and advantage, are the main drivers of the metacrisis today.'],
    's1': ['The present stage, and the one to come: the development of (artificial) intelligence.',
           'With it comes the possibility of AI-Exterminism &ndash; among the contributors to global catastrophic risk '
           'into which, on the civilisational view, the old competitive traps have now branched.',
           'It is the latest stage of the hypercrisis, in which the drivers of the metacrisis reach their most critical '
           'and terminal form.'],
    's2': ['From the mid-twentieth century, the Great Acceleration of human activity and its impact on the Earth system.',
           'It follows the two world wars and the Atomic Age, in the shadow of the twin nuclei problem: nuclear and bio '
           'technology.',
           'For some, this is where the metacrisis itself begins: with planetary-scale interference with the biosphere, '
           'and the first civilisation-terminating technology.'],
    's3': ['From the nineteenth century, the Industrial Revolution, on the thought of the Age of Enlightenment, sets '
           'technological civilisation on its modern course.',
           'For the modernist view, this is where the metacrisis begins: a cultural paradigm of empiricism, '
           'reductionism and rationalism comes to dominate a globalised, market-based civilisation.',
           'For the civilisational view, it exacerbates a process begun long before, with the Neolithic Revolution.'],
    's4': ['From around 1500, the beginnings of a world system: the order of sovereign states of the Peace of '
           'Westphalia, and the chartered trading empires of the East India Company.',
           'It is the threshold between the two stages, where the protocrisis ends and the hypercrisis begins.',
           'From here, the drivers that developed in the protocrisis begin to be amplified on a global scale.'],
    's5': ['The age of the ancient philosophies, Western and Eastern, and of the world-religions: Buddhism, '
           'Confucianism, Judaism, Christianity and Islam.',
           'A stage of the protocrisis, in which the drivers of the metacrisis continue to develop.'],
    's6': ['The first cities and states: the ancient civilisations of Egypt, India and China.',
           'For the civilisational view, these early proto-state-market complexes are where its cause lies: in their '
           'economic and evolutionary constraints, and the developmental process they set in motion.',
           'Communities more effective at conquest tended to outcompete their neighbours and grow.'],
    's7': ['Around twelve thousand years ago, the transition from nomadic hunter-gatherer societies to settled '
           'agricultural civilisations.',
           'Here the civilisational view locates the origin of the metacrisis: the darker angels of human nature '
           '&ndash; status competition, power corrupting, the authoritarian impulse &ndash; meet the new conditions of '
           'the Holocene, such as lootable resources.',
           'The deep Anthropocene view places the origin earlier still, in stone tools and fire; the agricultural '
           'revolution is, in Daniel Schmachtenberger&rsquo;s words, &lsquo;a major step function&rsquo;.'],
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

    entry('metacrisis', 'Macrohistorical process &middot; &minus;12,000 &ndash; 2025+', 'Metacrisis', TEXT['metacrisis'], 'Its periods',
          ['<strong>%s</strong> <span class="tl-li-note">%s &middot; %s</span>' % (nm, st, sp) for nm, a, b, st, sp in PERIODS],
          shown=True)
    for name, a, b, stage, span in PERIODS:
        entry(name.lower(), '%s &middot; %s' % (stage, span), name, TEXT[name.lower()], 'Its stages',
              [stage_line(*STAGES[i - 1][:3]) for i in range(a, b + 1)])
    entry('drive', 'The drive &middot; &minus;12,000 &ndash; 2025+', AXIS, TEXT['drive'], '', [])
    for i, (num, title, date, notes) in enumerate(STAGES, 1):
        eyebrow = ' &middot; '.join(x for x in (_period_of(i), num, date) if x)
        entry('s%d' % i, eyebrow, title, TEXT['s%d' % i], 'Within it', notes)
    out.append('  </div>')
    return '\n'.join(out)


# (the first is the default)
# (the cards are kept in the page, hidden, but left out of the switch)
VIEWS = [('spine', 'Vertical'), ('axis', 'Horizontal')]


def switch():
    """The switch between the views, for a page to place where it likes
    (within an element marked data-tl-views)."""
    return ('<div class="tl-switch" role="group" aria-label="View of the diagram">' +
            ''.join('<button type="button" data-tl-view="%s" aria-pressed="false">%s</button>' % v for v in VIEWS) +
            '</div>')


def _spine():
    """B: one line with a dot for each stage, the periods as brackets."""
    n = len(STAGES)
    out = ['  <div class="tl-view tlx-sp" data-view="spine">',
           '    <div class="tlx-sp-grid" style="--n:%d">' % n,
           '      <button class="tlx-sp-meta" type="button" aria-pressed="false" data-key="metacrisis" data-rows="1-%d" style="grid-row:1 / %d">'
           '<span class="tlx-sp-meta-name">Metacrisis</span><small>Macrohistorical process</small><small>&minus;12,000 &ndash; 2025+</small></button>' % (n, n + 1)]
    for name, a, b, stage, span in PERIODS:
        out.append('      <button class="tlx-sp-period tlx-%s" type="button" aria-pressed="false" data-key="%s" data-rows="%d-%d" style="grid-row:%d / %d">'
                   '<span class="tlx-name">%s</span><small>%s</small><small>%s</small></button>'
                   % (name.lower(), name.lower(), a, b, a, b + 1, name, stage, span))
    out.append('      <span class="tlx-sp-line" aria-hidden="true" style="grid-row:1 / %d"></span>' % (n + 1))
    for i, (num, title, date, notes) in enumerate(STAGES, 1):
        late = _period_of(i) == 'Hypercrisis'
        out.append('      <p class="tlx-sp-date" style="grid-row:%d">%s</p>' % (i, date))
        out.append('      <button class="tlx-sp-stage%s" type="button" aria-pressed="false" data-key="s%d" data-row="%d" style="grid-row:%d">'
                   '<span class="tlx-dot" aria-hidden="true"></span><span class="tlx-text"><span class="tlx-title">%s</span>%s</span></button>'
                   % (' is-late' if late else '', i, i, i, title,
                      ('<span class="tlx-notes">%s</span>' % ' &middot; '.join(notes)) if notes else ''))
    out.append('      <button class="tlx-sp-arrow" type="button" aria-pressed="false" data-key="drive" style="grid-row:1 / %d"><span>%s</span></button>' % (n + 1, ' '.join('<b>%s</b>' % x for x in AXIS_LINES)))
    out.append('    </div>')
    out.append('  </div>')
    return '\n'.join(out)


def _axis():
    """C: one arrow read left to right, the periods as lengths beneath it."""
    n = len(STAGES)
    # where each stage sits along the arrow, earliest first (the early
    # millennia compressed, at the break)
    at = [8, 20, 33, 53, 66, 79, 91]
    out = ['  <div class="tl-view tlx-ax-scroll" data-view="axis" hidden>',
           '    <div class="tlx-ax">',
           '      <span class="tlx-ax-line" aria-hidden="true"></span>',
           '      <span class="tlx-ax-break" aria-hidden="true">//</span>']
    for j, i in enumerate(range(n, 0, -1)):
        num, title, date, notes = STAGES[i - 1]
        late = _period_of(i) == 'Hypercrisis'
        out.append('      <button class="tlx-ax-stage %s%s" type="button" aria-pressed="false" data-key="s%d" data-row="%d" style="left:%d%%">'
                   '%s<span class="tlx-title">%s</span>%s<span class="tlx-dot" aria-hidden="true"></span></button>'
                   % ('is-far' if j % 2 else 'is-near-axis', ' is-late' if late else '', i, i, at[j],
                      ('<small class="tlx-date">%s</small>' % date) if date else '', title,
                      ('<span class="tlx-notes">%s</span>' % ' &middot; '.join(notes)) if notes else ''))
    out.append('      <button class="tlx-ax-period tlx-protocrisis" type="button" aria-pressed="false" data-key="protocrisis" data-rows="5-7" style="left:0;width:44%">'
               '<span class="tlx-name">Protocrisis</span><small>Early stage &middot; &minus;12,000 &ndash; 1500</small></button>')
    out.append('      <button class="tlx-ax-period tlx-hypercrisis" type="button" aria-pressed="false" data-key="hypercrisis" data-rows="1-4" style="left:45%;right:28px">'
               '<span class="tlx-name">Hypercrisis</span><small>Late stage &middot; 1500 &ndash; 2025+</small></button>')
    out.append('      <button class="tlx-ax-meta" type="button" aria-pressed="false" data-key="metacrisis" data-rows="1-%d">'
               '<span class="tlx-name">Metacrisis</span><small>Macrohistorical process &middot; &minus;12,000 &ndash; 2025+</small></button>' % n)
    out.append('    </div>')
    out.append('    <p class="tl-axis-note">%s &rarr;</p>' % AXIS)
    out.append('  </div>')
    return '\n'.join(out)


def render(hint=True, with_panel=True, views=False):
    n = len(STAGES)
    out = ['<div class="tl" data-tl>']
    if hint:
        out.append('  <p class="dg-hint tl-hint">Select a period or a stage; select it again to remove it.</p>')
    if views:
        out.append('  <div class="tl-view" data-view="cards" hidden>')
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
    out.append('    <button class="tl-arrow" type="button" aria-pressed="false" data-key="drive" style="--r0:2;--r1:%d"><span>%s</span></button>' % (n + 2, ' '.join('<b>%s</b>' % x for x in AXIS_LINES)))
    out.append('  </div>')
    out.append('  <p class="tl-axis-note">&uarr; %s</p>' % AXIS)
    if views:
        out.append('  </div>')
        out.append(_spine())
        out.append(_axis())
    if with_panel:
        out.append(panel())
    out.append('</div>')
    return '\n'.join(out)


SCRIPT = '''<script>
  // the timeline: a period selects its stages; a stage selects itself and
  // its periods; selecting the same one again clears it. The panel beneath
  // says what is selected. (Every view of the timeline takes part: a
  // selection made in one is there in the others.)
  document.querySelectorAll('[data-tl]').forEach(function (tl) {
    var cards = [].slice.call(tl.querySelectorAll('button[data-key]'));
    function range(c) { var r = (c.getAttribute('data-rows') || '').split('-'); return [+r[0], +r[1]]; }
    function isPeriod(c) { return c.hasAttribute('data-rows'); }
    var entries = [].slice.call(tl.querySelectorAll('.tl-entry'));
    function show(key) { entries.forEach(function (e) { e.hidden = e.getAttribute('data-key') !== key; }); }
    function clear() { cards.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); c.classList.remove('is-near'); }); tl.classList.remove('has-sel'); show('metacrisis'); }
    cards.forEach(function (card) {
      card.addEventListener('click', function () {
        var key = card.getAttribute('data-key');
        var was = card.getAttribute('aria-pressed') === 'true';
        clear();
        if (was) return;
        tl.classList.add('has-sel');
        show(key);
        var same = cards.filter(function (c) { return c.getAttribute('data-key') === key; });
        same.forEach(function (c) { c.setAttribute('aria-pressed', 'true'); });
        if (isPeriod(card)) {
          var r = range(card);
          cards.forEach(function (c) { var k = +c.getAttribute('data-row'); if (k >= r[0] && k <= r[1]) c.classList.add('is-near'); });
        } else {
          var k = +card.getAttribute('data-row');
          cards.forEach(function (c) { if (isPeriod(c)) { var r = range(c); if (k >= r[0] && k <= r[1]) c.classList.add('is-near'); } });
        }
      });
    });
    // the views (where there is more than one): the switch shows one
    var views = [].slice.call(tl.querySelectorAll('.tl-view'));
    var root = tl.closest('[data-tl-views]') || tl;
    var switches = [].slice.call(root.querySelectorAll('[data-tl-view]'));
    if (views.length > 1 && switches.length) {
      var setView = function (v) {
        views.forEach(function (x) { x.hidden = x.getAttribute('data-view') !== v; });
        switches.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-tl-view') === v ? 'true' : 'false'); });
      };
      var saved = null;
      try { saved = localStorage.getItem('tmc.timelineView'); } catch (e) {}
      // (the first in the switch unless another was chosen before)
      setView(switches.some(function (x) { return x.getAttribute('data-tl-view') === saved; }) ? saved : switches[0].getAttribute('data-tl-view'));
      switches.forEach(function (b) {
        b.addEventListener('click', function () {
          var v = b.getAttribute('data-tl-view');
          setView(v);
          try { localStorage.setItem('tmc.timelineView', v); } catch (e) {}
        });
      });
    }
  });
</script>'''
