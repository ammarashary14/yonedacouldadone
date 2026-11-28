#!/usr/bin/env python3
"""Independent cross-check of every scaled monomial used by the certified searches.

The certified scripts enclose the constants with integer interval arithmetic.  This
script recomputes them with Python's decimal module (libmpdec) and different
algorithms (Gauss-Legendre for pi, library exp/ln, a decimal Taylor series for cos,
decimal Newton iteration for Omega), forms each monomial, and reports the largest
deviation between 10^digits * monomial and the integer the certified script used.

It is a consistency check, not part of any certificate: a deviation above the stated
allowance would reveal an implementation error in one of the two computations.

usage: python3 crosscheck_decimal.py            (all tables in README.md, about one minute)

Claude, November 26, 2026 (UTC).
"""
import sys
from decimal import Decimal, getcontext
from itertools import product

import search_relations as sr
import search_more as sm            # extends sr.constant_interval
from search_e_pi import pi_fixed, e_fixed


def pi_agm(prec):
    getcontext().prec = prec + 30
    a = Decimal(1); b = Decimal(1) / Decimal(2).sqrt(); t = Decimal(1) / 4; p = Decimal(1)
    for _ in range(max(6, prec.bit_length() + 2)):
        an = (a + b) / 2
        b = (a * b).sqrt()
        t -= p * (a - an) ** 2
        a = an
        p *= 2
    return (a + b) ** 2 / (4 * t)


def dcos(x, prec):
    getcontext().prec = prec + 30
    term = Decimal(1); total = Decimal(1); j = 0
    while abs(term) > Decimal(10) ** (-(prec + 25)):
        j += 1
        term = -term * x * x / ((2 * j - 1) * (2 * j))
        total += term
    return total


def fixed_point(prec, x0, y0):
    """Newton's iteration for exp(z) = z in decimal complex arithmetic."""
    x, y = Decimal(x0), Decimal(y0)
    for _ in range(prec.bit_length() + 8):
        getcontext().prec = prec + 30
        ex = x.exp()
        cs, sn = dcos(y, prec), dsin(y, prec)
        getcontext().prec = prec + 30
        u, v = ex * cs, ex * sn
        fr, fi, dr, di = u - x, v - y, u - 1, v
        den = dr * dr + di * di
        x, y = x - (fr * dr + fi * di) / den, y - (fi * dr - fr * di) / den
    return x, y


def conjugate_cycle(prec, x0, y0):
    """Newton's iteration for the real system e^x cos y = x, e^x sin y = -y."""
    x, y = Decimal(x0), Decimal(y0)
    for _ in range(prec.bit_length() + 8):
        getcontext().prec = prec + 30
        ex = x.exp()
        cs, sn = dcos(y, prec), dsin(y, prec)
        getcontext().prec = prec + 30
        u, v = ex * cs, ex * sn
        f1, f2 = u - x, v + y
        a11, a12, a21, a22 = u - 1, -v, v, u + 1
        det = a11 * a22 - a12 * a21
        x, y = x - (f1 * a22 - f2 * a12) / det, y - (a11 * f2 - a21 * f1) / det
    return x, y


_CONSTANTS = {}


def constants(prec):
    if prec not in _CONSTANTS:
        _CONSTANTS[prec] = _constants(prec)
    return _CONSTANTS[prec]


def _constants(prec):
    pi = pi_agm(prec)
    getcontext().prec = prec + 30
    e = Decimal(1).exp()
    c = {'pi': pi, 'e': e, 'ln2': Decimal(2).ln(), 'ln3': Decimal(3).ln(), 'ln5': Decimal(5).ln(),
         'ln6': Decimal(6).ln(), 'e^e': e.exp(), 'e^(pi^2)': (pi * pi).exp(),
         'e^pi': pi.exp(), 'e^(pi*sqrt2)': (pi * Decimal(2).sqrt()).exp()}
    c['cos(ln2)'] = dcos(c['ln2'], prec)
    c['cos(ln3)'] = dcos(c['ln3'], prec)
    c['-cos(ln6)'] = -dcos(c['ln6'], prec)
    c['cos1'] = dcos(Decimal(1), prec)
    c['cos(pi^2)'] = dcos(pi * pi, prec)
    c['cos(cos(e^pi))'] = dcos(dcos(c['e^pi'], prec), prec)
    c['e^(1/pi)'] = (1 / pi).exp()
    c['cos(1/pi)'] = dcos(1 / pi, prec)
    c['cos(pi*e^pi)'] = dcos(pi * c['e^pi'], prec)
    c['cos(pi*sqrt2)'] = dcos(pi * Decimal(2).sqrt(), prec)       # eighteenth batch, November 27
    getcontext().prec = prec + 30
    c['e*e^pi'] = (1 + pi).exp()
    getcontext().prec = prec + 30
    c['log1p(e^pi)'] = (1 + c['e^pi']).ln()
    c['ln(pi)'] = pi.ln()
    c['log1p(e)'] = (1 + e).ln()
    c['ln(1/ln2)'] = (1 / c['ln2']).ln()
    c['cos(e^pi-7pi)'] = dcos(c['e^pi'] - 7 * pi, prec)
    getcontext().prec = prec + 30
    x = Decimal("0.567143290409783873")
    for _ in range(prec.bit_length() + 4):
        ex = x.exp()
        x = x - (x * ex - 1) / (ex * (x + 1))
    c['Omega'] = x
    c['cos(Omega)'] = dcos(x, prec)
    c['cos(sqrt2)'] = dcos(Decimal(2).sqrt(), prec)
    c['cos(pi-sqrt3)'] = -dcos(Decimal(3).sqrt(), prec)
    c['fp0re'], c['fp0im'] = fixed_point(prec, "0.3181315052", "1.3372357014")
    c['fp1re'], c['fp1im'] = fixed_point(prec, "2.0622777296", "7.5886311785")
    c['cc1re'], c['cc1im'] = conjugate_cycle(prec, "1.668024", "5.032447")
    c['cc2re'], c['cc2im'] = conjugate_cycle(prec, "2.439940", "11.209891")
    getcontext().prec = prec + 30
    c['cc1mod'], c['cc2mod'] = c['cc1re'].exp(), c['cc2re'].exp()
    getcontext().prec = prec + 30
    u = Decimal("1.3")
    for _ in range(prec.bit_length() + 6):                  # Newton for u - exp(exp(-u)) = 0
        w = (-u).exp(); g = w.exp()
        u = u - (u - g) / (1 + w * g)
    c['Omega2'] = u
    c['e^(-Omega2)'] = (-u).exp()
    z = Decimal("0.27")
    for _ in range(prec.bit_length() + 6):                  # Newton for z*exp(exp(z)) - 1 = 0
        w = z.exp(); g = w.exp()
        z = z - (z * g - 1) / (g * (1 + z * w))
    c['zeta'] = z
    c['e^zeta'] = z.exp()
    getcontext().prec = prec + 30
    y = 1 / c['e^pi']
    term = y; total = y; j = 0
    while abs(term) > Decimal(10) ** (-(prec + 25)):
        j += 1
        term = -term * y * y
        total += term / (2 * j + 1)
    c['2atan(e^pi)'] = pi - 2 * total
    getcontext().prec = prec + 30
    c['e^(Omega*sqrt2)'] = (x * Decimal(2).sqrt()).exp()
    c['e^(Omega^2)'] = (x * x).exp()
    c['e^cos1'] = c['cos1'].exp()
    c['e^(pi*cos1)'] = (pi * c['cos1']).exp()
    t = Decimal(2).sqrt().exp()
    c['e^sqrt2'] = t
    c['log1p(e^sqrt2)'] = (1 + t).ln()
    return c


def deviation(names, powers_list, values, digits):
    prec = digits + 140
    c = constants(prec)
    getcontext().prec = prec + 30
    worst = Decimal(0)
    for powers, v in zip(powers_list, values):
        m = Decimal(1)
        for nm, k in zip(names, powers):
            m *= c[nm] ** k
        worst = max(worst, abs(Decimal(v) - m.scaleb(digits)))
    return worst


def interval_rows():
    rows = [("e+pi", 8, 675), ("pi+ln2", 8, 675), ("e+ln2", 8, 675), ("ln2+ln3", 8, 675),
            ("e+e^e", 8, 675), ("pi+e^(pi^2)", 8, 675), ("e+pi+ln2", 4, 525),
            ("ln2+cos(ln2)", 8, 675), ("ln3+cos(ln3)", 8, 675), ("ln6+-cos(ln6)", 8, 675),
            ("Omega+e", 8, 675), ("Omega+pi", 8, 675), ("Omega+ln2", 8, 675),
            ("e+pi+e^pi", 4, 525), ("ln2+ln3+ln5", 4, 525), ("pi+e^pi+e^(pi*sqrt2)", 4, 525),
            ("e^sqrt2+log1p(e^sqrt2)", 8, 675),
            ("pi+e^pi+e+cos1", 3, 525), ("pi+e^pi+e+cos1", 4, 1050),
            ("pi+e^pi+log1p(e^pi)", 4, 525), ("pi+e^pi+cos1+log1p(e^pi)", 3, 525),
            ("pi+ln(pi)", 8, 675), ("e+log1p(e)", 8, 675), ("ln2+ln(1/ln2)", 8, 675),
            ("pi+e^pi+cos(e^pi-7pi)", 4, 525), ("pi+e^pi+cos(e^pi-7pi)+log1p(e^pi)", 3, 525),
            ("Omega+cos(Omega)", 8, 675), ("Omega+e^(Omega*sqrt2)", 8, 675), ("Omega+e^(Omega^2)", 8, 675),
            ("pi+e^pi+cos1+e^cos1", 3, 525), ("pi+e^pi+cos1+e^(pi*cos1)", 3, 525),
            ("pi+e^pi+e^sqrt2", 4, 525), ("pi+e^pi+cos(sqrt2)", 4, 525), ("pi+e^pi+cos1", 4, 525),
            ("pi+e^pi+e+e^sqrt2", 3, 525), ("pi+e^pi+e^sqrt2+cos(sqrt2)", 3, 525),
            ("pi+e^pi+log1p(e^pi)+2atan(e^pi)", 3, 525), ("e+e^e+cos1", 4, 525),
            ("Omega2+e^(-Omega2)", 8, 675), ("zeta+e^zeta", 8, 675),
            ("fp0re+fp0im", 8, 675), ("fp1re+fp1im", 8, 675), ("fp0re+fp0im+fp1re+fp1im", 3, 525),
            ("cc1re+cc1im", 8, 675), ("cc2re+cc2im", 8, 675), ("cc1re+cc1im+cc2re+cc2im", 3, 525),
            ("cc1re+cc1mod", 8, 675), ("cc2re+cc2mod", 8, 675),
            ("e^pi+cos1", 8, 675), ("e^pi+cos(sqrt2)", 8, 675), ("e^pi+cos(e^pi-7pi)", 8, 675),
            ("pi+e^pi+cc1re+cc1im", 3, 525), ("pi+e^pi+cc2re+cc2im", 3, 525), ("pi+e^pi+fp0re+fp0im", 3, 525),
            ("pi+e^pi+cc1re+cc1im+cc2re+cc2im", 2, 420),
            ("pi+e^pi+cos(pi^2)", 4, 525), ("pi+e^pi+cos(1/pi)", 4, 525), ("pi+e^pi+cos(pi*e^pi)", 4, 525),
            ("pi+e^pi+2atan(e^pi)", 5, 840),
            ("pi+e^pi+e^(pi^2)", 4, 525), ("pi+e^pi+e^(1/pi)", 4, 525),
            ("pi+cos1", 8, 675), ("pi+cos(pi^2)", 8, 675), ("pi+cos(1/pi)", 8, 675),
            ("pi+e^pi+e^(pi^2)+cos(e^pi-7pi)", 3, 525), ("pi+e^pi+e+cos(e^pi-7pi)", 3, 525),
            ("pi+e^pi+e^(1/pi)+cos(pi*e^pi)", 3, 525),
            ("pi+e^pi+e^(pi^2)+e^(1/pi)+cos(e^pi-7pi)+cos(pi*e^pi)", 2, 420),
            ("pi+e^pi+cos(e^pi-7pi)+cos(pi*e^pi)", 3, 525), ("pi+e^pi+cos(e^pi-7pi)+cos(cos(e^pi))", 3, 525),
            ("pi+cos1+cos(sqrt2)", 4, 525), ("pi+cos1+cos(pi-sqrt3)", 4, 525), ("pi+cos(sqrt2)+cos(pi-sqrt3)", 4, 525),
            ("e^pi+cos1+cos(sqrt2)", 4, 525), ("e^pi+cos1+cos(pi-sqrt3)", 4, 525),
            ("e^pi+cos(sqrt2)+cos(pi-sqrt3)", 4, 525),
            # eighteenth batch (November 27): smallest instances of the cases of Remark 2.7a
            ("e+e^pi", 8, 675), ("e^pi+e^(pi*sqrt2)", 8, 675), ("pi+e*e^pi", 8, 675),
            ("pi+cos(pi*sqrt2)", 8, 675), ("e^pi+cos(pi*sqrt2)", 8, 675)]
    ok = True
    for name, deg, digits in rows:
        names = name.split('+')
        values, error_twice = sr.monomial_column(names, deg, digits)
        powers = [p for p in product(range(deg + 1), repeat=len(names)) if sum(p) <= deg]
        worst = deviation(names, powers, values, digits)
        good = worst <= Decimal(error_twice) / 2 + Decimal('1e-20')
        ok &= good
        print(f"interval script  {name:22s} deg<={deg}: {len(values):2d} monomials, "
              f"max deviation {float(worst):.6f} (allowance {error_twice}/2)  {'OK' if good else 'MISMATCH'}")
    return ok


def original_rows():
    """The first table of README.md was produced by search_e_pi.py, which rounds
    truncated fixed-point products and allows an error of 1.5 units per monomial."""
    ok = True
    for deg, digits in [(2, 90), (3, 150), (4, 225), (5, 315), (6, 420), (8, 675), (10, 990), (4, 1500)]:
        prec = digits + 20
        P0 = pi_fixed(prec, 0); E = e_fixed(prec); one = 10 ** prec
        powers = [(a, b) for a in range(deg + 1) for b in range(deg + 1 - a)]

        def power(x, k):
            r = one
            for _ in range(k):
                r = r * x // one
            return r
        values = [(power(E, a) * power(P0, b) // one + 5 * 10 ** 19) // 10 ** 20 for a, b in powers]
        worst = deviation(['e', 'pi'], powers, values, digits)
        good = worst <= Decimal('1.5')
        ok &= good
        print(f"original script  e+pi deg<={deg:2d} digits={digits:4d}: {len(values):2d} monomials, "
              f"max deviation {float(worst):.6f} (allowance 1.5)  {'OK' if good else 'MISMATCH'}")
    return ok


def dsin(x, prec):
    getcontext().prec = prec + 30
    term = x; total = x; j = 0
    while abs(term) > Decimal(10) ** (-(prec + 25)):
        j += 1
        term = -term * x * x / ((2 * j) * (2 * j + 1))
        total += term
    return total


def branch_rows():
    """Complex monomials of search_branches.py, recomputed with decimal complex arithmetic."""
    import search_branches as sb
    ok = True
    for c, deg, digits in [(0, 6, 420), (1, 6, 420), (2, 6, 420)]:
        exps, values, error_twice = sb.monomials(c, deg, digits)
        prec = digits + 160
        pi = pi_agm(prec)
        getcontext().prec = prec + 30
        L = Decimal(2).ln()
        x = (L, c * pi)
        E = (-c * pi).exp()
        u = (E * dcos(L, prec), E * dsin(L, prec))
        getcontext().prec = prec + 30

        def cm(a, b):
            return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
        worst = Decimal(0)
        for (j, k), (p, r) in zip(exps, values):
            m = (Decimal(1), Decimal(0))
            for _ in range(j):
                m = cm(m, x)
            for _ in range(k):
                m = cm(m, u)
            worst = max(worst, abs(Decimal(p) - m[0].scaleb(digits)), abs(Decimal(r) - m[1].scaleb(digits)))
        good = worst <= Decimal(error_twice) / 2 + Decimal('1e-20')
        ok &= good
        print(f"branch script    c={c} deg<={deg}: {len(values):2d} complex monomials, "
              f"max deviation {float(worst):.6f} (allowance {error_twice}/2)  {'OK' if good else 'MISMATCH'}")
    return ok


def five_term_rows():
    """The fifteen numbers of five_term_search.py for eighteen of its shapes, recomputed in decimal."""
    import five_term_search as ft
    digits = 225
    scale = 10 ** (digits + 60)
    pi_i, q_i, one, trig, monomial, mul = ft.enclosures(scale)
    prec = digits + 140
    c = constants(prec)
    getcontext().prec = prec + 30
    pi, q, x1, x2 = c['pi'], c['e^pi'], c['e^(pi^2)'], c['e^(1/pi)']
    theta = (q, pi * q)
    b_pairs = [((1, 0), (0, 1)), ((1, 0), (1, 1)), ((1, 0), (1, -1)), ((0, 1), (1, 1)), ((0, 1), (1, -1)), ((1, 1), (1, -1))]
    a_pairs = [((1, 0), (0, 1)), ((-1, 1), (1, 1)), ((0, -1), (-1, -1))]
    worst = Decimal(0)
    for b1, b2 in b_pairs:
        for a1, a2 in a_pairs:
            shapes = [(one, Decimal(1))]
            for a, b in ((a1, b1), (a2, b2)):
                angle = b[0] * theta[0] + b[1] * theta[1]
                cs, sn = dcos(angle, prec), dsin(angle, prec)
                getcontext().prec = prec + 30
                mon = x1 ** a[0] * x2 ** a[1]
                shapes.append((mul(monomial[a], trig[b][0]), mon * cs))
                shapes.append((mul(monomial[a], trig[b][1]), mon * sn))
            for g_i, g_d in shapes:
                for m_i, m_d in ((one, Decimal(1)), (pi_i, pi), (q_i, q)):
                    lo, hi = mul(m_i, g_i)
                    rounded = (2 * 10 ** digits * lo + scale) // (2 * scale)
                    worst = max(worst, abs(Decimal(rounded) - (m_d * g_d).scaleb(digits)))
    good = worst <= Decimal('0.5') + Decimal('1e-20')
    print(f"five-term script 18 shapes, 15 numbers each: max deviation {float(worst):.6f} (allowance 1/2)  "
          f"{'OK' if good else 'MISMATCH'}")
    return good


if __name__ == '__main__':
    a = interval_rows()
    b = original_rows()
    c = branch_rows()
    d = five_term_rows()
    print("ALL CONSISTENT" if a and b and c and d else "INCONSISTENCY FOUND")
    sys.exit(0 if a and b and c and d else 1)
