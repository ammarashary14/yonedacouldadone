#!/usr/bin/env python3
"""Further certified relation searches, reusing the interval pipeline of search_relations.py.

usage: python3 search_more.py NAME DEGREE DIGITS
NAME is a '+'-joined list from the constants of search_relations.py and

  cos(ln2)  cos(ln3)  -cos(ln6)   real parts of 2^i, 3^i, 6^i (sign changed for ln 6
                                  so that every constant is positive)
  ln5 ln6
  Omega                           the real root of x*exp(x) = 1
  e^pi  e^(pi*sqrt2)
  e^sqrt2  log1p(e^sqrt2)         the pair T, log(1+T) for T = e^sqrt(2)
  cos1                            cos(1), the real part of e^i
  log1p(e^pi)                     log(1 + e^pi)
  ln(pi)  log1p(e)  ln(1/ln2)      log pi, log(1+e), -log(log 2)
  cos(e^pi-7pi)                   equal to -cos(e^pi); the argument e^pi - 7 pi lies in (1, 2)
  cos(Omega)  e^(Omega*sqrt2)  e^(Omega^2)      built on the root Omega of x*exp(x) = 1
  e^cos1  e^(pi*cos1)             real exponentials of two real elements of the circular closure
  cos(sqrt2)                      cos(sqrt 2)
  Omega2  e^(-Omega2)             the real solution of x = exp(exp(-x)), and exp(-x) for it
  zeta  e^zeta                    the positive solution of z*exp(exp(z)) = 1, and exp(z) for it
  fp0re fp0im fp1re fp1im         real and imaginary parts of the fixed points z = exp(z) with
                                  imaginary part in (0, pi/2) and in (2 pi, 2 pi + pi/2)
  2atan(e^pi)                     2*arctan(e^pi) = pi - 2*arctan(e^-pi)

Every constant is enclosed by integer endpoints at a working scale; the pipeline then
checks that each scaled monomial lies within 1/2 (or, failing that, 1) of the integer
it uses, and certifies the exclusion exactly as described in README.md.

Claude, November 25-26, 2026.
"""
import sys
from decimal import Decimal, getcontext
from math import isqrt

import search_relations as sr
from search_relations import ceil_div, arc_series, exp_interval

_base_constant_interval = sr.constant_interval


def cos_point(x, scale):
    """Enclosure of scale*cos(x/scale) for an exact scaled point 0 <= x < 3*scale."""
    if not 0 <= x < 3 * scale:
        raise ValueError("cos_point expects 0 <= x < 3")
    lo = hi = scale                      # term j = 0
    lower = upper = scale
    x2 = x * x
    s2 = scale * scale
    j = 0
    while True:
        j += 1
        d = s2 * (2 * j - 1) * (2 * j)
        lo = lo * x2 // d
        hi = ceil_div(hi * x2, d)
        if j % 2:
            lower -= hi
            upper -= lo
        else:
            lower += lo
            upper += hi
        # from here on the terms decrease: x^2 < (2j+1)(2j+2) since x < 3 and j >= 1 gives 12 > 9
        if hi <= 1:
            # alternating remainder is bounded by the next term, itself at most the current one
            return lower - 1, upper + 1


def cos_interval(arg, scale):
    """cos is decreasing on [0, 3]."""
    x_lo, x_hi = arg
    return cos_point(x_hi, scale)[0], cos_point(x_lo, scale)[1]


def omega_interval(scale):
    """Enclose the real root of x e^x = 1.  A decimal Newton iteration proposes the value;
    the bracket is then verified with the integer exponential enclosure (x e^x is increasing)."""
    prec = len(str(scale)) + 30
    getcontext().prec = prec
    x = Decimal("0.5671432904097838729999686622")
    for _ in range(prec.bit_length() + 4):
        ex = x.exp()
        x = x - (x * ex - 1) / (ex * (x + 1))
    centre = int(x.scaleb(len(str(scale)) - 1))       # scale = 10^k, k = len-1
    # The exponential enclosure at a point is a few hundred units wide at this scale,
    # so the bracket is taken much wider than that; it is still far below the target unit.
    a, b = centre - 10 ** 6, centre + 10 ** 6
    _, hi_a = exp_interval((a, a), scale)
    lo_b, _ = exp_interval((b, b), scale)
    if not (a * hi_a < scale * scale < b * lo_b):
        raise ArithmeticError("Omega bracket not verified")
    return a, b


def exp_sqrt2_interval(scale):
    r = isqrt(2 * scale * scale)                      # r <= sqrt(2)*scale < r+1
    return exp_interval((r, r + 1), scale)


def log1p_exp_sqrt2_interval(scale):
    """Enclose log(1 + e^sqrt2).  A decimal computation proposes the value; the bracket
    [a, b] is then verified with the integer exponential enclosure:
    e^a < 1 + T_lo and e^b > 1 + T_hi, with exp increasing."""
    t_lo, t_hi = exp_sqrt2_interval(scale)
    prec = len(str(scale)) + 30
    getcontext().prec = prec
    x = (1 + Decimal(2).sqrt().exp()).ln()
    centre = int(x.scaleb(len(str(scale)) - 1))       # scale = 10^k, k = len-1
    a, b = centre - 10 ** 6, centre + 10 ** 6
    _, hi_a = exp_interval((a, a), scale)
    lo_b, _ = exp_interval((b, b), scale)
    if not (hi_a < scale + t_lo and lo_b > scale + t_hi):
        raise ArithmeticError("log(1+e^sqrt2) bracket not verified")
    return a, b


def log1p_exp_pi_interval(scale):
    """Enclose log(1 + e^pi).  A decimal computation proposes the value; the bracket
    [a, b] is then verified with the integer exponential enclosure:
    e^a < 1 + T_lo and e^b > 1 + T_hi for the certified enclosure [T_lo, T_hi] of e^pi."""
    p = _base_constant_interval("pi", scale)
    t_lo, t_hi = exp_interval(p, scale)
    prec = len(str(scale)) + 30
    getcontext().prec = prec
    x = (1 + (Decimal(p[0]) / Decimal(scale)).exp()).ln()
    centre = int(x.scaleb(len(str(scale)) - 1))       # scale = 10^k, k = len-1
    a, b = centre - 10 ** 6, centre + 10 ** 6
    _, hi_a = exp_interval((a, a), scale)
    lo_b, _ = exp_interval((b, b), scale)
    if not (hi_a < scale + t_lo and lo_b > scale + t_hi):
        raise ArithmeticError("log(1+e^pi) bracket not verified")
    return a, b


def log_interval(value, scale):
    """Enclose log(v) for an enclosure value = (lo, hi) of a number v > 1 (both scaled).
    A decimal computation proposes the logarithm; the bracket [a, b] is then verified with
    the integer exponential enclosure: e^a < lo and e^b > hi."""
    lo, hi = value
    if not scale < lo <= hi:
        raise ValueError("log_interval expects a value above 1")
    prec = len(str(scale)) + 30
    getcontext().prec = prec
    x = (Decimal(lo) / Decimal(scale)).ln()
    centre = int(x.scaleb(len(str(scale)) - 1))       # scale = 10^k, k = len-1
    a, b = centre - 10 ** 6, centre + 10 ** 6
    if a < 0:
        raise ValueError("logarithm too close to 0 for this bracket")
    _, hi_a = exp_interval((a, a), scale)
    lo_b, _ = exp_interval((b, b), scale)
    if not (hi_a < lo and lo_b > hi):
        raise ArithmeticError("logarithm bracket not verified")
    return a, b


def atan_small(arg, scale):
    """Enclosure of scale*arctan(x/scale) for an enclosure arg = (lo, hi) with 0 <= lo <= hi <= scale/2.
    arctan is increasing; at each endpoint the alternating Taylor series is summed with
    directed rounding and the remainder is bounded by the last term used."""
    x_lo, x_hi = arg
    if not 0 <= x_lo <= x_hi <= scale // 2:
        raise ValueError("atan_small expects 0 <= x <= 1/2")

    def series(x):
        p_lo = p_hi = x                               # encloses x^(2j+1)/scale^(2j)
        lower = upper = 0
        j = 0
        while True:
            lo, hi = p_lo // (2 * j + 1), ceil_div(p_hi, 2 * j + 1)
            if j % 2:
                lower -= hi
                upper -= lo
            else:
                lower += lo
                upper += hi
            if hi <= 1:
                return lower - 2, upper + 2           # remainder below the last term, which is <= 1
            p_lo = p_lo * x * x // (scale * scale)
            p_hi = ceil_div(p_hi * x * x, scale * scale)
            j += 1

    return series(x_lo)[0], series(x_hi)[1]


def _exp_neg(arg, scale):
    """Enclosure of scale*exp(-x/scale) for an enclosure arg = (lo, hi) of x >= 0."""
    e_lo, _ = exp_interval((arg[0], arg[0]), scale)
    _, e_hi = exp_interval((arg[1], arg[1]), scale)
    return scale * scale // e_hi, ceil_div(scale * scale, e_lo)


def _decimal_root(function, x0, x1, scale):
    """Secant iteration in decimal arithmetic; returns the scaled root as a proposal.
    Nothing is certified here: the callers verify a bracket around the proposal."""
    prec = len(str(scale)) + 30
    getcontext().prec = prec
    a, b = Decimal(x0), Decimal(x1)
    fa, fb = function(a), function(b)
    tiny = Decimal(10) ** (-(prec - 8))
    for _ in range(200):
        if fb == fa:
            break
        a, b, fa = b, b - fb * (b - a) / (fb - fa), fb
        fb = function(b)
        if abs(b - a) < tiny:
            break
    return int(b.scaleb(len(str(scale)) - 1))


def omega2_interval(scale):
    """The real solution of x = exp(exp(-x)).  x - exp(exp(-x)) is increasing; the bracket
    proposed in decimal arithmetic is verified at both ends with integer enclosures."""
    centre = _decimal_root(lambda x: x - (-x).exp().exp(), "1.30", "1.31", scale)
    a, b = centre - 10 ** 6, centre + 10 ** 6
    lo_a, _ = exp_interval((_exp_neg((a, a), scale)[0],) * 2, scale)      # lower bound of exp(exp(-a))
    _, hi_b = exp_interval((_exp_neg((b, b), scale)[1],) * 2, scale)      # upper bound of exp(exp(-b))
    if not (a < lo_a and b > hi_b):
        raise ArithmeticError("Omega2 bracket not verified")
    return a, b


def zeta_interval(scale):
    """The positive solution of z*exp(exp(z)) = 1.  The left side is increasing for z > 0."""
    centre = _decimal_root(lambda z: z * z.exp().exp() - 1, "0.26", "0.27", scale)
    a, b = centre - 10 ** 6, centre + 10 ** 6
    _, hi_a = exp_interval((exp_interval((a, a), scale)[1],) * 2, scale)   # upper bound of exp(exp(a))
    lo_b, _ = exp_interval((exp_interval((b, b), scale)[0],) * 2, scale)   # lower bound of exp(exp(b))
    if not (a * hi_a < scale * scale < b * lo_b):
        raise ArithmeticError("zeta bracket not verified")
    return a, b


_FP_START = {0: ("0.3181315052", "1.3372357014"), 1: ("2.0622777296", "7.5886311785")}
_FP_CACHE = {}


def _dsincos(y):
    """sin and cos of a Decimal by Taylor series at the current precision (proposal only)."""
    eps = Decimal(10) ** (-(getcontext().prec - 5))
    s = c = Decimal(0)
    term = Decimal(1)
    n = 0
    while abs(term) > eps or n < 2 * abs(y):
        if n % 2 == 0:
            c += term if (n // 2) % 2 == 0 else -term
        else:
            s += term if (n // 2) % 2 == 0 else -term
        n += 1
        term = term * y / n
    return s, c


def fixed_point_interval(k, scale):
    """Enclose the fixed point z = exp(z) with imaginary part in (2 pi k, 2 pi k + pi/2).

    Proposal: Newton's iteration in decimal complex arithmetic.  Certificate, in integers:
    with z~ = (a + i b)/scale, F(z) = exp(z) - z and eps >= |F(z~)| from interval enclosures,
    F'(z~) = (z~ - 1) + F(z~) has modulus at least m = 1.39 and |F''| = |exp| is at most
    exp(Re z~ + 2 eps/m) on the disc of radius 2 eps/m.  When exp(Re z~) * eps < 0.1 the map
    z -> z - F(z)/F'(z~) sends that disc into itself and contracts it (K*beta < 1/4 in the
    usual notation), so the disc contains exactly one zero of F.  Returned boxes have
    half-width 2*eps + 1 units, which is larger than the radius."""
    if (k, scale) in _FP_CACHE:
        return _FP_CACHE[(k, scale)]
    digits = len(str(scale)) - 1
    getcontext().prec = digits + 40
    x, y = (Decimal(v) for v in _FP_START[k])
    for _ in range((digits + 40).bit_length() + 8):
        ex = x.exp()
        sn, cs = _dsincos(y)
        u, v = ex * cs, ex * sn
        fr, fi, dr, di = u - x, v - y, u - 1, v
        den = dr * dr + di * di
        x, y = x - (fr * dr + fi * di) / den, y - (fi * dr - fr * di) / den
    a, b = int(x.scaleb(digits)), int(y.scaleb(digits))
    p_lo, p_hi = _base_constant_interval("pi", scale)
    e_lo, e_hi = exp_interval((a, a), scale)
    red = (b - 2 * k * p_hi, b - 2 * k * p_lo)                  # Im z~ - 2 pi k
    sarg = ((p_lo - 2 * red[1]) // 2, ceil_div(p_hi - 2 * red[0], 2))   # pi/2 - (Im z~ - 2 pi k)
    if not (0 <= red[0] and 0 <= sarg[0]):
        raise ArithmeticError("argument outside the first quadrant")
    c_lo, c_hi = cos_interval(red, scale)
    s_lo, s_hi = cos_interval(sarg, scale)
    if not (c_lo > 0 and s_lo > 0):
        raise ArithmeticError("cosine or sine not certified positive")
    re_lo, re_hi = e_lo * c_lo // scale, ceil_div(e_hi * c_hi, scale)
    im_lo, im_hi = e_lo * s_lo // scale, ceil_div(e_hi * s_hi, scale)
    eps = max(abs(re_lo - a), abs(re_hi - a)) + max(abs(im_lo - b), abs(im_hi - b))
    # |z~ - 1| >= 1.4, eps < 1e-6 (so |F'(z~)| >= 1.39), and exp(Re z~)*eps < 0.1
    if not (25 * ((a - scale) ** 2 + b * b) >= 49 * scale * scale
            and eps * 10 ** 6 < scale and e_hi * eps * 11 < scale * scale):
        raise ArithmeticError("fixed point not certified")
    rho = 2 * eps + 1
    _FP_CACHE[(k, scale)] = ((a - rho, a + rho), (b - rho, b + rho))
    return _FP_CACHE[(k, scale)]


def constant_interval(name, scale):
    if name in ("fp0re", "fp0im", "fp1re", "fp1im"):
        return fixed_point_interval(int(name[2]), scale)[name.endswith("im")]
    if name == "Omega2":
        return omega2_interval(scale)
    if name == "e^(-Omega2)":
        return _exp_neg(omega2_interval(scale), scale)
    if name == "zeta":
        return zeta_interval(scale)
    if name == "e^zeta":
        return exp_interval(zeta_interval(scale), scale)
    if name == "cos(sqrt2)":
        r = isqrt(2 * scale * scale)                  # r <= sqrt(2)*scale < r+1
        return cos_interval((r, r + 1), scale)
    if name == "2atan(e^pi)":
        p = _base_constant_interval("pi", scale)
        q = exp_interval(p, scale)
        a_lo, a_hi = atan_small((scale * scale // q[1], ceil_div(scale * scale, q[0])), scale)
        return p[0] - 2 * a_hi, p[1] - 2 * a_lo
    if name in ("cos(Omega)", "e^(Omega*sqrt2)", "e^(Omega^2)"):
        a, b = omega_interval(scale)
        if name == "cos(Omega)":
            return cos_interval((a, b), scale)
        if name == "e^(Omega^2)":
            return exp_interval((a * a // scale, ceil_div(b * b, scale)), scale)
        r = isqrt(2 * scale * scale)                  # r <= sqrt(2)*scale < r+1
        return exp_interval((a * r // scale, ceil_div(b * (r + 1), scale)), scale)
    if name in ("e^cos1", "e^(pi*cos1)"):
        c = cos_point(scale, scale)
        if name == "e^cos1":
            return exp_interval(c, scale)
        p = _base_constant_interval("pi", scale)
        return exp_interval((p[0] * c[0] // scale, ceil_div(p[1] * c[1], scale)), scale)
    if name == "ln(pi)":
        return log_interval(_base_constant_interval("pi", scale), scale)
    if name == "log1p(e)":
        e = _base_constant_interval("e", scale)
        return log_interval((scale + e[0], scale + e[1]), scale)
    if name == "ln(1/ln2)":
        l2 = _base_constant_interval("ln2", scale)
        return log_interval((scale * scale // l2[1], ceil_div(scale * scale, l2[0])), scale)
    if name == "cos(e^pi-7pi)":
        p = _base_constant_interval("pi", scale)
        q = exp_interval(p, scale)
        return cos_interval((q[0] - 7 * p[1], q[1] - 7 * p[0]), scale)
    if name == "log1p(e^pi)":
        return log1p_exp_pi_interval(scale)
    if name == "cos1":
        return cos_point(scale, scale)                # the exact point x = 1
    if name == "e^sqrt2":
        return exp_sqrt2_interval(scale)
    if name == "log1p(e^sqrt2)":
        return log1p_exp_sqrt2_interval(scale)
    if name in ("cos(ln2)", "cos(ln3)", "-cos(ln6)"):
        l2 = _base_constant_interval("ln2", scale)
        l3 = _base_constant_interval("ln3", scale)
        if name == "cos(ln2)":
            return cos_interval(l2, scale)
        if name == "cos(ln3)":
            return cos_interval(l3, scale)
        lo, hi = cos_interval((l2[0] + l3[0], l2[1] + l3[1]), scale)
        return -hi, -lo
    if name == "ln6":
        l2 = _base_constant_interval("ln2", scale)
        l3 = _base_constant_interval("ln3", scale)
        return l2[0] + l3[0], l2[1] + l3[1]
    if name == "ln5":
        l2 = _base_constant_interval("ln2", scale)
        a, b = arc_series(9, scale, False)            # atanh(1/9) = (1/2) ln(5/4)
        return 2 * l2[0] + 2 * a, 2 * l2[1] + 2 * b
    if name == "Omega":
        return omega_interval(scale)
    if name in ("e^pi", "e^(pi*sqrt2)"):
        p = _base_constant_interval("pi", scale)
        if name == "e^pi":
            return exp_interval(p, scale)
        r = isqrt(2 * scale * scale)                  # r <= sqrt(2)*scale < r+1
        return exp_interval((p[0] * r // scale, ceil_div(p[1] * (r + 1), scale)), scale)
    return _base_constant_interval(name, scale)


sr.constant_interval = constant_interval

if __name__ == "__main__":
    sr.run(sys.argv[1].split("+"), int(sys.argv[2]), int(sys.argv[3]))
