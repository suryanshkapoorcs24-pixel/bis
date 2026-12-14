import random

# 1. Define the Problem: Minimize f(x) = x^2
def f(x):
    return x ** 2

# 2. Initialize Parameters
NUM_WOLVES, MAX_ITER = 20, 50
BOUNDS = (-10, 10)

# 3. Initialize Population
wolves = [random.uniform(*BOUNDS) for _ in range(NUM_WOLVES)]
initial_alpha = min(wolves, key=f)

# 6. Iterate
for t in range(MAX_ITER):
    # 4. Evaluate Fitness & identify Alpha, Beta, Delta wolves
    wolves.sort(key=f)
    alpha, beta, delta = wolves[0], wolves[1], wolves[2]
    a = 2 * (1 - t / MAX_ITER)

    # 5. Update Positions based on Alpha, Beta, and Delta
    for i in range(NUM_WOLVES):
        X1 = alpha - (2 * a * random.random() - a) * abs(2 * random.random() * alpha - wolves[i])
        X2 = beta  - (2 * a * random.random() - a) * abs(2 * random.random() * beta  - wolves[i])
        X3 = delta - (2 * a * random.random() - a) * abs(2 * random.random() * delta - wolves[i])
        wolves[i] = (X1 + X2 + X3) / 3.0

# 7. Output the Best Solution
best = min(wolves, key=f)
print("=== GREY WOLF OPTIMIZER (GWO) ===")
print(f"Scenario      : Minimize f(x) = x^2 | Pack Size: {NUM_WOLVES} | Bounds: {BOUNDS}")
print(f"Initial State : Alpha x = {initial_alpha:8.5f} | f(x) = {f(initial_alpha):.6f}")
print(f"Final State   : Alpha x = {best:8.5f} | f(x) = {f(best):.6f}\n")