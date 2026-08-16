# Function to solve Rat in a Maze

def solve_maze(maze, x, y, path):
    n = len(maze)

    # Destination reached
    if x == n - 1 and y == n - 1:
        path[x][y] = 1
        return True

    # Check if current cell is safe
    if x < n and y < n and maze[x][y] == 1:
        path[x][y] = 1

        # Move Down
        if solve_maze(maze, x + 1, y, path):
            return True

        # Move Right
        if solve_maze(maze, x, y + 1, path):
            return True

        # Backtrack
        path[x][y] = 0

    return False


# -------- Main Program --------

n = int(input("Enter size of maze: "))

maze = []

print("Enter maze (0 or 1):")
for i in range(n):
    row = list(map(int, input().split()))
    maze.append(row)

path = [[0] * n for _ in range(n)]

if solve_maze(maze, 0, 0, path):
    print("\nPath Found:")
    for row in path:
        print(row)
else:
    print("No Path Found")