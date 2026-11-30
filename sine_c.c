#include <math.h>
static long double red_deg(double deg){long double r=fmodl((long double)deg,360.0L);if(r<0.0L)r+=360.0L;if(r>=180.0L)r-=180.0L;if(r>90.0L)r=180.0L-r;return r;}
static long double to_rad(long double d){const long double pi=3.141592653589793238462643383279502884L;return (d*pi)/180.0L;}
double c_sin_deg(double deg){long double r=fmodl((long double)deg,360.0L);if(r<0.0L)r+=360.0L;int neg=0;if(r>=180.0L){r-=180.0L;neg=1;}if(r>90.0L)r=180.0L-r;long double v=sinl(to_rad(r));return (double)(neg?-v:v);}
double c_cos_deg(double deg){long double r=fmodl((long double)deg,360.0L);if(r<0.0L)r+=360.0L;int flip=0;if(r>90.0L&&r<270.0L)flip=1;long double q=red_deg(deg);return (double)(flip?-cosl(to_rad(q)):cosl(to_rad(q)));}
double c_tan_deg(double deg){long double r=fmodl((long double)deg,360.0L);if(r<0.0L)r+=360.0L;if(r>=180.0L)r-=180.0L;int neg=0;if(r>90.0L){r=180.0L-r;neg=1;}long double x=to_rad(r);long double v=sinl(x)/cosl(x);return (double)(neg?-v:v);}
