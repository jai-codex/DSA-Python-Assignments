# Process Scheduling using Max Heap

import heapq

# Max Heap (using negative priority)
heap = []

n = int(input("Enter number of processes: "))

for i in range(n):
    pid = input(f"Enter Process ID {i+1}: ")
    priority = int(input("Enter Priority: "))

    # Push negative priority because heapq is a Min Heap
    heapq.heappush(heap, (-priority, pid))

print("\nProcess Execution Order:")

while heap:
    priority, pid = heapq.heappop(heap)
    print(f"Process: {pid}  Priority: {-priority}")