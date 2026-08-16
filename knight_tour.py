# Knight Tour using Stack (Simple)

# Possible moves of a knight
moves = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]

n = int(input("Enter board size (N): "))

board = [[0 for _ in range(n)] for _ in range(n)]
stack = []

# Starting position
x, y = 0, 0
board[x][y] = 1
stack.append((x, y))

while stack:
    x, y = stack[-1]
    moved = False

    for dx, dy in moves:
        nx, ny = x + dx, y + dy

        if 0 <= nx < n and 0 <= ny < n and board[nx][ny] == 0:
            board[nx][ny] = len(stack) + 1
            stack.append((nx, ny))
            moved = True
            break

    if not moved:
        stack.pop()

print("\nVisited Board:")

for row in board:
    print(row)