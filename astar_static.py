import heapq

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(grid, start, goal):

    rows = len(grid)
    cols = len(grid[0])

    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    cost_so_far = {start: 0}

    while open_list:

        _, current = heapq.heappop(open_list)

        if current == goal:
            break

        x, y = current

        neighbors = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        for nx, ny in neighbors:

            if 0 <= nx < rows and 0 <= ny < cols:

                if grid[nx][ny] == 1:
                    continue

                new_cost = cost_so_far[current] + 1

                if (nx, ny) not in cost_so_far or new_cost < cost_so_far[(nx, ny)]:

                    cost_so_far[(nx, ny)] = new_cost
                    priority = new_cost + heuristic(goal, (nx, ny))

                    heapq.heappush(open_list, (priority, (nx, ny)))
                    came_from[(nx, ny)] = current

    return came_from
