import random

# 1. Define the Problem: Minimize f(x) = x^2
def f(x):
    return x ** 2

# 2. Initialize Parameters
NUM_PARTICLES, MAX_ITER = 20, 50
W, C1, C2 = 0.5, 1.5, 1.5
BOUNDS = (-10, 10)

# 3. Initialize Particles
pos = [random.uniform(*BOUNDS) for _ in range(NUM_PARTICLES)]
vel = [random.uniform(-1, 1) for _ in range(NUM_PARTICLES)]
pbest = pos[:]
gbest = min(pos, key=f)
initial_best = gbest

# 6. Iterate
for _ in range(MAX_ITER):
    for i in range(NUM_PARTICLES):
        # 4. Evaluate Fitness
        if f(pos[i]) < f(pbest[i]):
            pbest[i] = pos[i]
        if f(pos[i]) < f(gbest):
            gbest = pos[i]

        # 5. Update Velocities and Positions
        r1, r2 = random.random(), random.random()
        vel[i] = W * vel[i] + C1 * r1 * (pbest[i] - pos[i]) + C2 * r2 * (gbest - pos[i])
        pos[i] += vel[i]

# 7. Output the Best Solution
print("=== PARTICLE SWARM OPTIMIZATION (PSO) ===")
print(f"Scenario      : Minimize f(x) = x^2 | Particles: {NUM_PARTICLES} | Bounds: {BOUNDS}")
print(f"Initial State : Best x = {initial_best:8.5f} | f(x) = {f(initial_best):.6f}")
print(f"Final State   : Best x = {gbest:8.5f} | f(x) = {f(gbest):.6f}\n")