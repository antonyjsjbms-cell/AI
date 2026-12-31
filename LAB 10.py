graph = {'A': {'B': 1, 'C': 4},'B': {'D': 2, 'E': 5},'C': {'D': 1},'D': {'E': 3},'E': {}}

h = {'A': 5, 'B': 4, 'C': 3, 'D': 2, 'E': 0}
open_list = [(5, 0, 'A')]
visited = []

while open_list:
    open_list.sort()
    f, cost, node = open_list.pop(0)
    if node == 'E':
        print("Goal reached, Cost:", cost)
        break
    if node not in visited:
        visited.append(node)
        for next_node in graph[node]:
            new_cost = cost + graph[node][next_node]
            new_f = new_cost + h[next_node]
            open_list.append((new_f, new_cost, next_node))