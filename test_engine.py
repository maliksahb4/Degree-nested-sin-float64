import math
import Sine_engine as t

ms = mc = mt = 0.0
for i in range(36000):
    d = i / 100.0
    ms = max(ms, abs(t.sin_deg(d) - math.sin(math.radians(d))))
    mc = max(mc, abs(t.cos_deg(d) - math.cos(math.radians(d))))
    if abs(d % 180.0 - 90.0) > 1e-6:
        mt = max(mt, abs(t.tan_deg(d) - math.tan(math.radians(d))))

print("max sin err:", ms)
print("max cos err:", mc)
print("max tan err:", mt)
print("sin(30):", t.sin_deg(30.0), "cos(60):", t.cos_deg(60.0), "tan(45):", t.tan_deg(45.0))
