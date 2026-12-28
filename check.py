"""Numerical tests of single steps of PROOF.md. They support the proof and do not replace it.
Most tests have a control that must be rejected; Lemma 7 (c), Lemmas 2 and 3 and estimate (3) are not tested. Needs numpy and scipy. Exit status 1 if a test fails."""
import heapq, math, signal, sys, time
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
signal.alarm(1500)
T0 = time.time(); BAD = []

def need(ok, text):
    print(('ok    ' if ok else 'FAIL  ') + text, flush=True)
    if not ok: BAD.append(text)

# ---------------------------------------------------------------- Lemma 1
# The sup over r(.) of the integral is the integral over theta of sup_r G(x, r e^{i theta}) / log(1/r).
C0 = 6*math.pi + 64*math.pi + 24*math.pi*math.log(2) + 4*math.pi**2 + 4*math.sqrt(2)*math.pi**2

def lemma1(x, power=1):
    d = 1 - x                       # grids in s = 1 - r: both ends, and refined near the singular point r = x
    s = np.concatenate([np.logspace(-9, math.log10(.5), 700), 1 - np.logspace(-6, math.log10(.5), 200),
                        d*(1 + np.linspace(-.9, .9, 361)), d*(1 + np.logspace(-9, -1, 60)), d*(1 - np.logspace(-9, -1, 60)),
                        1 - x*(1 + np.linspace(-.9, .9, 361)), 1 - x*(1 + np.logspace(-9, -1, 60)), 1 - x*(1 - np.logspace(-9, -1, 60))])
    s = np.unique(s[(s > 0) & (s < 1)])
    th = np.logspace(-10, math.log10(math.pi), 1200); r = 1 - s; L = -np.log1p(-s); sup = np.empty_like(th)
    for i, t in enumerate(th):
        q = (d - s)**2 + 4*x*r*math.sin(t/2)**2
        sup[i] = np.max(.5*np.log1p((d*(2 - d))*(s*(2 - s))/q) / L**power)
    return 2*float(np.sum((sup[1:] + sup[:-1])/2*np.diff(th)))

v = [lemma1(x) for x in (0, 1e-5, 1e-3, .01, .1, .3, .499, .5, .7, .9, .99, .999, 1 - 1e-4, 1 - 1e-6)]
need(max(v) <= C0, f'Lemma 1: largest integral found {max(v):.1f}, proved bound C_0 = {C0:.1f}')
w = [lemma1(10.0**-k, 0) for k in range(1, 6)]
need(all(b - a > 10 for a, b in zip(w, w[1:])), 'control: without the denominator the integrals grow like 2 pi log(1/x) as x -> 0: ' + ', '.join(f'{a:.0f}' for a in w))

# ---------------------------------------------------------------- counting argument of Lemma 4
# Weights Y on a binary tree with sum of squares 1; for each p >= 0 the measure of
# {sum along a branch > sqrt(p+1) + 1} is at most 2^-p.
rng = np.random.default_rng(1)

def tree(kind, M):
    Y = [np.zeros(2**m) for m in range(M)]
    for m in range(M):
        if kind == 'tower': Y[m][0] = 1
        elif kind == 'level': Y[m][:] = m == M//2
        elif kind == 'half': Y[m][:max(1, 2**m >> (m//2))] = 2**(-m/8)
        else: Y[m] = rng.pareto(1.2, 2**m)*(rng.random(2**m) < .3)
    n = math.sqrt(sum((y**2).sum() for y in Y)) or 1.
    return [y/n for y in Y]

def branch(Y): return sum(np.repeat(y, 2**(len(Y) - 1 - m)) for m, y in enumerate(Y))
def violations(level, trees): return sum((branch(Y) > level(p)).mean() > 2.0**-p for Y in trees for p in range(len(Y)))
trees = [tree(k, M) for M in (4, 9, 14) for k in ('tower', 'level', 'half')] + [tree('random', 12) for _ in range(200)]
need(violations(lambda p: math.sqrt(p + 1) + 1, trees) == 0, f'Lemma 4, counting argument: {len(trees)} weight systems, no violation')
b = violations(lambda p: math.sqrt(p + 1)/2, trees)
need(b > 0, f'control: with sqrt(p+1)/2 in place of sqrt(p+1)+1 there are {b} violations')

# ---------------------------------------------------------------- tools: Dirichlet problem and shortest path on a grid
def solve(n, i, j, w, fixed):       # edges i-j with conductances w; fixed: node -> value
    A = sp.coo_matrix((np.concatenate([w, w]), (np.concatenate([i, j]), np.concatenate([j, i]))), shape=(n, n)).tocsr()
    D = np.asarray(A.sum(1)).ravel(); f = np.array(list(fixed)); val = np.array([fixed[k] for k in fixed], float)
    free = np.setdiff1d(np.arange(n), f)
    u = np.zeros(n); u[f] = val
    u[free] = sla.spsolve((sp.diags(D[free]) - A[free][:, free]).tocsc(), A[free][:, f] @ val)
    return u

def shortest(nb, start, goal, ok):
    dist = {start: 0.}; h = [(0., start)]
    while h:
        d, a = heapq.heappop(h)
        if d > dist[a]: continue
        if goal(a): return d
        for c, l in nb(a):
            if ok(c) and d + l < dist.get(c, 1e18): dist[c] = d + l; heapq.heappush(h, (d + l, c))
    return math.inf

NEAR = [(p, q) for p in (-1, 0, 1) for q in (-1, 0, 1) if p or q]

# ---------------------------------------------------------------- Theorem 2 on slit squares and rectangles
def slit(N, c, L=None):
    """Slit square of Proposition 9 with grid step 1/(N c), or the rectangle L x 1 without slits (N = 1).
    Returns eps = u(a) and the length of the shortest grid path from a to the right side with u >= eps/2."""
    m = N*c; W = m*(L or 1); I = np.arange((W + 1)*(m + 1)).reshape(W + 1, m + 1)
    fixed = {}
    for k in np.concatenate([I[:, 0], I[:, m], I[0]]): fixed[int(k)] = 0.
    if not L:
        for k in range(1, N):
            for s in (I[k*c, :m - c + 1] if k % 2 else I[k*c, c:]): fixed[int(s)] = 0.
    for k in I[W, 1:m]: fixed[int(k)] = 1.
    i = np.concatenate([I[:-1].ravel(), I[:, :-1].ravel()]); j = np.concatenate([I[1:].ravel(), I[:, 1:].ravel()])
    u = solve(I.size, i, j, np.ones(len(i)), fixed)
    a = int(I[m//2 if L else c//2, m//2]); eps = u[a]
    def nb(k):
        x, y = divmod(k, m + 1)
        return [((x + p)*(m + 1) + y + q, math.hypot(p, q)/m) for p, q in NEAR if 0 <= x + p <= W and 0 <= y + q <= m]
    return eps, shortest(nb, a, lambda k: k//(m + 1) == W, lambda k: u[k] >= eps/2)

rows = []
for N in range(3, 11):
    e, l = slit(N, 12 if N < 8 else 8); le = math.log(1/e); rows.append((N, le, l))
    print(f'      slit square N={N}: log(1/eps) = {le:7.2f}  length = {l:6.3f}  length/log^(1/2) = {l/le**.5:.3f}  length/log^(2/5) = {l/le**.4:.3f}  length/log = {l/le:.4f}')
need(all(le <= 12*N*N and l >= (N - 2)**2/N for N, le, l in rows), 'Proposition 9: log(1/eps) <= 12 N^2 and length >= (N-2)^2/N')
_, l = slit(1, 40, 1); need(l < 8**2/10, f'control: the square without slits is crossed with length {l:.2f} < (N-2)^2/N for N = 10')
r5 = [l/(1 + le)**.5 for _, le, l in rows]; r4 = [l/(1 + le)**.4 for _, le, l in rows]; r1 = [l/(1 + le) for _, le, l in rows]
need(max(r5) <= 1 and max(r5)/min(r5) < 1.6, f'Theorem 2, slit squares (area 1): length/(1+log(1/eps))^(1/2) stays between {min(r5):.3f} and {max(r5):.3f}')
need(all(a < b for a, b in zip(r4, r4[1:])) and all(a > b for a, b in zip(r1, r1[1:])), 'control: with the exponent 2/5 the quotient grows, with the exponent 1 it decreases')
q = []
for L in (2, 4, 8, 16):
    e, l = slit(1, 16, L); s = 1 + math.log(1/e); q.append((l/math.sqrt(L*s), l/(math.hypot(L, 1)*math.sqrt(s))))
need(all(.3 < a < .6 for a, _ in q), 'Theorem 2, rectangles L x 1, L = 2, 4, 8, 16: length/(area (1+log(1/eps)))^(1/2) = ' + ', '.join(f'{a:.3f}' for a, _ in q))
need(q[-1][1] < q[0][1]/2, 'control: with the diameter in place of the root of the area the quotient decreases: ' + ', '.join(f'{b:.3f}' for _, b in q))

# ---------------------------------------------------------------- spirals: Lemma 6 and Lemma 8
def spiral(N, c=8, gap=False, closed=False):
    """Polar grid with r = i h, h = 1/(N c), up to r = 5, and 12 c angles. The spiral is a closed staircase of nodes
    with value 0 (closed: a radial segment joins its first two turns); on r = 5 the value is 1. Returns the value at 0 and the shortest crossing from r = 2 to r = 3."""
    h = 1/(N*c); R = 5*N*c; n = 12*c; dt = 2*math.pi/n; idx = lambda i, j: 0 if i == 0 else 1 + (i - 1)*n + j % n
    E, F, W = [], [], []
    for i in range(1, R + 1):
        for j in range(n):
            E += [idx(i, j)]*2; F += [idx(i - 1, j), idx(i, j + 1)]; W += [(i - .5)*dt, 1/(i*dt)]
    S = set(); st = n//c
    for k in range(N*n + 1):
        S.add(idx(2*N*c + k//st, k))
        if k and k % st == 0: S.add(idx(2*N*c + k//st - 1, k))
    if gap: S = {s for s in S if (s - 1) % n > 3}
    if closed: S |= {idx(i, 0) for i in range(2*N*c, (2*N + 1)*c + 1)}
    u = solve(1 + R*n, np.array(E), np.array(F), np.array(W), {**{s: 0. for s in S}, **{idx(R, j): 1. for j in range(n)}})
    def nb(k):
        i, j = (k - 1)//n + 1, (k - 1) % n
        return [(idx(i + p, j + t), math.sqrt((p*h)**2 + i*(i + p)*(2*h*math.sin(t*dt/2))**2)) for p, t in NEAR if 2*N*c <= i + p <= R]
    cross = [shortest(nb, idx(2*N*c, j), lambda k: (k - 1)//n + 1 >= 3*N*c, lambda k: k not in S) for j in range(1, n, 7) if idx(2*N*c, j) not in S]
    return u[0], min(cross)

rows = []
for N in (1, 2, 3, 4):
    g, p = spiral(N); le = math.log(1/g); rows.append((N, le, p))
    print(f'      spiral N={N}: log(1/u(0)) = {le:7.2f} = {le/N**2:5.2f} N^2, shortest crossing {p:6.2f}, 4 pi (N-1) = {4*math.pi*(N - 1):.2f}')
need(all(0 < le <= 353*math.log(3)*N*N + 1 for N, le, _ in rows), 'Lemma 6: log(1/u(0)) <= C N^2')
g, _ = spiral(1, closed=True)
need(g <= math.exp(-353*math.log(3) - 1), f'control: if the first turn is closed, u(0) = {g:.1e} and the bound of Lemma 6 fails')
need(rows[3][1]/4 > 2*rows[1][1]/2, 'control: the quotient of log(1/u(0)) by N more than doubles from N = 2 to N = 4')
x = [le/N**2 for N, le, _ in rows[1:]]
need(max(x) < 2*min(x), 'the quotient by N^2 is bounded above and below for N = 2, 3, 4')
need(all(p >= 4*math.pi*(N - 1) for N, _, p in rows), 'Lemma 8: shortest crossing >= 4 pi (N-1)')
g, p = spiral(3, gap=True)
need(p < 8*math.pi, f'control: a spiral with a radial gap is crossed with length {p:.2f} < 8 pi')

# ---------------------------------------------------------------- algebra of Lemma 7, with the segment [2,3] in place of the spiral
def Phi(z):
    a = 2*z - 5; return a + np.sqrt(a - 1 + 0j)*np.sqrt(a + 1 + 0j)

def logQ(z, d, m, j=None):
    F = lambda t: Phi(t)**d + Phi(t)**-d                       # Faber polynomial of a segment
    j = j or math.ceil(math.log(8*m)); P1 = (F(z)/F(np.array(0j)))**j
    with np.errstate(divide='ignore'): return np.log(np.abs(1 - (1 - P1)**m)), j

gam = math.log(5 + math.sqrt(24)); seg = np.linspace(2, 3, 2001) + 1e-13j; circle = np.exp(2j*np.pi*np.arange(64)/64); good = True
for d in (1, 2, 3):
    for m in (1, 2, 3, 5):
        q, j = logQ(seg, d, m); good &= bool(q.max() <= -1); B = 8*j*(2*d*gam + 1)
        for t in (.5, .2, .05): good &= bool(np.abs(logQ(t*circle/B, d, m)[0]).max() <= 2*t**m*(1 + 1e-6) + 1e-9)
        good &= bool(logQ(150*circle, d, m)[0].min() >= m*j*d*math.log(2))
need(good, 'Lemma 7 (a), (b), (d) for the segment [2,3], d = 1, 2, 3 and m = 1, 2, 3, 5')
q = logQ(seg, 1, 5, 1)[0].max(); need(q > -1, f'control: with j = 1 in place of j = ceil(log 8m) the bound (a) fails for m = 5: max log|Q| = {q:.2f}')
q = logQ(5*circle, 1, 5)[0].min(); need(q < 20*math.log(2), f'control: on |z| = 5 in place of |z| = 150 the bound (d) fails for d = 1, m = 5: min log|Q| = {q:.2f}')
t = 1e-3; q = np.abs(logQ(t*circle/(8*3*(2*gam + 1)), 1, 1)[0]).max()
need(q > 2*t**2, 'control: with (B|z|)^(m+1) in place of (B|z|)^m the bound (b) fails')
print(f'{len(BAD)} failures, {time.time() - T0:.0f} s'); sys.exit(1 if BAD else 0)
