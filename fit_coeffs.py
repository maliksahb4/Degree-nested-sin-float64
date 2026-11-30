import math

ALPHA = math.pi / 2.0 - 1.0


def solve_linear_system(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    aug = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot] = aug[pivot], aug[col]
        div = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= div
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= factor * aug[col][j]
    return [aug[i][n] for i in range(n)]


def fit_coefficients(deg_poly: int = 9, grid_points: int = 401) -> list[float]:
    m = deg_poly - 1
    ata = [[0.0] * m for _ in range(m)]
    atb = [0.0] * m

    for k in range(1, grid_points + 1):
        cos_pt = math.cos((2 * k - 1) * math.pi / (2 * grid_points))
        u = 0.5 * (1.0 - cos_pt)
        if u < 1e-6:
            u = 1e-6
        elif u > 1.0 - 1e-6:
            u = 1.0 - 1e-6

        x = math.sqrt(u)
        deg = 90.0 * x
        exact_sin = math.sin(math.radians(deg))

        s_target = ((exact_sin / x) - 1.0) / (ALPHA * (1.0 - u))
        p_target = (s_target - 1.0) / u

        powers = [1.0]
        for _ in range(1, m):
            powers.append(powers[-1] * u)

        for i in range(m):
            pi = powers[i]
            atb[i] += pi * p_target
            for j in range(m):
                ata[i][j] += pi * powers[j]

    return solve_linear_system(ata, atb)


if __name__ == "__main__":
    a_list = fit_coefficients(deg_poly=9, grid_points=401)
    for idx, val in enumerate(a_list, start=1):
        print(f"A{idx} = {val:.17e}")
