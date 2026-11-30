
import ctypes, os
_LIB=None
_so=os.path.join(os.path.dirname(__file__),"libsine.so")
if os.path.exists(_so):
 try:
  _LIB=ctypes.CDLL(_so)
  [setattr(getattr(_LIB,f),"argtypes",[ctypes.c_double]) or setattr(getattr(_LIB,f),"restype",ctypes.c_double) for f in ("c_sin_deg","c_cos_deg","c_tan_deg")]
 except OSError:
  _LIB=None
from decimal import Decimal, getcontext
getcontext().prec = 50
_D360 = Decimal(360)
_D180 = Decimal(180)
_D90 = Decimal(90)
_DPI = Decimal("3.14159265358979323846264338327950288419716939937510")
def _reduce_deg(deg: float) -> float:
    r = float(Decimal(str(deg)) % _D360)
    return r

import math

ALPHA = 0.5707963267948967
C0 = -0.12591230418696045
C1 = -0.062007190806935356
C2 = 0.0009407039646288348
C3 = -8.21053621958803e-06
C4 = 4.659932933731524e-08
C5 = -1.8581664034435657e-10
C6 = 5.492097933909718e-13
C7 = -1.2514611797913428e-15

def _eval_core_0_to_90(deg: float) -> float:
    if deg <= 0.0:
        return 0.0
    if deg >= 90.0:
        return 1.0
    x = deg / 90.0
    u = x * x
    t = 2.0 * u - 1.0
    t2 = 2.0 * t
    b2 = 0.0
    b1 = C7
    b0 = C6 + t2 * b1 - b2; b2 = b1; b1 = b0
    b0 = C5 + t2 * b1 - b2; b2 = b1; b1 = b0
    b0 = C4 + t2 * b1 - b2; b2 = b1; b1 = b0
    b0 = C3 + t2 * b1 - b2; b2 = b1; b1 = b0
    b0 = C2 + t2 * b1 - b2; b2 = b1; b1 = b0
    b0 = C1 + t2 * b1 - b2; b2 = b1; b1 = b0
    s = 1.0 + (t * b1 - b2 + 0.5 * C0)
    return x * (1.0 + ALPHA * (1.0 - u) * s)

def _reduce_360(deg: float) -> float:
    if not math.isfinite(deg):
        return deg
    if abs(deg) >= 1e4:
        r_dec = Decimal(str(deg)) % Decimal("360")
        r = float(r_dec)
    else:
        r = deg % 360.0
    if r < 0.0:
        r += 360.0
    return r


def _sin_reduced_360(r: float) -> float:
    if r <= 90.0:
        return _eval_core_0_to_90(r)
    if r <= 180.0:
        return _eval_core_0_to_90(180.0 - r)
    if r <= 270.0:
        return -_eval_core_0_to_90(r - 180.0)
    return -_eval_core_0_to_90(360.0 - r)


def sin_deg(deg: float) -> float:
    return _sin_reduced_360(_reduce_360(deg))


def cos_deg(deg: float) -> float:
    return _sin_reduced_360(_reduce_360(90.0 - deg))

def tan_deg(deg: float) -> float:
    r = deg % 360.0
    if r < 0.0:
        r += 360.0
    if r >= 180.0:
        r -= 180.0
    neg = r > 90.0
    if neg:
        r = 180.0 - r
    c = cos_deg(r)
    val = sin_deg(r) / c if c != 0.0 else math.copysign(math.inf, sin_deg(r))
    return -val if neg else val
