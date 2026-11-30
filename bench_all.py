import ctypes, time, math
from decimal import Decimal, getcontext
import Sine_engine as se
getcontext().prec=50
d360=Decimal(360)
dpi=Decimal("3.14159265358979323846264338327950288419716939937510")
ref=lambda a: (Decimal(str(a))%d360)*dpi/Decimal(180)
s_r=lambda a: float(math.sin(float(ref(a))))
c_r=lambda a: float(math.cos(float(ref(a))))
t_r=lambda a: float(math.tan(float(ref(a))))
angles=[i*0.018 for i in range(20000)]+[-45.0, 750.0, 269.928, 1e5+12.34]
sr_map={a:s_r(a) for a in angles}
cr_map={a:c_r(a) for a in angles}
tr_map={a:t_r(a) for a in angles if abs(c_r(a))>1e-3 and abs(t_r(a))<1e12}
lib=ctypes.CDLL("./libsine.so")
[setattr(getattr(lib,f),"argtypes",[ctypes.c_double]) or setattr(getattr(lib,f),"restype",ctypes.c_double) for f in ("c_sin_deg","c_cos_deg","c_tan_deg")];
N=200000
data=[angles[i%len(angles)] for i in range(N)]
def bench(fn):
 t0=time.perf_counter()
 [fn(x) for x in data]
 return N/(time.perf_counter()-t0)
for name,fn,mp in [("py_sin",se.sin_deg,sr_map),("py_cos",se.cos_deg,cr_map),("py_tan",se.tan_deg,tr_map),("c_sin",lib.c_sin_deg,sr_map),("c_cos",lib.c_cos_deg,cr_map),("c_tan",lib.c_tan_deg,tr_map)]:
 e=max(abs(fn(a)-mp[a]) for a in mp)
 u=max(abs(fn(a)-mp[a])/math.ulp(mp[a]) for a in mp if abs(mp[a])>1e-12)
 print(f"{name:6s}: {bench(fn):9.0f}/s  max_err={e:.3e}  max_ulp={u:.2f}")
