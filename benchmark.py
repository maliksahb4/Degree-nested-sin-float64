import math
import time
from Sine_engine import sin_deg  # Apne function ka naam yahan update karein


def measure_accuracy(samples: int = 100_000) -> dict:
    max_error = 0.0
    worst_angle = 0.0

    for i in range(samples + 1):
        deg = (90.0 * i) / samples
        approx = sin_deg(deg)
        reference = math.sin(math.radians(deg))
        err = abs(approx - reference)
        if err > max_error:
            max_error = err
            worst_angle = deg

    return {
        "max_error": max_error,
        "worst_angle": worst_angle,
        "at_0_deg": sin_deg(0.0),
        "at_90_deg": sin_deg(90.0),
    }


def measure_timing(samples: int = 10_000, repeats: int = 20) -> dict:
    angles = [(90.0 * i) / samples for i in range(samples + 1)]

    # Warm-up loop taaki pehle call ka overhead mix na ho
    for deg in angles:
        sin_deg(deg)

    best_total = float("inf")
    for _ in range(repeats):
        start = time.perf_counter()
        acc = 0.0
        for deg in angles:
            acc += sin_deg(deg)
        elapsed = time.perf_counter() - start
        if acc == float("inf"):  # Dead-code elimination se bachane ke liye
            print(acc)
        if elapsed < best_total:
            best_total = elapsed

    total_calls = len(angles)
    ns_per_call = (best_total / total_calls) * 1e9
    return {
        "total_calls": total_calls,
        "best_batch_sec": best_total,
        "ns_per_call": ns_per_call,
    }


if __name__ == "__main__":
    acc_res = measure_accuracy(samples=100_000)
    time_res = measure_timing(samples=10_000, repeats=20)

    print("=== Accuracy Report ===")
    print(f"Max float64 error : {acc_res['max_error']:.3e} (at {acc_res['worst_angle']:.6f} deg)")
    print(f"sin(0 deg)       : {acc_res['at_0_deg']:.17g}")
    print(f"sin(90 deg)      : {acc_res['at_90_deg']:.17g}")

    print("\n=== Timing Report ===")
    print(f"Calls per batch  : {time_res['total_calls']}")
    print(f"Best batch time  : {time_res['best_batch_sec']:.6f} s")
    print(f"Time per call    : {time_res['ns_per_call']:.1f} ns")
