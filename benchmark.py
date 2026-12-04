"""
Benchmark suite for V-CORE Bharat (Computational Optimization & Recurrence Engine)
Evaluates accuracy and execution latency across ULTRA_FAST, BALANCED, and MAX_PREC modes.
"""

import math
import time
from typing import List

from Sine_engine import sin_deg, sin_deg_batch


MODES = ("ULTRA_FAST", "BALANCED", "MAX_PREC")
REPORTED_NS = {
    "ULTRA_FAST": 79.68,
    "BALANCED": 99.05,
    "MAX_PREC": 102.89,
}


def make_test_angles(n: int = 3601) -> List[float]:
    """Generate evenly spaced degree angles across [-360, 360]."""
    if n <= 1:
        return [0.0]
    step = 720.0 / (n - 1)
    return [-360.0 + i * step for i in range(n)]


def measure_accuracy(angles: List[float], mode: str) -> float:
    """Return maximum absolute error against math.sin(math.radians(deg))."""
    max_err = 0.0
    for deg in angles:
        got = sin_deg(deg, mode)
        ref = math.sin(math.radians(deg))
        err = abs(got - ref)
        if err > max_err:
            max_err = err
    return max_err


def measure_latency_ns(angles: List[float], mode: str, repeats: int = 20) -> float:
    """Measure average Python-level nanoseconds per call."""
    # Warm-up
    sin_deg_batch(angles[:256], mode)

    total_calls = len(angles) * repeats
    t0 = time.perf_counter_ns()
    for _ in range(repeats):
        sin_deg_batch(angles, mode)
    elapsed_ns = time.perf_counter_ns() - t0
    return elapsed_ns / total_calls


def run_benchmark(n_angles: int = 3601, repeats: int = 20) -> None:
    angles = make_test_angles(n_angles)
    print(f"V-CORE Bharat Benchmark ({n_angles} angles x {repeats} repeats)")
    print("-" * 72)
    print(f"{'Mode':12s} | {'Max Abs Err':12s} | {'Python ns/call':14s} | {'Cxxdroid Ref':12s}")
    print("-" * 72)
    for mode in MODES:
        err = measure_accuracy(angles, mode)
        py_ns = measure_latency_ns(angles, mode, repeats=repeats)
        ref_ns = REPORTED_NS[mode]
        print(f"{mode:12s} | {err:12.3e} | {py_ns:14.2f} | {ref_ns:10.2f} ns")


if __name__ == "__main__":
    run_benchmark()
