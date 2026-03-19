from dijkstra_india import dijkstra, get_india_graph
from grid_generator import generate_grid
from astar_static import astar
from dynamic_dstar_lite import dynamic_replan

# -------- Dijkstra --------
graph = get_india_graph()
distances = dijkstra(graph, "Delhi")

print("Shortest distances from Delhi:")
for city, dist in distances.items():
    print(city, ":", dist)

# -------- A* Static --------
grid = generate_grid(size=20, density=0.2)
start = (0, 0)
goal = (19, 19)

came_from = astar(grid, start, goal)

print("\nStatic Path Computed")

# -------- Dynamic --------
dynamic_obstacles = [(10,10), (11,10), (12,10)]

path = dynamic_replan(grid, start, goal, dynamic_obstacles)

print("\nDynamic Path Length:", len(path))
