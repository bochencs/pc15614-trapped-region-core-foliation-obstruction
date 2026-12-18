"""Offline checks of the radial metrics, conformal change and cut arguments.

Run with python3 -I -B verify_pc15614.py. The coordinate Ricci calculation
uses exact rational second-order jets at an angular equator. The finite
graph model is only a stress test of the connectivity argument.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

I = range(4)
ZERO = Q(0)
ONE = Q(1)


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def vector(f):
    return [Q(f(i)) for i in I]


def matrix(f):
    return [[Q(f(i, j)) for j in I] for i in I]


def tensor(f):
    return [[[f(i, j, k) for k in I] for j in I] for i in I]


def quad(a, x):
    return sum(a[i][j] * x[i] * x[j] for i in I for j in I)


class Jet:
    """Value, gradient and full Hessian in one coordinate chart."""
    def __init__(self, val, grad=None, second=None):
        self.v = Q(val)
        self.d = grad if grad is not None else vector(lambda i: 0)
        self.dd = second if second is not None else matrix(lambda i, j: 0)

    def __mul__(self, other):
        b = other if isinstance(other, Jet) else Jet(other)
        return Jet(self.v * b.v,
                   vector(lambda i: self.d[i]*b.v + self.v*b.d[i]),
                   matrix(lambda i, j: self.dd[i][j]*b.v
                          + self.d[i]*b.d[j] + self.d[j]*b.d[i]
                          + self.v*b.dd[i][j]))

    def reciprocal(self):
        return Jet(1/self.v, vector(lambda i: -self.d[i]/self.v**2),
                   matrix(lambda i, j: 2*self.d[i]*self.d[j]/self.v**3
                          - self.dd[i][j]/self.v**2))


def inverse(g):
    z = [row[:] + vector(lambda j: int(i == j)) for i, row in enumerate(g)]
    for i in I:
        pivot = next(j for j in range(i, 4) if z[j][i])
        z[pivot], z[i] = z[i], z[pivot]
        z[i] = [x/z[i][i] for x in z[i]]
        for j in I:
            if j != i:
                z[j] = [x-z[j][i]*a for x, a in zip(z[j], z[i])]
    return [row[4:] for row in z]


def ricci(g):
    """Compute Ricci and the connection directly from metric jets."""
    inv = inverse(matrix(lambda i, j: g[i][j].v))
    # Differentiate the matrix inverse using the product rule.
    di = tensor(lambda l, i, j: -sum(
        inv[i][a]*g[a][b].d[l]*inv[b][j]
        for a in I for b in I if inv[i][a] and inv[b][j]))
    low = tensor(lambda a, b, c: (g[a][b].d[c]+g[a][c].d[b]-g[b][c].d[a])/2)
    gam = tensor(lambda a, b, c: sum(inv[a][k]*low[k][b][c] for k in I))

    def derivative(l, a, b, c):
        return sum(di[l][k][a]*low[k][b][c]
                   + inv[a][k]*(g[k][b].dd[c][l] + g[k][c].dd[b][l]
                                - g[b][c].dd[k][l])/2 for k in I)

    def entry(i, j):
        return (sum(derivative(a, a, i, j) - derivative(j, a, i, a) for a in I)
                + sum(gam[a][a][b]*gam[b][i][j] - gam[a][j][b]*gam[b][i][a]
                      for a in I for b in I))

    r = matrix(entry)
    check(r == [list(row) for row in zip(*r)], "Ricci must be symmetric")
    return r, gam, sum(inv[i][j]*r[i][j] for i in I for j in I)


def radial(r, a, f, angular_second=-2):
    """Coordinates (advanced time, radius, polar angle, azimuth)."""
    q = Jet(r, vector(lambda i: int(i == 1)))
    sine_sq = Jet(1, second=matrix(lambda i, j: angular_second if i == j == 2 else 0))
    g = [[Jet(0) for _ in I] for _ in I]
    g[0][0] = a*a*f*(-1)
    g[1][0] = g[0][1] = a
    g[2][2] = q*q
    g[3][3] = q*q*sine_sq
    return g


def curvature_stress():
    rng = Random(15614)

    def pos():
        return Q(rng.randrange(1, 10), rng.randrange(1, 9))

    def signed():
        return Q(rng.randrange(-7, 8), rng.randrange(1, 10))

    for n in range(96):
        static = n % 2 == 0
        rad, a = pos(), pos()
        f = pos() if static else (ZERO if n % 3 == 0 else signed())
        fr, frr = signed(), signed()
        ar, arr = (signed(), signed()) if static else (ZERO, ZERO)
        fv, fvr, fvv = (ZERO, ZERO, ZERO) if static else (signed(), signed(), signed())
        A = Jet(a, [ZERO, ar, ZERO, ZERO],
                matrix(lambda i, j: arr if i == j == 1 else 0))
        F = Jet(f, [fv, fr, ZERO, ZERO],
                matrix(lambda i, j: [[fvv, fvr], [fvr, frr]][i][j]
                       if i < 2 and j < 2 else 0))
        metric = radial(rad, A, F)
        ric, gam, scalar = ricci(metric)
        expected_scalar = (-frr - 3*fr*ar/a - 2*f*arr/a
                           + 2*(1-f)/rad**2 - 4*(fr+f*ar/a)/rad)
        check(scalar == expected_scalar, "radial scalar curvature")
        # A nonradial null direction plus the two radial directions.
        v, x, y = pos(), pos(), signed()
        w = rad**2*(x*x+y*y)
        directions = [[v, (a*a*f*v*v-w)/(2*a*v), x, y],
                      [ONE, a*f/2, ZERO, ZERO], [ZERO, -ONE, ZERO, ZERO]]
        u_dd = matrix(lambda i, j: signed())
        u = Jet(pos(), vector(lambda i: signed()),
                matrix(lambda i, j: u_dd[min(i, j)][max(i, j)]))
        scale = u.reciprocal()*u.reciprocal()
        new_ric, _, _ = ricci([[elem*scale for elem in row] for row in metric])
        hess = matrix(lambda i, j: u.dd[i][j] - sum(gam[k][i][j]*u.d[k] for k in I))
        for vec in directions:
            v0, radial_x, x2, x3 = vec
            w0 = rad**2*(x2**2+x3**2)
            check(quad(matrix(lambda i, j: metric[i][j].v), vec) == 0, "null direction")
            E = frr/2 + (1-f)/rad**2
            D = E + f*arr/a + (3*fr/2+f/rad)*ar/a
            expected = D*w0 + 2*ar*radial_x**2/(a*rad) - a*fv*v0**2/rad
            check(quad(ric, vec) == expected, "null contraction")
            check(quad(new_ric, vec) == expected + 2*quad(hess, vec)/u.v,
                  "conformal Ricci law")
        if n == 0:
            bad, _, _ = ricci(radial(rad, A, F, angular_second=0))
            check(quad(bad, directions[0]) != quad(ric, directions[0]),
                  "negative control must detect lost angular curvature")
    # Increasing F in advanced time violates the null inequality at F=0.
    bad, _, _ = ricci(radial(ONE, Jet(1), Jet(0, [ONE, ZERO, ZERO, ZERO])))
    check(bad[0][0] == -1, "negative flux control")
    print("PASS 96 exact four-metric jets and conformal transforms, 288 null directions")


def bounds():
    e, p, a = Q(1, 100), Q(1, 10**6), Q(1, 10**4)
    check((3*e)**3 + p*5**3/6 < Q(27, 6), "left mass bracket")
    check(p*500**3/6 > Q(64, 6) + (3*e)**3, "right mass bracket")
    check((3*e)**2 + p*501**2/6 < 1, "initial exterior")
    check(Q(13, 5)**2/6 > 1, "final trapped shell")
    check(Q(5, 4) > 1/(1-(2*e)**2), "transition coefficient")
    check(1-(2*e)**2 > Q(9, 2)*(2*e)**2, "transition drift")
    check(1-(2*a)**2-Q(2, 100) > Q(9, 10), "cap bound")
    check(1-9*(a/100)**2-Q(2, 3) > 0, "outer root bracket")
    rng = Random(12345)
    for _ in range(10000):
        r = Q(rng.randint(1, 999), 50000)
        f = 1-Q(rng.randint(0, 100), 100)*r*r
        t = Q(rng.randint(0, 100), 100)
        d = Q(rng.randrange(10000), 10)
        beta = (1-t)*r/(1-r*r)
        dbeta = (1-t)*(1+r*r)/(1-r*r)**2-d*r/(1-r*r)
        fr = -3*r + Q(rng.randrange(100), 17)
        D = 5*r*d/4 + f*(dbeta+beta*beta) + (3*fr/2+f/r)*beta
        check(D >= 0, "transition null bound")
        y, k = Q(rng.randrange(10**6), 100), Q(rng.randint(1, 10000), 10)
        check(k+y*y-2*y**3/(k+y*y) >= k-1, "convex switch")
    check(Q(5, 4)-1/(1-Q(1, 2)**2) < 0, "oversized transition control")
    print("PASS exact mass and radius bounds, 10000 rational transition and switch tests")


def connectivity():
    # Graph analogue of removal with a connected link.
    pairs = list(combinations(range(5), 2))
    tested = 0
    bad_links = 0
    for edges in range(1 << len(pairs)):
        adj = [set() for _ in range(5)]
        for i, (x, y) in enumerate(pairs):
            if edges & (1 << i):
                adj[x].add(y)
                adj[y].add(x)

        def connected(vertices):
            if not vertices:
                return True
            reached = {min(vertices)}
            while True:
                enlarged = reached | (set.union(*(adj[z] for z in reached)) & vertices)
                if enlarged == reached:
                    return reached == vertices
                reached = enlarged

        all_vertices = set(range(5))
        if not connected(all_vertices):
            continue
        for mask in range(1, 31):
            cut = {i for i in all_vertices if mask & (1 << i)}
            left = all_vertices-cut
            link = set.union(*(adj[z] for z in cut)) & left
            if connected(link):
                tested += 1
                check(connected(left), "removing cut with connected link")
            elif not connected(left):
                bad_links += 1
    check(bad_links > 0, "negative control for disconnected link")
    for assignment in product(range(2), repeat=3):
        check(len(set(assignment)) < 3, "two tails")
    check(len(set((0, 1, 2))) == 3, "three tails control")
    print(f"PASS {tested} connected-link graph cuts, {bad_links} disconnected countercontrols")
    print("PASS finite three-region separation obstruction and negative controls")


if __name__ == "__main__":
    curvature_stress()
    bounds()
    connectivity()
