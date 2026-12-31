from itertools import permutations
cost = [[0, 10, 15],
        [10, 0, 20],
        [15, 20, 0]]
best = 999
for p in permutations([1, 2]):
    total = cost[0][p[0]] + cost[p[0]][p[1]] + cost[p[1]][0]
    if total < best:
        best = total
print("Minimum Cost:", best)