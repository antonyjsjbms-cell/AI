from collections import deque

A, B, TARGET = 4, 3, 2

def next_states(a, b):
    t1 = min(a, B - b)       
    t2 = min(b, A - a)       
    return [(A, b), (a, B), (0, b), (a, 0),
            (a - t1, b + t1), (a + t2, b - t2)]

def solve():
    queue = deque([[(0, 0)]])
    visited = {(0, 0)}
    while queue:
        path = queue.popleft()
        a, b = path[-1]
        if a == TARGET:
            return path
        for state in next_states(a, b):
            if state not in visited:
                visited.add(state)
                queue.append(path + [state])
    return None

path = solve()
if path:
    print("(4L jug, 3L jug)")
    for state in path:
        print(state)
else:
    print("No solution")
