import ctypes
import math
import time
import Sine_engine as se

lib = ctypes.CDLL("./libsine.so")

for fn, argtypes, restype in [
    ("sin_deg_c", [ctypes.c_double], ctypes.c_double),
    ("cos_deg_c", [ctypes.c_double], ctypes.c_double),
    ("tan_deg_c", [ctypes.c_double], ctypes.c_double),
    ("bench_sin_deg_loop", [ctypes.c_double, ctypes.c_size_t], ctypes.c_double),
]:
    f = getattr(lib, fn)
    f.argtypes = argtypes
    f.restype = restype

def bench_call(fn, angle, iters):
    t0 = time.perf_counter()
    acc = 0.0
    for _ in range(iters):
        acc += fn(angle)
    dt = time.perf_counter() - t0
    return iters / dt, dt * 1000.0, acc

def accuracy_report(fn_c, fn_py, fn_ref, angles, label):
    max_err = 0.0
    max_ulp = 0.0
    max_py_c = 0.0
    for d in angles:
        c_val = fn_c(d)
        py_val = fn_py(d)
        ref_val = fn_ref(d)
        if math.isfinite(ref_val):
            err = abs(c_val - ref_val)
            max_err = max(max_err, err)
            max_py_c = max(max_py_c, abs(c_val - py_val))
            if c_val != 0.0 and math.isfinite(c_val):
                max_ulp = max(max_ulp, err / math.ulp(c_val))
    print(f"{label:8s} | max_err={max_err:.3e} | max_ulp={max_ulp:.2f} | py_c_diff={max_py_c:.3e}")

q1_angles = [90.0 * i / 10000 for i in range(10001)]
full_angles = [-1e6 + 2e6 * i / 20000 for i in range(20001)]

print("=== Accuracy (Q1: 0..90 deg) ===")
accuracy_report(lib.sin_deg_c, se.sin_deg, lambda d: math.sin(math.radians(d)), q1_angles, "sin_q1")
accuracy_report(lib.cos_deg_c, se.cos_deg, lambda d: math.cos(math.radians(d)), q1_angles, "cos_q1")
accuracy_report(lib.tan_deg_c, se.tan_deg, lambda d: math.tan(math.radians(d)), [a for a in q1_angles if abs(a - 90.0) > 1e-6], "tan_q1")

print("\n=== Accuracy (Wide domain: [-1e6, 1e6]) ===")
accuracy_report(lib.sin_deg_c, se.sin_deg, lambda d: math.sin(math.radians(d)), full_angles, "sin_wide")
accuracy_report(lib.cos_deg_c, se.cos_deg, lambda d: math.cos(math.radians(d)), full_angles, "cos_wide")

iters_py = 50_000
iters_c = 200_000
angle = 37.5

print(f"\n=== Throughput (angle={angle} deg) ===")
for name, fn, n in [
    ("Python sin_deg", se.sin_deg, iters_py),
    ("ctypes sin_deg_c", lib.sin_deg_c, iters_c),
    ("ctypes cos_deg_c", lib.cos_deg_c, iters_c),
    ("ctypes tan_deg_c", lib.tan_deg_c, iters_c),
]:
    ops, ms, _ = bench_call(fn, angle, n)
    print(f"{name:18s} -> {ops:12,.0f} calls/sec ({ms:6.1f} ms for {n:,})")

t0 = time.perf_counter()
acc_native = lib.bench_sin_deg_loop(angle, iters_c)
dt_native = time.perf_counter() - t0
print(f"{'Native C sin loop':18s} -> {iters_c/dt_native:12,.0f} calls/sec ({dt_native*1000:6.2f} ms for {iters_c:,}) [acc={acc_native:.2f}]")
