"""Print rigorous rounded monomials for the four Schanuel test numbers."""
import ctypes as c
import ctypes.util
import itertools
import sys
from math import comb

degree, scale = map(int, sys.argv[1:3])
mpfi = c.CDLL(ctypes.util.find_library("mpfi"))
mpfr = c.CDLL(ctypes.util.find_library("mpfr"))
gmp = c.CDLL(ctypes.util.find_library("gmp"))
precision = scale + 100 + degree * 12

class Float(c.Structure):
    _fields_ = [("precision", c.c_long), ("sign", c.c_int),
                ("exponent", c.c_long), ("limbs", c.c_void_p)]
class Interval(c.Structure):
    _fields_ = [("left", Float), ("right", Float)]
    def __init__(self):
        super().__init__()
        mpfi.mpfi_init2(c.byref(self), c.c_long(precision))
    def __del__(self):
        mpfi.mpfi_clear(c.byref(self))
class Integer(c.Structure):
    _fields_ = [("alloc", c.c_int), ("length", c.c_int), ("limbs", c.c_void_p)]

def apply(name, *args):
    result = Interval()
    getattr(mpfi, "mpfi_" + name)(c.byref(result), *(c.byref(a) if isinstance(a, Interval) else a for a in args))
    return result

def nearest(x):
    n = Integer()
    gmp.__gmpz_init(c.byref(n))
    try:
        mpfr.mpfr_get_z(c.byref(n), c.byref(x), c.c_int(0))
        buf = c.create_string_buffer(2 * precision + 100)
        gmp.__gmpz_get_str(buf, c.c_int(10), c.byref(n))
        return int(buf.value)
    finally:
        gmp.__gmpz_clear(c.byref(n))

def scaled(z):
    enclosure = apply("mul_2ui", z, c.c_ulong(scale))
    a, b = nearest(enclosure.left), nearest(enclosure.right)
    assert a == b, "Increase the interval precision"
    return a

pi = apply("const_pi")
theta = apply("cbrt", apply("set_ui", c.c_ulong(2)))
theta2 = apply("mul", theta, theta)
# pi^a q^b U^c V^d = pi^a exp(pi(b+c theta+d theta^2))
#                           * (cos(pi(c theta+d theta^2)) + i sin(...)).
print(comb(degree+4, 4), scale)
for a,b,u,v in itertools.product(range(degree + 1), repeat=4):
    if a+b+u+v > degree:
        continue
    t = apply("add", apply("mul_ui", theta, c.c_ulong(u)),
              apply("mul_ui", theta2, c.c_ulong(v)))
    arg = apply("mul", pi, t)
    amplitude = apply("exp", apply("add", arg, apply("mul_ui", pi, c.c_ulong(b))))
    for _ in range(a):
        amplitude = apply("mul", amplitude, pi)
    print(scaled(apply("mul", amplitude, apply("cos", arg))),
          scaled(apply("mul", amplitude, apply("sin", arg))))
