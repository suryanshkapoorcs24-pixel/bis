import random

# 1. Define the Problem: Minimize f(x) = x^2
def objective_function(x):
    return x ** 2

# 2. Initialize Parameters
POP_SIZE = 20
GENE_LENGTH = 10
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.05
MAX_GENERATIONS = 50
BOUNDS = (-10, 10)

# 8. Gene Expression: Translate binary chromosome (DNA) into a float solution
def express_genes(chromosome):
    decimal = int("".join(map(str, chromosome)), 2)
    max_val = (2 ** GENE_LENGTH) - 1
    return BOUNDS[0] + (decimal / max_val) * (BOUNDS[1] - BOUNDS[0])

# 3. Initialize Population: Random binary genetic sequences
population = [[random.randint(0, 1) for _ in range(GENE_LENGTH)] for _ in range(POP_SIZE)]
best_solution = None
best_fitness = float('inf')

# 9. Iterate through generations
for _ in range(MAX_GENERATIONS):
    # 4. Evaluate Fitness
    evaluated = []
    for seq in population:
        sol = express_genes(seq)
        fit = objective_function(sol)
        evaluated.append((fit, seq))
        if fit < best_fitness:
            best_fitness, best_solution = fit, sol

    # 5. Selection (Top 50% fittest sequences)
    evaluated.sort(key=lambda x: x[0])
    parents = [seq for _, seq in evaluated[:POP_SIZE // 2]]

    # 6 & 7. Crossover and Mutation
    offspring = []
    while len(offspring) < POP_SIZE:
        p1, p2 = random.sample(parents, 2)
        if random.random() < CROSSOVER_RATE:
            pt = random.randint(1, GENE_LENGTH - 1)
            child = p1[:pt] + p2[pt:]
        else:
            child = p1[:]
        
        child = [1 - g if random.random() < MUTATION_RATE else g for g in child]
        offspring.append(child)

    population = offspring

# 10. Output the Best Solution (Compact)
print(f"Best Solution (x): {best_solution:.5f} | Best Fitness f(x): {best_fitness:.6f}")