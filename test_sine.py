import math
from sine_engine import sin_deg


def main() -> None:
    max_err_0_to_90 = 0.0
    steps = 10000

    for i in range(steps + 1):
        deg = 90.0 * i / steps
        approx = sin_deg(deg)
        exact = math.sin(math.radians(deg))
        err = abs(approx - exact)
        if err > max_err_0_to_90:
            max_err_0_to_90 = err

    print(f"Max error [0, 90] deg: {max_err_0_to_90:.3e}")

    for angle in [0.0, 30.0, 45.0, 60.0, 90.0, 120.0, 180.0, 225.0, 300.0, -45.0, 750.0]:
        approx = sin_deg(angle)
        exact = math.sin(math.radians(angle))
        print(f"deg={angle:7.1f} | approx={approx:+.16f} | err={abs(approx - exact):.2e}")


if __name__ == "__main__":
    main()
