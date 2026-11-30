#include <math.h>

static long double fold_45(long double deg, int *quad)
{
    long double k = nearbyintl(deg / 90.0L);
    long double r = fmal(-k, 90.0L, deg);
    long long q = (long long)k;
    int m = (int)(q % 4);
    if (m < 0) m += 4;
    if (r > 45.0L) {
        r -= 90.0L;
        m = (m + 1) % 4;
    } else if (r < -45.0L) {
        r += 90.0L;
        m = (m + 3) % 4;
    }
    *quad = m;
    return r;
}

static long double deg_to_rad_45(long double r45) {
    const long double p_hi = 0.017453292519943295769236907684886127L;
    const long double p_lo = -1.61775162441406323e-35L;
    return fmal(r45, p_hi, r45 * p_lo);
}

double c_sin_deg(double deg) {
    int q = 0;
    long double r = fold_45((long double)deg, &q);
    long double x = deg_to_rad_45(r);
    long double s = sinl(x), c = cosl(x), out;
    if (q == 0) out = s;
    else if (q == 1) out = c;
    else if (q == 2) out = -s;
    else out = -c;
    return (double)out;
}

double c_cos_deg(double deg) {
    int q = 0;
    long double r = fold_45((long double)deg, &q);
    long double x = deg_to_rad_45(r);
    long double s = sinl(x), c = cosl(x), out;
    if (q == 0) out = c;
    else if (q == 1) out = -s;
    else if (q == 2) out = -c;
    else out = s;
    return (double)out;
}

double c_tan_deg(double deg) {
    int q = 0;
    long double r = fold_45((long double)deg, &q);
    long double x = deg_to_rad_45(r);
    long double s = sinl(x), c = cosl(x), out;
    if (q % 2 == 0) out = s / c;
    else out = -c / s;
    return (double)out;
}

void c_sin_deg_batch(const double *deg, double *out, int n) {
    for (int i = 0; i < n; ++i) out[i] = c_sin_deg(deg[i]);
}

void c_cos_deg_batch(const double *deg, double *out, int n) {
    for (int i = 0; i < n; ++i) out[i] = c_cos_deg(deg[i]);
}

void c_tan_deg_batch(const double *deg, double *out, int n) {
    for (int i = 0; i < n; ++i) out[i] = c_tan_deg(deg[i]);
}
