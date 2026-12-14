import random

# 1. Define the Problem: Minimize f(x) = x^2 (Global minimum is 0 at x = 0)
def objective_function(x):
    return x ** 2

# 2. Initialize Parameters
GRID_SIZE = 5          # 5x5 grid = 25 cells
MAX_ITERATIONS = 30
SEARCH_BOUNDS = (-10, 10)

# Helper function to get Von Neumann neighbors (Up, Down, Left, Right)
def get_neighbors(grid, r, c):
    neighbors = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        nr, nc = (r + dr) % GRID_SIZE, (c + dc) % GRID_SIZE
        neighbors.append(grid[nr][nc])
    return neighbors

# Helper function to visually display the entire grid
def print_grid(grid, title):
    print(f"\n--- {title} ---")
    for row in grid:
        print("  ".join(f"{val:7.3f}" for val in row))

# 3. Initialize Population
grid = [
    [random.uniform(*SEARCH_BOUNDS) for _ in range(GRID_SIZE)]
    for _ in range(GRID_SIZE)
]

best_solution = None
best_fitness = float('inf')

print("==========================================")
print("   PARALLEL CELLULAR ALGORITHM (PCA)      ")
print("==========================================")
print(f"Grid Size: {GRID_SIZE}x{GRID_SIZE} ({GRID_SIZE**2} cells)")
print(f"Search Bounds: {SEARCH_BOUNDS}")
print(f"Target: Minimize f(x) = x^2 (Optimal x = 0.0)")

# Show initial state
print_grid(grid, "INITIAL GRID POSITIONS (Iteration 0)")
print("\n--- EVOLUTION PROGRESS ---")

# 6. Iterate through generations
for iteration in range(1, MAX_ITERATIONS + 1):
    total_fitness = 0.0
    improvements_this_round = 0
    
    # 4. Evaluate Fitness
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            fitness = objective_function(grid[r][c])
            total_fitness += fitness
            
            if fitness < best_fitness:
                best_fitness = fitness
                best_solution = grid[r][c]
                improvements_this_round += 1

    avg_fitness = total_fitness / (GRID_SIZE ** 2)

    # Print detailed log every 5 iterations (plus iteration 1)
    if iteration == 1 or iteration % 5 == 0:
        status = f" (+{improvements_this_round} new best!)" if improvements_this_round > 0 else ""
        print(f"Iter {iteration:02d} | Best x: {best_solution:8.5f} | Best f(x): {best_fitness:9.6f} | Grid Avg f(x): {avg_fitness:8.4f}{status}")

    # Show a snapshot of the grid halfway through
    if iteration == MAX_ITERATIONS // 2:
        print_grid(grid, f"MID-RUN GRID SNAPSHOT (Iteration {iteration})")
        print()

    # 5. Update States based on neighbors
    new_grid = [[0.0] * GRID_SIZE for _ in range(GRID_SIZE)]
    
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            neighbors = get_neighbors(grid, r, c)
            best_neighbor = min(neighbors, key=objective_function)
            
            # Move toward the best neighbor + small random noise
            step = 0.5 * (best_neighbor - grid[r][c])
            noise = random.uniform(-0.05, 0.05)
            new_grid[r][c] = grid[r][c] + step + noise
            
    grid = new_grid

# Show final state
print_grid(grid, f"FINAL GRID POSITIONS (Iteration {MAX_ITERATIONS})")

# 7. Output the Best Solution
print("\n==========================================")
print("              FINAL RESULTS               ")
print("==========================================")
print(f"Best Cell Position (x) : {best_solution:.8f}")
print(f"Best Fitness f(x)      : {best_fitness:.8f}")
print(f"Distance from Optimal  : {abs(0.0 - best_solution):.8f}")
print("==========================================")