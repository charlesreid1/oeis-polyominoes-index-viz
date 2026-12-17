"""Graph of the polyomino sequences: OEIS entries, formulas, references, OEIS users and Jensen's files.

Run from the repo root: python3 -I viz.py <subcommand> [--run]
Every subcommand prints what it would do; --run does it. Run them in this order:

  clone     shallow sparse clone of github.com/oeis/oeisdata (seq/ only, no LFS) into data/
  index     the OEIS index lines for polyominoes, polygons and animals, and the polyform index pages
            in POLYFORM_PAGES, written to index.tsv
  universe  the entries in the graph, written to universe.tsv, with counts by distance
            (--unlinked all keeps the index entries not linked to the seeds)
  graph     nodes and links from the entries and the records of the oeis repo (jensen/, holey/,
            a000104/), written to graph.json; --records gives the oeis repo's path
  html      index.html: page.html with vendor/d3.min.js and graph.json inlined
  diff      polyform-diff.md: universe.tsv against every page of the polyform index

The entries: the core (CORE below), the entries on the index lines and polyform index pages, and
entries outside the index that cross-reference NEAR_CORE either way with a polyform word in the
name; of those, the ones linked to the seeds through cross-references among them, and with
--unlinked all the index entries with no such link.
"""
import argparse, collections, os, re, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
OEISDATA = os.path.join(DATA, 'oeisdata')
ANUM = re.compile(r'A\d{6}')

SEEDS = ['A000105', 'A000104', 'A006724']
# the entries of GRID_TABLE and A000104's symmetry classes (CORE is set below GRID_TABLE)

INDEX_PAGES = {'Pol': 'https://oeis.org/wiki/Index_to_OEIS:_Section_Pol?action=raw',
               'Am': 'https://oeis.org/wiki/Index_to_OEIS:_Section_Am?action=raw'}
# index line labels kept, by section; a label matches when the line's label starts with it
INDEX_LABELS = {'Pol': ('polyominoes', 'polygons (', 'polyhexes', 'polyiamonds', 'polyplets'),
                'Am': ('animals',)}
# pages of the polyform index (https://oeis.org/wiki/Polyform-index) kept: five families and their themes
POLYFORM_URL = 'https://oeis.org/wiki/%s?action=raw'
POLYFORM_PAGES = ['PF-Polyomino', 'PF-Polyomino-Holeyness', 'PF-Polyomino-Convexity', 'PF-Polyomino-Tiling',
                  'PF-Polyomino-Symmetry', 'PF-Polyomino-Pseudo', 'PF-Polyiamond', 'PF-Polyiamond-Tiling',
                  'PF-Polyiamond-Symmetry', 'PF-Polyhex', 'PF-Polyhex-Convexity', 'PF-Polyhex-Tiling',
                  'PF-Polyhex-Symmetry', 'PF-Polyhex-Zero-placement', 'PF-Polycube', 'PF-Polycube-Symmetry',
                  'PF-Polyominoid']


def clone(run):
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE='1')
    if os.path.isdir(os.path.join(OEISDATA, '.git')):
        cmds = [['git', '-C', OEISDATA, 'pull', '--ff-only']]
    else:
        cmds = [['git', 'clone', '--depth', '1', '--filter=blob:none', '--sparse',
                 'https://github.com/oeis/oeisdata', OEISDATA],
                ['git', '-C', OEISDATA, 'sparse-checkout', 'set', 'seq']]
    for c in cmds:
        print(' '.join(c))
        if run:
            os.makedirs(DATA, exist_ok=True)
            subprocess.run(c, check=True, env=env)


# ---- OEIS entries ----

def seq_path(a):
    return os.path.join(OEISDATA, 'seq', a[:4], a + '.seq')


def entry(a):
    """{field letter: [line text, ...]} for one entry, or None when the entry is missing."""
    p = seq_path(a)
    if not os.path.exists(p):
        return None
    out = collections.defaultdict(list)
    for line in open(p, encoding='utf-8', errors='replace'):
        m = re.match(r'%(\w) A\d{6} ?(.*)', line.rstrip('\n'))
        if m:
            out[m.group(1)].append(m.group(2))
    return out


def xrefs(e, a):
    return set(ANUM.findall(' '.join(e.get('Y', [])))) - {a}


# ---- OEIS index ----

def polyform_page(page):
    """The raw wikitext of one polyform index page, cached in data/polyform/."""
    cache = os.path.join(DATA, 'polyform', page + '.txt')
    if not os.path.exists(cache):
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        time.sleep(2)
        req = urllib.request.Request(POLYFORM_URL % page, headers={'User-Agent': 'oeis-index-reader'})
        open(cache, 'wb').write(urllib.request.urlopen(req, timeout=60).read())
    return open(cache, encoding='utf-8').read()


def polyform_index():
    """{page: wikitext} for every page of the polyform index, found by following PF- links from its main page."""
    pages, queue = {}, ['Polyform-index']
    while queue:
        p = queue.pop(0)
        if p not in pages:
            pages[p] = polyform_page(p)
            queue += [q.strip() for q in re.findall(r'\[\[(PF-[^\]|#]+)', pages[p])]
    return pages


def index_lines():
    """(section, label, [A-numbers]) for every kept index line."""
    os.makedirs(DATA, exist_ok=True)
    out = []
    for sec, url in INDEX_PAGES.items():
        cache = os.path.join(DATA, 'index-%s.txt' % sec)
        if not os.path.exists(cache):
            req = urllib.request.Request(url, headers={'User-Agent': 'oeis-index-reader'})
            open(cache, 'wb').write(urllib.request.urlopen(req, timeout=60).read())
        for line in open(cache, encoding='utf-8'):
            t = re.sub(r'<[^>]+>', '', line).lstrip(':').strip()
            m = re.match(r'([^:]*?)\s*:+\s*(.*)', t)
            if not m:
                continue
            label = m.group(1).strip()
            if not label.lower().startswith(INDEX_LABELS[sec]):
                continue
            anums = ANUM.findall(m.group(2))
            if anums:
                label = re.sub(r'\s*\(\d+\)$', '', label)
                out.append((sec, label, anums))
    # polyform index pages: the entry that starts each line, under the page's title and section heading
    for page in POLYFORM_PAGES:
        title, heading, by = page, '', collections.OrderedDict()
        for line in polyform_page(page).splitlines():
            m = re.match(r'<font[^>]*>(.*?)</font>', line) or re.match(r'=+\s*(.*?)\s*=+\s*$', line)
            if m and line.startswith('<font'):
                title = re.sub(r'<[^>]+>', '', m.group(1)).strip()
            elif m:
                heading = m.group(1)
            m = re.match(r'(A\d{6})\b', line)
            if m:
                by.setdefault('%s, %s' % (title, heading) if heading else title, []).append(m.group(1))
        out += [('Polyform', label, anums) for label, anums in by.items()]
    return out


def index(run):
    rows = index_lines()
    path = os.path.join(HERE, 'index.tsv')
    by = collections.defaultdict(list)
    for sec, label, anums in rows:
        for a in anums:
            if (sec, label) not in by[a]:
                by[a].append((sec, label))
    print('%d index lines, %d distinct A-numbers' % (len(rows), len(by)))
    for (sec, label), n in collections.Counter((s, l) for s, l, an in rows for _ in an).items():
        print('  %-4s %-55s %d' % (sec, label, n))
    if run:
        with open(path, 'w') as f:
            f.write('anum\tindex lines\n')
            for a in sorted(by):
                f.write('%s\t%s\n' % (a, ' | '.join('%s: %s' % sl for sl in by[a])))
        print('wrote', path)


POLYFORM = re.compile(r'polyomino|polyiamond|polyhex|polyform|animal|polygon|polyplet|'
                      r'polyking|polystick|polyedge|polyabolo|polytan', re.I)
# index entries not linked to the seeds: --unlinked none, sample (these four, with no cross-references) or all
UNLINKED_SAMPLE = ['A044043', 'A057712', 'A120417', 'A121308']
UNLINKED = 'none'


def scan():
    """{A-number: (name, keywords, cross-referenced A-numbers)} over every entry, cached."""
    cache = os.path.join(DATA, 'xref.tsv')
    if not os.path.exists(cache):
        root = os.path.join(OEISDATA, 'seq')
        with open(cache + '.tmp', 'w') as f:
            for d in sorted(os.listdir(root)):
                for fn in sorted(os.listdir(os.path.join(root, d))):
                    if not fn.endswith('.seq'):
                        continue
                    a = fn[:-4]
                    e = entry(a)
                    name = (e.get('N') or [''])[0].replace('\t', ' ')
                    kw = (e.get('K') or [''])[0]
                    f.write('%s\t%s\t%s\t%s\n' % (a, name, kw, ' '.join(sorted(xrefs(e, a)))))
        os.replace(cache + '.tmp', cache)
    out = {}
    for line in open(cache, encoding='utf-8'):
        a, name, kw, xs = line.rstrip('\n').split('\t')
        out[a] = (name, kw, set(xs.split()))
    return out


def universe(run):
    db = scan()
    idx = {a for _, _, an in index_lines() for a in an}
    cand = (idx | set(CORE)) & set(db)
    dead = {a for a in cand if 'dead' in db[a][1].split(',')}
    cand -= dead
    # entries outside the index that cross-reference the core, either way, with a polyform name
    near = set()
    for a, (name, kw, xs) in db.items():
        if a in cand or 'dead' in kw.split(','):
            continue
        if (xs & set(NEAR_CORE) or any(a in db[b][2] for b in NEAR_CORE)) and POLYFORM.search(name):
            near.add(a)
    # undirected cross-reference graph over the candidates
    pool = cand | near
    adj = collections.defaultdict(set)
    for a in pool:
        for b in db[a][2] & pool:
            adj[a].add(b)
            adj[b].add(a)
    dist = {a: 0 for a in SEEDS}
    frontier = list(SEEDS)
    while frontier:
        nxt = []
        for a in frontier:
            for b in adj[a]:
                if b not in dist:
                    dist[b] = dist[a] + 1
                    nxt.append(b)
        frontier = nxt
    print('candidates: %d index entries and %d core entries (%d dead dropped), and %d entries '
          'outside the index that cross-reference the core with a polyform name'
          % (len(idx), len(CORE), len(dead), len(near)))
    c = collections.Counter(dist.values())
    for d in sorted(c):
        print('  %d cross-reference steps from the seeds: %d' % (d, c[d]))
    print('kept: %d linked to the seeds; dropped: %d index entries and %d others with no link'
          % (len(dist), len(cand - set(dist)), len(near - set(dist))))
    # index entries not linked to the seeds, which the page shows on request: those with no
    # cross-references either way, and those whose cross-references lead elsewhere
    cited = {b for _, _, xs in db.values() for b in xs}
    unlinked = sorted(cand - set(dist))
    bare = {a for a in unlinked if not db[a][2] and a not in cited}
    keep = {'none': [], 'sample': [a for a in UNLINKED_SAMPLE if a in bare], 'all': unlinked}[UNLINKED]
    print('index entries not linked to the seeds: %d, %d of them with no cross-references; kept with '
          '--unlinked %s: %d' % (len(unlinked), len(bare), UNLINKED, len(keep)))
    if run:
        path = os.path.join(HERE, 'universe.tsv')
        with open(path, 'w') as f:
            f.write('anum\tsteps\tsource\tname\n')
            for a in sorted(dist):
                src = 'core' if a in CORE else ('index' if a in idx else 'linked to the core')
                f.write('%s\t%s\t%s\t%s\n' % (a, dist[a], src, db[a][0]))
            for a in keep:
                src = 'index, no cross-references' if a in bare else 'index, not linked to the seeds'
                f.write('%s\t\t%s\t%s\n' % (a, src, db[a][0]))
        print('wrote', path)


# ---- graph ----

# the oeis repo, whose records (jensen/, holey/, a000104/) give each entry's status; set by --records
REPO = os.path.join(os.path.dirname(HERE), 'oeis')
# (counting, holes) -> squares, triangles, hexagons, cubes, cube faces; None where the OEIS has no entry.
# The first three columns are holey/holey.md section "Triangular and hexagonal grids"; the free, one-sided
# and fixed counts of every column are the table on https://oeis.org/wiki/Polyform-index; a polycube's
# holes are its cavities (A357083, A355966, A396101).
GRID_TABLE = {('free', 'any'): ('A000105', 'A000577', 'A000228', 'A038119', 'A075679'),
              ('free', 'without holes'): ('A000104', 'A070765', 'A018190', None, None),
              ('free', 'with holes'): ('A001419', 'A070764', 'A038144', 'A357083', None),
              ('one-sided', 'any'): ('A000988', 'A006534', 'A006535', 'A000162', 'A056846'),
              ('one-sided', 'with holes'): (None, None, None, 'A355966', None),
              ('fixed', 'any'): ('A001168', 'A001420', 'A001207', 'A001931', 'A075678'),
              ('fixed', 'without holes'): ('A006724', 'A341630', 'A121220', None, None),
              ('fixed', 'with holes'): ('A389193', 'A389190', 'A389191', 'A396101', None)}
GRIDS = ('square', 'triangle', 'hexagon', '3D', 'faces')
GRID_NAMES = {'square': 'squares', 'triangle': 'triangles', 'hexagon': 'hexagons', '3D': 'cubes', 'faces': 'cube faces'}
SYMMETRY = ['A056879', 'A056880', 'A056881', 'A056882', 'A056883', 'A056884', 'A357647', 'A357648']
CORE = [a for row in GRID_TABLE.values() for a in row if a] + SYMMETRY
# entries outside the index come in when they cross-reference these: the free and fixed counts of the
# first three columns, and the symmetry classes
NEAR_CORE = [a for (c, h), row in GRID_TABLE.items() if c != 'one-sided' for a in row[:3] if a] + SYMMETRY
PERSON = re.compile(r"(?<![\w/])_([A-ZÀ-ɏ][\w.'\- À-ɏ]*?[\w.])_(?!\w)")
ROLES = {'A': 'author', 'E': 'extended or edited', 'F': 'formula', 'C': 'comment',
         'e': 'example', 'p': 'program', 't': 'program', 'o': 'program', 'Y': 'cross-reference'}


def classify(a, name):
    for (counting, holes), row in GRID_TABLE.items():
        if a in row:
            return GRIDS[row.index(a)], counting, holes
    n = re.sub(r'(triangle|square array|triangular array) read by \w+|square array', '', name.lower())
    if 'polyominoid' in n:
        grid = 'faces'
    elif re.search(r'polycube|3-dimensional|three-dimensional|cubic lattice|\bcubes\b', n):
        grid = '3D'
    elif re.search(r'polyiamond|triangular polyomino|triangular cells|equilateral triangles', n) or \
            ('honeycomb' in n and 'animal' in n):
        grid = 'triangle'
    elif re.search(r'polyhex|hexagonal polyomino|hexagonal cells|hexagons|honeycomb|benzenoid', n) or \
            ('triangular lattice' in n and 'animal' in n):
        grid = 'hexagon'
    elif 'triangular lattice' in n:
        grid = 'triangle'
    elif re.search(r'polyomino|-ominoes|domino|tromino|square lattice|square cells|\d squares|'
                   r'n squares|square animals|cells of the square', n):
        grid = 'square'
    else:
        grid = 'other'
    counting = next((c for c in ('one-sided', 'fixed', 'free') if c in n), '')
    if re.search(r'without holes|no holes|holeless|hole-free|simply connected', n):
        holes = 'without holes'
    elif re.search(r'with holes|with at least one hole|holey|with \w+ holes?', n):
        holes = 'with holes'
    else:
        holes = ''
    return grid, counting, holes


def short_formula(text, host):
    """The formula without its credit and date, with a(n) as the host's A-number."""
    t = re.sub(r'\s+-\s+[^\d=()]*?,\s+[A-Z][a-z]{2} \d{1,2} \d{4}.*$', '', text).rstrip('. ')
    t = re.sub(r'\ba\(n\)', host, t)
    return re.sub(r'(A\d{6})\(n\)', r'\1', t)


def terms(e):
    return ''.join(e.get('S', []) + e.get('T', []) + e.get('U', [])).strip(',')


def bfile_line(e):
    for h in e.get('H', []):
        m = re.match(r'(.*?),?\s*<a href="/A\d{6}/b\d{6}\.txt">Table of n, a\(n\) for n = ([^<]*)</a>(.*)', h)
        if m:
            return re.sub(r'<[^>]+>', '', m.group(1)).strip(), m.group(2).strip(), \
                re.sub(r'<[^>]+>', '', m.group(3)).strip(' .')
    return None


def strip_tags(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def ref_key(text, href=''):
    """A merge key for a reference: its DOI, its arXiv id, or its normalized URL or text."""
    for s in (href, text):
        m = re.search(r'(10\.\d{4,9}/[^\s"<>,;]+)', s)
        if m:
            return 'doi:' + m.group(1).rstrip('.').lower()
    for s in (href, text):
        m = re.search(r'arxiv\.org/(?:abs|pdf)/([\w.\-/]+?)(?:v\d+)?(?:\.pdf)?(?:[?#].*)?$', s, re.I) or \
            re.search(r'arXiv:\s*([a-z\-]+(?:\.[A-Z]{2})?/\d{7}|\d{4}\.\d{4,5})', s, re.I)
        if m:
            return 'arxiv:' + m.group(1).lower()
    if href:
        u = re.sub(r'^https?://(web\.archive\.org/web/\d+(?:id_)?/)?', '', href, flags=re.I)
        u = re.sub(r'^(https?://)?(www\.)?', '', u, flags=re.I).rstrip('/')
        return 'url:' + u.lower()
    return 'text:' + re.sub(r'[^a-z0-9]+', ' ', text.lower()).strip()[:160]


def references(e):
    """[(key, label, text, url, kind)] from the entry's %D and %H lines."""
    out = []
    for d in e.get('D', []):
        t = strip_tags(d)
        if t:
            out.append((ref_key(t), t[:120], t, '', 'paper or book'))
    for h in e.get('H', []):
        for m in re.finditer(r'<a href="([^"]+)">(.*?)</a>', h):
            href, label = m.group(1), strip_tags(m.group(2))
            if re.match(r'/A\d{6}/b\d{6}\.txt$', href) or href.startswith(('/index/', '/wiki/Index')) \
                    or re.match(r'/A\d{6}$', href) or label.startswith('Index entries'):
                continue
            url = 'https://oeis.org' + href if href.startswith('/') else href
            text = strip_tags(h)
            k = ref_key(text if 'arxiv' in href.lower() or 'doi' in href.lower() else '', href)
            if href.startswith('/'):
                kind = 'OEIS file'
            elif k.startswith(('doi:', 'arxiv:')) or href.lower().endswith('.pdf'):
                kind = 'paper or book'
            else:
                kind = 'web page'
            out.append((k, label[:120], text, url, kind))
    return out


def people(lines):
    return [p for p in PERSON.findall(' '.join(lines)) if ' ' in p or '.' in p]


def tsv(path):
    rows = list(open(path, encoding='utf-8'))
    head = rows[0].rstrip('\n').split('\t')
    return [dict(zip(head, r.rstrip('\n').split('\t'))) for r in rows[1:]]


def bfile_end(path):
    last = [l.split() for l in open(path) if l.strip() and not l.startswith('#')][-1]
    return last[0]


def our_records(universe):
    """{A-number: [status lines]} from the repo's records, and the Jensen file nodes and links."""
    status = collections.defaultdict(list)
    for d, what in (('a000104', 'a000104/'), ('jensen/bfiles', 'jensen/bfiles/')):
        for fn in sorted(os.listdir(os.path.join(REPO, d))):
            m = re.match(r'b(\d{6})\.txt$', fn)
            if m:
                a = 'A' + m.group(1)
                status[a].append('our b-file to n = %s: %s%s' % (bfile_end(os.path.join(REPO, d, fn)), what, fn))
    for d in ('holey/edits', 'a000104/edits'):
        for fn in sorted(os.listdir(os.path.join(REPO, d))):
            if re.match(r'A\d{6}\.md$', fn):
                status[fn[:7]].append('edit draft: %s/%s' % (d, fn))
    for r in tsv(os.path.join(REPO, 'jensen/errors.tsv')):
        if r['entry'] in universe:
            status[r['entry']].append("error in Jensen's %s: %s (%s)" % (r['file'], r['error'], r['oeis_status']))
    ver = {r['id']: r for r in tsv(os.path.join(REPO, 'jensen/verification.tsv'))}
    urls = {}
    for line in open(os.path.join(REPO, 'jensen/manifest.tsv'), encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        urls[f[0] + '/' + f[1]] = f[2]
    files, links = [], []
    for r in tsv(os.path.join(REPO, 'jensen/ledger.tsv')):
        a = r['entry']
        if a not in universe:
            continue
        v = ver.get(r['id'], {})
        fid = 'J:' + r['id']
        files.append({'id': fid, 'type': 'file', 'label': r['id'].split('/')[-1], 'path': r['id'],
                      'url': urls.get(r['id'].split('!')[0], ''),
                      'family': r['family'], 'exact': r['exact'], 'partial': r['partial'],
                      'check': r['check'], 'script': r['script'], 'runs_to': v.get('runs to', ''),
                      'independent': v.get('independent method', ''),
                      'implementation': v.get('independent implementation', ''),
                      'second_run': v.get('second run', ''), 'differs': v.get('differs', '')})
        links.append({'source': fid, 'target': a, 'type': 'file', 'role': 'terms match: ' + r['exact']})
    return status, files, links


def our_identities(universe):
    """Formula nodes from jensen/relations.tsv whose entries are all in the universe."""
    out = []
    for i, r in enumerate(tsv(os.path.join(REPO, 'jensen/relations.tsv'))):
        anums = ANUM.findall(r['uses'])
        if anums and all(a in universe for a in anums):
            out.append({'id': 'F:ours:%d' % i, 'type': 'formula', 'label': r['check'][:60],
                        'text': r['check'], 'source': 'ours', 'script': 'jensen/relations.py',
                        'checked': ('%s compared, %s differ %s' % (r['compared'], r['differ'],
                                                                  r['first differences'])).strip(),
                        'anums': anums})
    return out


def graph(run):
    rows = tsv(os.path.join(HERE, 'universe.tsv'))
    uni = {r['anum']: r for r in rows}
    idx = collections.defaultdict(list)
    for sec, label, anums in index_lines():
        for a in anums:
            if label not in idx[a]:
                idx[a].append(label)
    nodes, links = {}, []
    refs = collections.defaultdict(lambda: {'entries': set()})
    persons = collections.defaultdict(lambda: collections.Counter())
    formulas = []
    status, files, flinks = our_records(set(uni))
    for a, r in uni.items():
        e = entry(a)
        name = (e.get('N') or [''])[0]
        grid, counting, holes = classify(a, name)
        b = bfile_line(e)
        nodes[a] = {'id': a, 'type': 'sequence', 'label': a, 'name': name, 'terms': terms(e)[:400],
                    'offset': (e.get('O') or [''])[0], 'keywords': (e.get('K') or [''])[0],
                    'author': PERSON.sub(r'\1', strip_tags(' '.join(e.get('A', [])))), 'grid': grid,
                    'counting': counting, 'holes': holes, 'source': r['source'],
                    'unlinked': r['source'] in ('index, no cross-references', 'index, not linked to the seeds'),
                    'steps': int(r['steps']) if r['steps'] else None, 'index_lines': idx.get(a, []),
                    'bfile': ('n = %s, %s %s' % (b[1], b[0], b[2])).strip() if b else '',
                    'status': status.get(a, [])}
        for b2 in sorted(xrefs(e, a) & set(uni)):
            links.append({'source': a, 'target': b2, 'type': 'xref'})
        for k, label, text, url, kind in references(e):
            ref = refs[k]
            ref['entries'].add(a)
            ref.setdefault('label', label)
            ref.setdefault('text', text)
            if url and not ref.get('url'):
                ref['url'] = url
            ref.setdefault('kind', kind)
        for f, role in ROLES.items():
            for p in people(e.get(f, [])):
                persons[p][(a, role)] += 1
        if b:
            persons[b[0]][(a, 'b-file')] += 1
        for i, f in enumerate(e.get('F', [])):
            named = [x for x in dict.fromkeys(ANUM.findall(f)) if x != a and x in uni]
            if named:
                who = people([f])
                ft = PERSON.sub(r'\1', strip_tags(f))
                formulas.append({'id': 'F:%s:%d' % (a, i), 'type': 'formula', 'label': short_formula(ft, a),
                                 'text': ft, 'source': 'OEIS', 'host': a,
                                 'who': who[-1] if who else '', 'anums': [a] + named})
    formulas += our_identities(set(uni))
    for f in formulas:
        nodes[f['id']] = f
        for x in f['anums']:
            links.append({'source': f['id'], 'target': x, 'type': 'formula',
                          'role': 'in the entry' if x == f.get('host') else 'named'})
        if f.get('who'):
            persons[f['who']][(f['id'], 'formula')] += 1
    for k, ref in refs.items():
        rid = 'R:' + k
        nodes[rid] = {'id': rid, 'type': 'reference', 'label': ref['label'], 'text': ref['text'],
                      'url': ref.get('url', ''), 'kind': ref['kind'], 'key': k}
        for a in sorted(ref['entries']):
            links.append({'source': a, 'target': rid, 'type': 'cites'})
    # OEIS users: names in _underscores_; a b-file credit counts only for a name seen that way
    users = {p for p, c in persons.items() if any(role != 'b-file' for _, role in c)}
    for p in sorted(users):
        pid = 'P:' + p
        nodes[pid] = {'id': pid, 'type': 'person', 'label': p,
                      'url': 'https://oeis.org/wiki/User:' + p.replace(' ', '_')}
        for (target, role), n in sorted(persons[p].items()):
            links.append({'source': pid, 'target': target, 'type': 'person', 'role': role, 'count': n})
    for f in files:
        nodes[f['id']] = f
    links += flinks
    for row in GRID_TABLE.values():
        for i in range(len(GRIDS)):
            for j in range(i + 1, len(GRIDS)):
                if row[i] in uni and row[j] in uni:
                    links.append({'source': row[i], 'target': row[j], 'type': 'grid',
                                  'role': '%s and %s' % (GRID_NAMES[GRIDS[i]], GRID_NAMES[GRIDS[j]])})
    missing = {x for l in links for x in (l['source'], l['target'])} - set(nodes)
    assert not missing, sorted(missing)[:10]
    by_type = collections.Counter(n['type'] for n in nodes.values())
    print('nodes:', dict(by_type), 'links:', dict(collections.Counter(l['type'] for l in links)))
    multi = sum(1 for r in refs.values() if len(r['entries']) >= 2)
    print('references cited by two or more entries: %d' % multi)
    if run:
        head = subprocess.run(['git', '-C', OEISDATA, 'log', '-1', '--format=%H %cI'],
                              capture_output=True, text=True).stdout.split()
        meta = {'oeisdata_commit': head[0] if head else '', 'oeisdata_date': head[1] if head else '',
                'seeds': SEEDS, 'core': CORE, 'symmetry': SYMMETRY, 'grids': GRIDS,
                'grid_table': [[c, h, list(row)] for (c, h), row in GRID_TABLE.items()]}
        import json
        path = os.path.join(HERE, 'graph.json')
        json.dump({'meta': meta, 'nodes': list(nodes.values()), 'links': links},
                  open(path, 'w'), ensure_ascii=False, indent=0)
        print('wrote', path)


def html(run):
    """index.html: page.html with D3 and graph.json inlined, so the page loads nothing."""
    page = open(os.path.join(HERE, 'page.html'), encoding='utf-8').read()
    d3 = open(os.path.join(HERE, 'vendor', 'd3.min.js'), encoding='utf-8').read()
    lic = open(os.path.join(HERE, 'vendor', 'LICENSE-d3.txt'), encoding='utf-8').read()
    data = open(os.path.join(HERE, 'graph.json'), encoding='utf-8').read()
    import json
    data = json.dumps(json.loads(data), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    out = page.replace('/*D3*/', '/*\n' + lic + '*/\n' + d3).replace('/*GRAPH*/', data)
    path = os.path.join(HERE, 'index.html')
    print('%s: %.1f MB' % (path, len(out.encode()) / 1e6))
    if run:
        open(path, 'w', encoding='utf-8').write(out)
        print('wrote', path)


LATTICE = re.compile(r'lattice|honeycomb|-step|Kagome', re.I)


def diff(run):
    """polyform-diff.md: the graph's entries on no page of the polyform index, and the index's dead entries."""
    pages = polyform_index()
    starts = collections.defaultdict(list)
    mentioned = set()
    for p, text in pages.items():
        for line in text.splitlines():
            mentioned.update(ANUM.findall(line))
            # an index entry starts a line or sits in a table row
            for a in ANUM.findall(line) if line.startswith('|') else re.findall(r'^\s*(A\d{6})\b', line):
                if p not in starts[a]:
                    starts[a].append(p)
    db = scan()
    uni = {r['anum']: r for r in tsv(os.path.join(HERE, 'universe.tsv'))}
    idx = {r['anum']: r['index lines'] for r in tsv(os.path.join(HERE, 'index.tsv'))}
    groups = collections.OrderedDict()
    for a in sorted(set(uni) - mentioned):
        if uni[a]['source'] == 'linked to the core':
            g = ('On neither the OEIS index nor the Polyform Index, linked to A000104, A000105 or A006724 '
                 'by cross-references')
        else:
            g = 'On the OEIS index (%s)' % '; '.join('Section %s, line "%s"' % tuple(s.split(': ', 1))
                                                     for s in idx[a].split(' | '))
            if idx[a] == 'Pol: polygons':
                g += ', on a lattice' if LATTICE.search(uni[a]['name']) else ', not on a lattice'
        groups.setdefault(g, []).append(a)
    dead = sorted(a for a in starts if 'dead' in db.get(a, ('', '', ''))[1].split(','))
    missing = sorted(a for a in starts if a not in db)
    other = sorted(a for a in set(starts) - set(uni) - set(dead) - set(missing))
    by_page = collections.Counter(p for a in other for p in starts[a])
    read = min(os.path.getmtime(os.path.join(DATA, 'polyform', p + '.txt')) for p in pages)
    when = time.strftime('%b %-d %Y', time.localtime(read))
    commit = subprocess.run(['git', '-C', OEISDATA, 'log', '-1', '--format=%h %cs'],
                            capture_output=True, text=True).stdout.split()
    out = ['# Graph entries compared with the Polyform Index', '',
           '`viz.py diff` compares the %s entries of the graph (`universe.tsv`, from oeisdata commit %s of %s) '
           'with the %s entries that start a line or sit in a table row on the %d pages of the Polyform Index '
           '(https://oeis.org/wiki/Polyform-index), read %s.'
           % (format(len(uni), ','), commit[0], commit[1], format(len(starts), ','), len(pages), when), '',
           '## Entries of the graph on no page of the Polyform Index', '']
    # the entries on neither index first, the polygons not on a lattice last
    groups = collections.OrderedDict(sorted(groups.items(), key=lambda kv: (
        not kv[0].startswith('On neither'), kv[0].endswith('not on a lattice'), 'animals' not in kv[0])))
    for g, anums in groups.items():
        out += ['%s (%d):' % (g, len(anums)), '']
        out += ['- %s %s' % (a, uni[a]['name']) for a in anums]
        out += ['']
    out += ['## Entries of the Polyform Index that are dead in the OEIS', '']
    out += ['- %s on %s: %s' % (a, ', '.join(starts[a]), db[a][0]) for a in dead] or ['- none']
    out += ['', '## A-numbers of the Polyform Index with no entry in the oeisdata commit', '']
    out += ['- %s on %s' % (a, ', '.join(starts[a])) for a in missing] or ['- none']
    out += ['', '## Live entries of the Polyform Index outside the graph', '',
            'The graph reads the pages for squares, triangles, hexagons, cubes and cube faces (%s). '
            '%d live entries of the Polyform Index are not in the graph, by page:'
            % (', '.join(POLYFORM_PAGES), len(other)), '']
    out += ['- %s: %d' % (p, n) for p, n in sorted(by_page.items())]
    text = '\n'.join(out) + '\n'
    print('%d pages, %d index entries; %d graph entries on no page; %d dead, %d missing, %d not in the graph'
          % (len(pages), len(starts), sum(map(len, groups.values())), len(dead), len(missing), len(other)))
    for g, anums in groups.items():
        print('  %-100s %d' % (g, len(anums)))
    if run:
        path = os.path.join(HERE, 'polyform-diff.md')
        open(path, 'w', encoding='utf-8').write(text)
        print('wrote', path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['clone', 'index', 'universe', 'graph', 'html', 'diff'])
    ap.add_argument('--run', action='store_true')
    ap.add_argument('--unlinked', choices=['none', 'sample', 'all'], default='none',
                    help='universe: index entries not linked to the seeds to keep')
    ap.add_argument('--records', default=None,
                    help="graph: the oeis repo's path, for its records (default: an oeis folder next to this repo)")
    a = ap.parse_args()
    global UNLINKED, REPO
    UNLINKED = a.unlinked
    if a.records:
        REPO = os.path.abspath(os.path.expanduser(a.records))
    if a.cmd == 'graph' and not os.path.exists(os.path.join(REPO, 'jensen', 'ledger.tsv')):
        sys.exit("graph needs the oeis repo's records: no jensen/ledger.tsv under %s; pass --records PATH" % REPO)
    {'clone': clone, 'index': index, 'universe': universe, 'graph': graph, 'html': html, 'diff': diff}[a.cmd](a.run)


if __name__ == '__main__':
    main()
