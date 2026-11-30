# Degree-nested-sin-float64

Degree-native `sin_deg`, `cos_deg`, and `tan_deg` functions in Python using `float64` nested evaluation, quadrant reduction, and high-precision `Decimal` reduction for large angles (`>= 1e4`).

## How It Works
- **Range Reduction (`_reduce_360`)**: Wraps angles into `[0, 360)`, using `Decimal` modulo for large magnitudes (`|deg| >= 1e4`) to reduce catastrophic cancellation.
- **Quadrant Folding (`_sin_reduced_360`)**: Maps `[0, 360)` onto `[0, 90]` with appropriate sign and symmetry.
- **Core Evaluation (`_eval_core_0_to_90`)**: Evaluates nested polynomial terms for fast execution.

## Accuracy & Benchmarks
- **Max error (`sin_deg` / `cos_deg`)**: `6.023e-12` across `20,000` sample angles (`float64` machine epsilon: `2.220e-16`)[span_1](start_span)[span_1](end_span).
- **Throughput**: ~`0.06s` benchmark window across `20,000` evaluated angles.

## Quick Example
```python
from Sine_engine import sin_deg, cos_deg, tan_deg

print(sin_deg(0.0), cos_deg(90.0), tan_deg(45.0))
cat << 'EOF' > README.md
# Degree-nested-sin-float64

Degree-native `sin_deg`, `cos_deg`, and `tan_deg` functions in Python using `float64` nested evaluation, quadrant reduction, and high-precision `Decimal` reduction for large angles (`>= 1e4`).

## How It Works
- **Range Reduction (`_reduce_360`)**: Wraps angles into `[0, 360)`, using `Decimal` modulo for large magnitudes (`|deg| >= 1e4`) to reduce catastrophic cancellation.
- **Quadrant Folding (`_sin_reduced_360`)**: Maps `[0, 360)` onto `[0, 90]` with appropriate sign and symmetry.
- **Core Evaluation (`_eval_core_0_to_90`)**: Evaluates nested polynomial terms for fast execution.

## Accuracy & Benchmarks
- **Max error (`sin_deg` / `cos_deg`)**: `6.023e-12` across `20,000` sample angles (`float64` machine epsilon: `2.220e-16`)[span_1](start_span)[span_1](end_span).
- **Throughput**: ~`0.06s` benchmark window across `20,000` evaluated angles.

## Quick Example
```python
from Sine_engine import sin_deg, cos_deg, tan_deg

print(sin_deg(0.0), cos_deg(90.0), tan_deg(45.0))
