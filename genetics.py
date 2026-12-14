import random


# 1. Define the Problem (Objective Function to Maximize)
def fitness_function(x: float) -> float:
    return -((x - 3) ** 2) + 10


# 2. Initialize Parameters
POPULATION_SIZE = 20
GENERATIONS = 50
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1
BOUNDS = (-10.0, 10.0)


# 3. Create Initial Population
def initialize_population(size: int, bounds: tuple[float, float]) -> list[float]:
    return [random.uniform(bounds[0], bounds[1]) for _ in range(size)]


# 4. Selection (Tournament Selection)
def select_parent(
    population: list[float], fitness_scores: list[float], k: int = 3
) -> float:
    selected_indices = random.sample(range(len(population)), k)
    best_index = max(selected_indices, key=lambda idx: fitness_scores[idx])
    return population[best_index]


# 5. Crossover (Arithmetic Crossover)
def crossover(
    parent1: float, parent2: float, rate: float
) -> tuple[float, float]:
    if random.random() < rate:
        alpha = random.random()
        child1 = alpha * parent1 + (1 - alpha) * parent2
        child2 = alpha * parent2 + (1 - alpha) * parent1
        return child1, child2
    return parent1, parent2


# 6. Mutation (Gaussian Mutation)
def mutate(
    individual: float, rate: float, bounds: tuple[float, float]
) -> float:
    if random.random() < rate:
        individual += random.gauss(0, 1)
        # Keep within mathematical bounds
        individual = max(bounds[0], min(bounds[1], individual))
    return individual


# Main Genetic Algorithm Process
def run_genetic_algorithm() -> tuple[float, float]:
    population = initialize_population(POPULATION_SIZE, BOUNDS)

    for generation in range(GENERATIONS):
        # Evaluate Fitness
        fitness_scores = [fitness_function(ind) for ind in population]

        new_population = []
        while len(new_population) < POPULATION_SIZE:
            # Selection
            parent1 = select_parent(population, fitness_scores)
            parent2 = select_parent(population, fitness_scores)

            # Crossover
            child1, child2 = crossover(parent1, parent2, CROSSOVER_RATE)

            # Mutation
            child1 = mutate(child1, MUTATION_RATE, BOUNDS)
            child2 = mutate(child2, MUTATION_RATE, BOUNDS)

            new_population.extend([child1, child2])

        # Maintain exact population size
        population = new_population[:POPULATION_SIZE]

    # Final Evaluation & Output Best Solution
    final_fitness = [fitness_function(ind) for ind in population]
    best_idx = max(range(len(population)), key=lambda i: final_fitness[i])

    return population[best_idx], final_fitness[best_idx]


if __name__ == "__main__":
    best_x, max_val = run_genetic_algorithm()
    print(f"Optimal x: {best_x:.4f}")
    print(f"Maximum f(x): {max_val:.4f}")