"""Layout and links for the web of decisions covering the whole collection.

Used by 45_afterlife.py (this file has no NN_ prefix, so the build does not run it on its own).

Every decision becomes a dot. Dots are grouped by region, then by their main issue (the first
issue IMR coded), and placed in a sunflower pattern inside each group, with the decisions that
have a story or a written summary in the middle. Groups are packed inside their region, and
regions are packed next to each other.

Every decision is linked to at least one other, and the whole web is one connected piece:
- inside a group, each decision is linked to its closest earlier neighbour (same region, same main issue);
- each group's centre is linked to the group with the same main issue in every other region that has one
  (the comparative links), or else to the group in its own region that shares the most issues;
- any island left over is joined to the main web through the pair of decisions that share the most issues.
Everything runs in roughly linear time, so the build stays quick with 12,000+ decisions.
"""
import math

GOLDEN = math.pi * (3 - math.sqrt(5))
REGION_ORDER = ["asia", "pacific", "gulf", "mideast", "africa", "intl", "europe", "americas", "latam"]


def _issues(d):
    return [x.strip() for x in (d.get("issues") or "").split(";") if x.strip()]


def _spiral_pack(items, gap):
    """items: list of (key, radius), biggest first. Returns {key: (x, y)} with no overlaps."""
    placed, pos = [], {}
    for key, r in items:
        if not placed:
            pos[key] = (0.0, 0.0)
            placed.append((0.0, 0.0, r))
            continue
        t = 0.0
        while True:
            t += 0.25
            rr = 2.2 * t
            x, y = rr * math.cos(t), rr * math.sin(t)
            if all(math.hypot(x - px, y - py) >= r + pr + gap for px, py, pr in placed):
                break
        pos[key] = (x, y)
        placed.append((x, y, r))
    return pos


def build(DEC, storied, typed_edges, spacing=4.0):
    """DEC: id -> row. storied: set of ids with a story. typed_edges: [(a, b, rel)] already chosen.
    Returns (order, xy, edges, groups) where order is a list of ids, xy maps id -> (x, y) in a
    0..1000-wide frame, edges is a list of (a, b, rel, shared_issues) and groups a list of
    (x, y, region, issue, count) for labels."""
    ids = list(DEC)
    rank = lambda i: (0 if i in storied else 1 if DEC[i]["status"] in ("S", "P") else 2, DEC[i]["country"], DEC[i]["date"])
    groups = {}
    for i in ids:
        iss = _issues(DEC[i])
        groups.setdefault((DEC[i]["region"] or "intl", iss[0] if iss else "other"), []).append(i)
    # 1. sunflower inside each group
    local, grad = {}, {}
    for g, members in groups.items():
        members.sort(key=rank)
        for k, i in enumerate(members):
            rr = spacing * math.sqrt(k + 0.5) if k else 0.0
            local[i] = (rr * math.cos(k * GOLDEN), rr * math.sin(k * GOLDEN))
        grad[g] = spacing * math.sqrt(len(members) + 0.5) + 6
    # 2. pack groups inside each region, then regions next to each other
    regions = {}
    for g in groups:
        regions.setdefault(g[0], []).append(g)
    rpos, rrad, gpos = {}, {}, {}
    for r, gs in regions.items():
        p = _spiral_pack(sorted(((g, grad[g]) for g in gs), key=lambda t: -t[1]), gap=8)
        gpos.update({g: p[g] for g in gs})
        rrad[r] = max(math.hypot(*p[g]) + grad[g] for g in gs) + 10
    order_r = sorted(regions, key=lambda r: (REGION_ORDER.index(r) if r in REGION_ORDER else 99))
    big = sorted(order_r, key=lambda r: -rrad[r])
    rp = _spiral_pack([(r, rrad[r]) for r in big], gap=40)
    xy = {}
    for g, members in groups.items():
        cx, cy = rp[g[0]][0] + gpos[g][0], rp[g[0]][1] + gpos[g][1]
        for i in members:
            xy[i] = (cx + local[i][0], cy + local[i][1])
    xs, ys = [p[0] for p in xy.values()], [p[1] for p in xy.values()]
    x0, y0, span = min(xs) - 20, min(ys) - 20, max(max(xs) - min(xs), max(ys) - min(ys)) + 40
    f = 1000.0 / span
    xy = {i: ((x - x0) * f, (y - y0) * f) for i, (x, y) in xy.items()}
    glabels = []
    for g, members in groups.items():
        cx, cy = rp[g[0]][0] + gpos[g][0], rp[g[0]][1] + gpos[g][1]
        glabels.append(((cx - x0) * f, (cy - y0) * f, g[0], g[1], len(members), grad[g] * f))

    # 3. links
    seen, edges = set(), []

    def add(a, b, rel, shared=None):
        if a == b:
            return
        key = frozenset((a, b))
        if key in seen:
            return
        seen.add(key)
        if shared is None:
            shared = sorted(set(_issues(DEC[a])) & set(_issues(DEC[b])))
        edges.append((a, b, rel, shared))

    for a, b, rel in typed_edges:
        add(a, b, rel, [] if rel != "issue" else None)
    for g, members in groups.items():
        for k in range(1, len(members)):
            cand = [k - j for j in (1, 2, 3, 5, 8, 13, 21, 34, 55, 89) if k - j >= 0]
            # nearest earlier neighbour in the sunflower
            j = min(cand, key=lambda c: (local[members[c]][0] - local[members[k]][0]) ** 2 + (local[members[c]][1] - local[members[k]][1]) ** 2)
            add(members[k], members[j], "issue")
    by_issue = {}
    for g in groups:
        by_issue.setdefault(g[1], []).append(g)
    for g, members in groups.items():
        others = [h for h in by_issue[g[1]] if h[0] != g[0]]
        if others and g[1] != "other":
            for h in others:
                add(members[0], groups[h][0], "issue")
        else:
            gi = set(i for m in members[:50] for i in _issues(DEC[m]))
            best = max((h for h in regions[g[0]] if h != g), key=lambda h: len(gi & set(i for m in groups[h][:50] for i in _issues(DEC[m]))), default=None)
            if best:
                add(members[0], groups[best][0], "issue")
    # 4. join any island
    parent = {i: i for i in ids}

    def root(n):
        while parent[n] != n:
            parent[n] = parent[parent[n]]
            n = parent[n]
        return n
    for a, b, _, _ in edges:
        parent[root(a)] = root(b)
    comps = {}
    for i in ids:
        comps.setdefault(root(i), []).append(i)
    if len(comps) > 1:
        main = max(comps.values(), key=len)
        hubs = [i for i in main if i in storied or DEC[i]["status"] in ("S", "P")] or main[:200]
        for c in comps.values():
            if c is main:
                continue
            a = c[0]
            ia = set(_issues(DEC[a]))
            b = max(hubs, key=lambda h: len(ia & set(_issues(DEC[h]))))
            add(a, b, "issue")
    order = sorted(ids, key=lambda i: rank(i), reverse=True)  # draw plain dots first, stories last
    return order, xy, edges, glabels
