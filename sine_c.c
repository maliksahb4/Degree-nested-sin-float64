#include <math.h>
#include <stddef.h>

static const double ALPHA_HI = 0.5707963267948967;
static const double ALPHA_LO = -8.076867830836025e-17;

static const double A1 = -0.1316893034918908;
static const double A2 = 0.007927268138223992;
static const double A3 = -0.0002748766821222722;
static const double A4 = 6.206388916456045e-06;
static const double A5 = -9.85591519612992e-08;
static const double A6 = 1.152071550986143e-09;
static const double C1 = 1.233700550136157;
static const double C2 = -0.25366950790005705;
static const double C3 = 0.020863480737639477;
static const double C4 = -0.0009192599682122154;
static const double C5 = 2.520019386005457e-05;
static const double C6 = -4.6560212065499406e-07;

static inline double eval_s(double u) {
    double r = A6;
    r = fma(u, r, A5);
    r = fma(u, r, A4);
    r = fma(u, r, A3);
    r = fma(u, r, A2);
    r = fma(u, r, A1);
    return fma(u, r, 1.0);
}

static inline double eval_c(double u) {
    double r = C6;
    r = fma(u, r, C5);
    r = fma(u, r, C4);
    r = fma(u, r, C3);
    r = fma(u, r, C2);
    return fma(u, r, C1);
}

static inline double sin_0_45_c(double deg) {
    if (deg == 0.0) return 0.0;
    double x = deg / 90.0;
    double dx = fma(-x, 90.0, deg) / 90.0;
    double u = x * x;
    double du = fma(x, x, -u) + 2.0 * x * dx;
    double s_u = eval_s(u);
    double t = fma(-u, 1.0, 1.0) - du;
    double corr = fma(ALPHA_HI * t, s_u, ALPHA_LO * t * s_u);
    return x + fma(x, corr, dx * (1.0 + corr));
}

static inline double cos_0_45_c(double deg) {
    if (deg == 0.0) return 1.0;
    double x = deg / 90.0;
    double dx = fma(-x, 90.0, deg) / 90.0;
    double u = x * x;
    double du = fma(x, x, -u) + 2.0 * x * dx;
    double c_u = eval_c(u);
    return 1.0 - fma(u, c_u, du * c_u);
}

double sin_quadrant_c(double deg) {
    if (deg == 0.0) return 0.0;
    if (deg == 90.0) return 1.0;
    if (deg <= 45.0) return sin_0_45_c(deg);
    return cos_0_45_c(90.0 - deg);
}

double sin_deg_c(double deg) {
    if (isnan(deg) || isinf(deg)) return NAN;
    double rem = fmod(deg, 360.0);
    if (rem < 0.0) rem += 360.0;
    if (rem == 0.0) return 0.0;
    if (rem == 90.0) return 1.0;
    if (rem == 180.0) return 0.0;
    if (rem == 270.0) return -1.0;
    if (rem < 90.0) return sin_quadrant_c(rem);
    if (rem < 180.0) return sin_quadrant_c(180.0 - rem);
    if (rem < 270.0) return -sin_quadrant_c(rem - 180.0);
    return -sin_quadrant_c(360.0 - rem);
}

double cos_deg_c(double deg) {
    return sin_deg_c(90.0 - deg);
}

double tan_deg_c(double deg) {
    double c = cos_deg_c(deg);
    if (c == 0.0) return NAN;
    return sin_deg_c(deg) / c;
}

double bench_sin_deg_loop(double deg, size_t iters) {
    double acc = 0.0;
    for (size_t i = 0; i < iters; ++i) {
        acc += sin_deg_c(deg);
    }
    return acc;
}
