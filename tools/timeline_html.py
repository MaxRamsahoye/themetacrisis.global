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
    'metacrisis': [
        'The macrohistorical civilisational process of the metacrisis, from the Neolithic Revolution to the (Artificial) Intelligence Revolution. Read this way, the metacrisis is not an event, or the crisis of a single era, but one process unfolding across some twelve thousand years of civilisation, in two stages.',
        'Where to place its emergence is a major point of contention. On the civilisational view, its root causes were put down when the darker angels of human nature met the new conditions of the Holocene, and the early proto-state-market complexes set a developmental process in motion. On the modernist view, it is a product of modernity, set in motion by the period and thought of the Enlightenment.',
        'The timeline integrates the two. In an early stage, the <em>protocrisis</em>, its drivers and causes develop across macrohistorical time; in a late stage, the <em>hypercrisis</em>, they are amplified into the global, critical and terminal crisis of the present. The civilisational view can incorporate the modernist view in this way, though the modernist view cannot reach back to include the civilisational.',
    ],
    'hypercrisis': [
        'The late stage of the metacrisis, from proto-globalisation to the present. It is the stage the modernist view describes, and takes for the whole: the five centuries in which a globalised, market-based civilisation, and the modern paradigm behind it, come to dominate the world.',
        'It emphasises amplification and consequences, distinct to the contemporary period: the global, critical and terminal nature of the metacrisis. What in the protocrisis was local and recurring &ndash; the rise and fall of particular states &ndash; becomes, in a connected world, a single crisis for civilisation as a whole.',
        'Its mark is the rise of an advanced, technological, globalised civilisation: its planetary-scale interference with the biosphere, as in climate change, and the first civilisation-terminating technology, nuclear weapons. Its stages run from the first world system, through industrial modernity and the Great Acceleration, to the development of artificial intelligence.',
    ],
    'protocrisis': [
        'The early stage of the metacrisis, from the Neolithic Revolution to around 1500. It is the stage the civilisational view describes, and puts at the root: more than eleven thousand years in which the drivers of the metacrisis develop, long before they could threaten civilisation as a whole.',
        'It emphasises drivers and causes, continuous across time: the evolutionary, developmental and recurring nature of the metacrisis. Its crises are local and regional rather than global &ndash; the rise and collapse of states and empires, again and again &ndash; but each turn leaves the competitive pattern more entrenched, and its means more powerful.',
        'Its roots lie in the economic and evolutionary constraints of the early proto-state-market complexes. Selection worked at more than one level: within groups, those most adept at status competition were favoured; among groups, those most effective at conquest &ndash; what Luke Kemp calls multi-level selection.',
    ],
    'drive': [
        'Military-economic adaptationism: civilisations under sustained competitive pressure selectively favour institutions, technologies and strategies optimised for military and economic dominance, regardless of their broader costs to wellbeing or sustainability. A society that declines the race risks being outcompeted, conquered or absorbed by one that does not.',
        'Cultural-psychological adaptationism: the same selection pressure operates on minds and cultures, favouring dispositions &ndash; tribalism, status-seeking, short-termism &ndash; that succeed at competition even when they degrade long-run collective welfare. Societies come to have myths and ideologies that valorise growth and conquest.',
        'It runs beneath both stages, as the arrow beside the timeline shows. On the civilisational view, the races it sets going, for status, security and competitive advantage, are the main drivers of the metacrisis today; what changes from the protocrisis to the hypercrisis is the scale and power with which they are run.',
    ],
    's1': [
        'The present stage, and the one to come: the development of (artificial) intelligence. It follows the Information Revolution, which the civilisational view counts, with the Industrial Revolution, among the later exacerbations of the metacrisis; now intelligence itself becomes something that can be engineered and scaled.',
        'With it comes the possibility of AI-Exterminism: the end of humanity at the hands of the technology it has built. On Kemp&rsquo;s account, AI and killer robots are among the branches into which the old competitive traps have grown, alongside nuclear weapons, climate change and the infringement of planetary boundaries.',
        'Like nuclear weapons before it, it is developed in a race between rival companies and states, each unwilling to fall behind: the same race, run with the most powerful technology yet. In Kemp&rsquo;s words, it is &lsquo;difficult to see how this thousand-year-old process is going to end well&rsquo;.',
    ],
    's2': [
        'From the mid-twentieth century, the Great Acceleration: the sharp and simultaneous rise, from around 1950, in population, energy use, production and consumption, and in their impact on the Earth system &ndash; on the climate, the oceans and the diversity of life.',
        'It follows the two world wars and the beginning of the Atomic Age in 1945, and lives in the shadow of the twin nuclei problem: the splitting of the atom&rsquo;s nucleus and the editing of the cell&rsquo;s, in nuclear and bio technology. These are the first technologies able to end civilisation.',
        'If the metacrisis is taken to be an effect of its root causes, rather than to include them, this is among the likeliest places for it to begin, with the Atomic Age just before it and the Industrial Revolution further back. Here a civilisation&rsquo;s power to alter the Earth system, and to destroy itself, first becomes undeniable.',
    ],
    's3': [
        'From the nineteenth century, the Industrial Revolution, on the thought of the Age of Enlightenment, sets technological civilisation on its modern course. Fossil fuels, machines and factories transform production, and with it the scale of human power over nature.',
        'For the modernist view, this is where the metacrisis begins. A cultural paradigm rooted in empiricism, reductionism and rationalism comes to dominate a globalised, market-based civilisation, and the systems, institutions and ways of life built on its principles reproduce the metacrisis.',
        'For the civilisational view, it exacerbates a process begun long before, with the Neolithic Revolution: the same competitive drivers, now running on industrial power. With the later Information Revolution, it is one of the turns at which the process gathers pace.',
    ],
    's4': [
        'From around 1500, the beginnings of a world system. European voyages connect the continents, and trade, conquest and colonisation begin to bind together societies that had developed apart, while the scientific revolution, and later the Enlightenment, take shape in Europe.',
        'Its markers are the Peace of Westphalia, in 1648, which set out the order of sovereign states, and chartered trading empires such as the East India Company, which joined commerce to military power. Expansion had its ideology too: on Kemp&rsquo;s account, the civilising mission of European colonisers is one of the myths with which dominance hierarchies justify universal expansion.',
        'It is the threshold between the two stages. For the civilisational view, competition between states and companies now begins to span the globe; for the modernist view, the paradigm of the four centuries since the Enlightenment &ndash; empiricism, reductionism, rationalism &ndash; begins to form. Here the two views, and the two stages, meet.',
    ],
    's5': [
        'The age of the ancient philosophies, Western and Eastern, and of the world-religions: Buddhism, Confucianism, Judaism, Christianity and Islam. From around the middle of the first millennium BCE, in Greece, India, China and the Near East, traditions of thought and ethics took shape that still underlie much of the world&rsquo;s culture.',
        'It is also an age of great empires &ndash; Persian, Hellenistic, Roman, Mauryan and Han &ndash; larger and more organised than any before them. Thought and power are bound together: on Kemp&rsquo;s account, dominance hierarchies come to have ideologies that justify universal expansion, and faith and philosophy could serve conquest as readily as they questioned it.',
        'For the modernist view, which takes worldviews and ideas to be the root layer of the crisis, this is a formative age: the source of the traditions that modernity would inherit, and break from. Within the protocrisis, it is the age in which competition and expansion acquire ideas to match them, carried on in the name of a universal good.',
    ],
    's6': [
        'The first cities and states: the ancient civilisations of Egypt, India and China, with Mesopotamia before them. Writing, monumental building, bureaucracies and standing armies appear, and with them kings, priests and the first great inequalities.',
        'For the civilisational view, these early proto-state-market complexes are where the cause of the metacrisis lies: in their economic and evolutionary constraints, and the developmental process they set in motion. Lootable resources such as grain could be taxed, stored and seized, and power gathered around those who controlled them.',
        'In Kemp&rsquo;s terms, the first &lsquo;Goliaths&rsquo; emerge: communities more effective at conquest outcompete their neighbours and grow, and fall into competitive &lsquo;Goliath traps&rsquo; &ndash; arms races, races to the bottom and status races. These were rackets as much as races: rival groups extracting from the same populations would trade, and band together when necessary, as in the Late Bronze Age.',
    ],
    's7': [
        'Around twelve thousand years ago, at the start of the Holocene, the transition from nomadic hunter-gatherer tribes to settled agricultural civilisations. Farming makes a surplus possible, and with it larger populations, property and lasting hierarchy.',
        'Here the civilisational view locates the origin of the metacrisis: the darker angels of human nature &ndash; status competition, power corrupting, the dark triad and the authoritarian impulse &ndash; meet the new environmental conditions of the Holocene, such as lootable resources.',
        'The deep Anthropocene view places the origin earlier still: in the human capacity for tool-making and iterative improvement, which outpaced the natural equilibrium between predator and prey. On that view, the agricultural revolution is not the beginning but, in Daniel Schmachtenberger&rsquo;s words, &lsquo;a major step function&rsquo;.',
    ],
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
