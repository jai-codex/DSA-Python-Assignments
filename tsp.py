from itertools import permutations

# Number of cities
n = int(input("Enter number of cities: "))

# Distance matrix
graph = []

print("Enter the distance matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

cities = list(range(1, n))

min_cost = float('inf')
best_path = []

# Try all possible paths
for path in permutations(cities):
    cost = 0
    current = 0

    for city in path:
        cost += graph[current][city]
        current = city

    cost += graph[current][0]  # Return to starting city

    if cost < min_cost:
        min_cost = cost
        best_path = (0,) + path + (0,)

print("\nShortest Path:", " -> ".join(map(str, best_path)))
print("Minimum Cost:", min_cost)