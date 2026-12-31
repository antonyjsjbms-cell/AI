from collections import deque

def neighbours(state):
    i = state.index(0)
    row, col = divmod(i, 3)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            s = list(state)
            j = r * 3 + c
            s[i], s[j] = s[j], s[i]
            yield tuple(s)

def solve(start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        for nxt in neighbours(state):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))
    return None

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)
goal  = (1, 2, 3,
         4, 5, 6,
         7, 8, 0)

path = solve(start, goal)
if path:
    for step, state in enumerate(path):
        print("Step", step)
        for i in range(0, 9, 3):
            print(*state[i:i+3])
        print()
    print("Solved in", len(path) - 1, "moves")
else:
    print("No solution")
