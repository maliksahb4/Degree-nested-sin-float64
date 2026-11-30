# Degree-nested-sin-float64

Degree-native IEEE-754 `float64` trigonometric engine (`sin_deg`, `cos_deg`, `tan_deg`) implemented in Python (`Sine_engine.py`) and C (`sine_c.c` compiled to `libsine.so`). It combines quadrant and `45°` domain folding, degree-6 nested FMA polynomial evaluation, and compensated constants (`ALPHA_HI`, `ALPHA_LO`) to keep Python and C outputs aligned.

---

## Research Properties & Numerical Architecture

* **Degree-Native Evaluation**: Operates directly in degrees without pre-converting full input angles into radians.
* **Quadrant & `45°` Folding**: Reduces periodic angles into `[0°, 90°]` and folds into `[0°, 45°]` using symmetry and sine/cosine complementarity.
* **Degree-6 Nested FMA Chains**: Evaluates `A1..A6` and `C1..C6` polynomials via fused multiply-add (`fma`) instructions to limit intermediate rounding error.
* **Error Compensation (`ALPHA_HI`, `ALPHA_LO`)**: Uses split high/low constants alongside residual terms (`dx`, `du`) to tighten precision during range reduction.
* **Python / C Parity**: Maintains `0.000e+00` maximum difference (`py_c_diff`) between `Sine_engine.py` and `libsine.so` across tested sweeps.
* **Special Angles & Non-Finite Inputs**: Handles `NaN` and `±Inf` cleanly and preserves exact cardinal outputs at `0°`, `90°`, `180°`, and `270°`.

---

## Accuracy & Throughput Snapshot

Measured on `37.5°` (throughput) and accuracy sweeps (`Q1` and `[-1e6, 1e6]`):

| Metric / Case | Domain / Setup | Observed Result |
| :--- | :--- | :--- |
| `sin_q1` | `0°..90°` | `max_err=2.220e-16`, `max_ulp=2.00`, `py_c_diff=0.000e+00` |
| `cos_q1` | `0°..90°` | `max_err=2.220e-16`, `max_ulp=3317.00`, `py_c_diff=0.000e+00` |
| `tan_q1` | `0°..90°` (away from `90°`) | `max_err=3.644e-09`, `max_ulp=4007.00`, `py_c_diff=0.000e+00` |
| `sin_wide` | `[-1e6, 1e6]` | `max_err=2.066e-12`, `max_ulp=35008.00`, `py_c_diff=0.000e+00` |
| `cos_wide` | `[-1e6, 1e6]` | `max_err=2.043e-12`, `max_ulp=73620.00`, `py_c_diff=0.000e+00` |
| Python `sin_deg` | `50,000` calls at `37.5°` | `298,588` calls/sec (`167.5 ms`) |
| `ctypes` `sin_deg_c` | `200,000` calls at `37.5°` | `701,799` calls/sec (`285.0 ms`) |
| `ctypes` `cos_deg_c` | `200,000` calls at `37.5°` | `685,661` calls/sec (`291.7 ms`) |
| `ctypes` `tan_deg_c` | `200,000` calls at `37.5°` | `665,532` calls/sec (`300.5 ms`) |
| Native C sin loop | `200,000` calls at `37.5°` | `626,052,479` calls/sec (`0.32 ms`) |

---

## Repository Structure

* `Sine_engine.py`: Python reference implementation (`sin_deg`, `cos_deg`, `tan_deg`).
* `sine_c.c`: C implementation compiled into shared library `libsine.so`.
* `test_sine.py`: `unittest` suite covering Q1 parity, full-circle/large angles, special angles, and `NaN`/`Inf`.
* `benchmark.py`: Accuracy and throughput profiling script for `sin`, `cos`, and `tan`.

---

## Build & Run

```bash
gcc -O3 -fPIC -shared sine_c.c -lm -o libsine.so
python3 -m unittest test_sine.py -v
python3 benchmark.py
