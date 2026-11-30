import math

ALPHA_HI = 0.5707963267948967
ALPHA_LO = -8.076867830836025e-17
A1, A2, A3, A4, A5, A6 = [-0.1316893034918908, 0.007927268138223992, -0.0002748766821222722, 6.206388916456045e-06, -9.85591519612992e-08, 1.152071550986143e-09]
C1, C2, C3, C4, C5, C6 = [1.233700550136157, -0.25366950790005705, 0.020863480737639477, -0.0009192599682122154, 2.520019386005457e-05, -4.6560212065499406e-07]
_fma = math.fma

def _eval_s(u: float) -> float:
    r = _fma(u, A6, A5)
    r = _fma(u, r, A4)
    r = _fma(u, r, A3)
    r = _fma(u, r, A2)
    r = _fma(u, r, A1)
    return _fma(u, r, 1.0)

def _eval_c(u: float) -> float:
    r = _fma(u, C6, C5)
    r = _fma(u, r, C4)
    r = _fma(u, r, C3)
    r = _fma(u, r, C2)
    return _fma(u, r, C1)

def _sin_0_45(deg: float) -> float:
    if deg == 0.0:
        return 0.0
    x = deg / 90.0
    dx = _fma(-x, 90.0, deg) / 90.0
    u = x * x
    du = _fma(x, x, -u) + 2.0 * x * dx
    s_u = _eval_s(u)
    t = _fma(-u, 1.0, 1.0) - du
    corr = _fma(ALPHA_HI * t, s_u, ALPHA_LO * t * s_u)
    return x + _fma(x, corr, dx * (1.0 + corr))

def _cos_0_45(deg: float) -> float:
    if deg == 0.0:
        return 1.0
    x = deg / 90.0
    dx = _fma(-x, 90.0, deg) / 90.0
    u = x * x
    du = _fma(x, x, -u) + 2.0 * x * dx
    c_u = _eval_c(u)
    return 1.0 - _fma(u, c_u, du * c_u)

def sin_quadrant_deg(deg: float) -> float:
    if deg == 0.0:
        return 0.0
    if deg == 90.0:
        return 1.0
    if deg <= 45.0:
        return _sin_0_45(deg)
    return _cos_0_45(90.0 - deg)

def sin_deg(deg: float) -> float:
    if math.isnan(deg) or math.isinf(deg):
        return math.nan
    rem = deg % 360.0
    if rem < 0.0:
        rem += 360.0
    if rem == 0.0:
        return 0.0
    if rem == 90.0:
        return 1.0
    if rem == 180.0:
        return 0.0
    if rem == 270.0:
        return -1.0
    if rem < 90.0:
        return sin_quadrant_deg(rem)
    if rem < 180.0:
        return sin_quadrant_deg(180.0 - rem)
    if rem < 270.0:
        return -sin_quadrant_deg(rem - 180.0)
    return -sin_quadrant_deg(360.0 - rem)

def cos_deg(deg: float) -> float:
    return sin_deg(90.0 - deg)

def tan_deg(deg: float) -> float:
    c = cos_deg(deg)
    if c == 0.0:
        return math.nan
    return sin_deg(deg) / c
