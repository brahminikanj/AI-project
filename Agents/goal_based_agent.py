from collections import deque

# 1. Define the environment
environment = {
    "A": ["B", "C"],
    "B": ["A", "C", "D"],
    "C": ["A", "B", "E"],
    "D": ["B", "F"],
    "E": ["C", "F"],
    "F": ["D", "E"]
}

# 2. Define starting location and goal
location = "A"
goal = "F"

# 3. Initialize queue and visited set
queue = deque([[location]])
visited = set()

# 4. Breadth-First Search
while queue:
    path = queue.popleft()
    current = path[-1]

    # Check whether the goal is reached
    if current == goal:
        print("Goal reached!")
        print("Path:", path)
        print("Number of moves:", len(path) - 1)
        break

    # Avoid revisiting locations
    if current in visited:
        continue

    visited.add(current)

    # Explore neighboring locations
    for neighbor in environment[current]:
        if neighbor not in visited:
            new_path = path + [neighbor]
            queue.append(new_path)

else:
    print("No path found to the goal.")