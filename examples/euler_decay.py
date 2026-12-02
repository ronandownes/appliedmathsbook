"""Euler approximation for y' = -y, with a known exact comparison."""
import math

def euler_decay(initial, end_time, steps):
    if not isinstance(steps, int) or isinstance(steps, bool) or steps <= 0:
        raise ValueError("steps must be a positive integer")
    if end_time < 0:
        raise ValueError("end_time must be nonnegative")
    h = end_time / steps
    y = float(initial)
    for _ in range(steps):
        y = y - h * y
    return y

if __name__ == "__main__":
    for steps in (2, 4, 10, 100):
        estimate = euler_decay(1.0, 1.0, steps)
        error = estimate - math.exp(-1.0)
        print(steps, round(estimate, 6), round(error, 6))
