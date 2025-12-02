n = int(input("Enter number of nodes: "))
graph = []
print("Enter cost matrix (use 999 for no link):")
for i in range(n):
    graph.append(list(map(int, input().split())))   


dist = [row[:] for row in graph]
print(dist)
next_hop = [[j for j in range(n)] for i in range(n)]
print(next_hop)

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][j] > dist[i][k] + dist[k][j]:
                dist[i][j] = dist[i][k] + dist[k][j]
                next_hop[i][j] = next_hop[i][k]

print("\nFinal distance vector tables:")
for i in range(n):
    print(f"\nRouter {i+1}:")
    for j in range(n):
        print(f"To node {j+1}: cost = {dist[i][j]}, next hop = {next_hop[i][j]+1}")




