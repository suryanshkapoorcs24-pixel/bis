import random, math

# 1. Define the Problem: City coordinates
cities = [(0, 0), (1, 5), (4, 2), (6, 6), (8, 3)]
N = len(cities)
dist = [[math.dist(cities[i], cities[j]) for j in range(N)] for i in range(N)]

# 2. Initialize Parameters
NUM_ANTS, MAX_ITER = 10, 50
ALPHA, BETA, RHO = 1.0, 2.0, 0.5
pheromone = [[1.0] * N for _ in range(N)]
best_tour, best_len = None, float('inf')
initial_tour, initial_len = None, None

# 5. Iterate
for it in range(MAX_ITER):
    all_tours = []
    # 3. Construct Solutions
    for _ in range(NUM_ANTS):
        tour = [random.randint(0, N - 1)]
        while len(tour) < N:
            curr = tour[-1]
            unvisited = [c for c in range(N) if c not in tour]
            probs = [(pheromone[curr][c] ** ALPHA) * ((1.0 / dist[curr][c]) ** BETA) for c in unvisited]
            next_city = random.choices(unvisited, weights=probs, k=1)[0]
            tour.append(next_city)
        
        length = sum(dist[tour[i]][tour[(i + 1) % N]] for i in range(N))
        all_tours.append((tour, length))
        if length < best_len:
            best_tour, best_len = tour, length

    if it == 0:
        initial_tour, initial_len = best_tour[:], best_len

    # 4. Update Pheromones
    pheromone = [[p * (1 - RHO) for p in row] for row in pheromone]
    for tour, length in all_tours:
        for i in range(N):
            a, b = tour[i], tour[(i + 1) % N]
            pheromone[a][b] += 1.0 / length
            pheromone[b][a] += 1.0 / length

# 6. Output the Best Solution
print("=== ANT COLONY OPTIMIZATION (ACO) ===")
print(f"Scenario      : TSP with {N} Cities {cities} | Ants: {NUM_ANTS}")
print(f"Initial State : Tour = {initial_tour} | Distance = {initial_len:.4f}")
print(f"Final State   : Tour = {best_tour} | Distance = {best_len:.4f}\n")