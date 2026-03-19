from astar_static import astar

def dynamic_replan(grid, start, goal, dynamic_obstacles):

    current = start

    path = []

    while current != goal:

        came_from = astar(grid, current, goal)

        if goal not in came_from:
            print("No path found!")
            return path

        temp = goal
        local_path = []

        while temp != current:
            local_path.append(temp)
            temp = came_from[temp]

        local_path.reverse()

        for step in local_path:

            if step in dynamic_obstacles:
                grid[step[0]][step[1]] = 1
                break

            path.append(step)
            current = step

            if current == goal:
                return path

    return path
