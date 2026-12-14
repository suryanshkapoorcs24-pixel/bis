import random, math

# 1. Define the Problem: Minimize f(x) = x^2
def f(x):
    return x ** 2

# 2. Initialize Parameters
NUM_NESTS, PA, MAX_ITER = 20, 0.25, 50
BOUNDS = (-10, 10)

def levy_flight(beta=1.5):
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
            (math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2)))) ** (1 / beta)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / (abs(v) ** (1 / beta))

# 3. Initialize Population
nests = [random.uniform(*BOUNDS) for _ in range(NUM_NESTS)]
initial_best = min(nests, key=f)

# 7. Iterate
for _ in range(MAX_ITER):
    # 5. Generate New Solutions via Lévy flights
    i = random.randint(0, NUM_NESTS - 1)
    new_x = nests[i] + 0.1 * levy_flight()
    j = random.randint(0, NUM_NESTS - 1)
    if f(new_x) < f(nests[j]):
        nests[j] = new_x

    # 4 & 6. Evaluate Fitness and Abandon Worst Nests
    nests.sort(key=f)
    abandon_count = int(PA * NUM_NESTS)
    for k in range(NUM_NESTS - abandon_count, NUM_NESTS):
        nests[k] = random.uniform(*BOUNDS)

# 8. Output the Best Solution
best = min(nests, key=f)
print("=== CUCKOO SEARCH (CS) ===")
print(f"Scenario      : Minimize f(x) = x^2 | Nests: {NUM_NESTS} | Discovery Rate (Pa): {PA}")
print(f"Initial State : Best x = {initial_best:8.5f} | f(x) = {f(initial_best):.6f}")
print(f"Final State   : Best x = {best:8.5f} | f(x) = {f(best):.6f}\n")