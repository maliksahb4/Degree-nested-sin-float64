import math
from decimal import Decimal, getcontext

getcontext().prec = 60

_TWO_PI = 2.0 * math.pi
_PI_OVER_180 = math.pi / 180.0
_180_OVER_PI = 180.0 / math.pi
_C3 = -_PI_OVER_180 ** 3 / 6.0
_C5 = _PI_OVER_180 ** 5 / 120.0
_C7 = -_PI_OVER_180 ** 7 / 5040.0


def _eval_core_0_to_90(x: float) -> float:
    r = x * _PI_OVER_180
    r2 = r * r
    return r * (1.0 + r2 * (-1.0/6.0 + r2 * (1.0/120.0 + r2 * (-1.0/5040.0 + r2 * (1.0/362880.0 + r2 * (-1.0/39916800.0 + r2 * (1.0/6227020800.0 - r2 / 1307674368000.0)))))))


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
    c = cos_deg(deg)
    if c == 0.0:
        return math.copysign(math.inf, sin_deg(deg))
    return sin_deg(deg) / c
