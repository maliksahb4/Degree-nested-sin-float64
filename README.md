# Degree-nested-sin-float64

Degree-native `float64` trigonometric engine (`sin_deg`, `cos_deg`, `tan_deg`) implemented in Python (`Sine_engine.py`) and C (`sine_c.c` compiled to `libsine.so`) using quadrant/45° folding, compensated constants (`ALPHA_HI`, `ALPHA_LO`), and `fma`.

## Build C Shared Library

```bash
gcc -O3 -fPIC -shared sine_c.c -lm -o libsine.so
```

## Run Testa

```bash
python3 -m unittest test_sine.py -v
```
