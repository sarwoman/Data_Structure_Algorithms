# Graph representation using Adjacency Matrics

V = 4

mat = [[0]*V for _ in range(V)]

print(mat)

def add_edge_matrix(mat,i,j):

    mat[i][j] = 1   # Undirected Graph
    mat[j][i] = 1

def display_matrix(mat):

    for row in mat:
        print(row)

# Add edges to the graph

add_edge_matrix(mat,0,1)
add_edge_matrix(mat,0,2)
add_edge_matrix(mat,1,2)
add_edge_matrix(mat,2,3)

display_matrix(mat)


# Graph Representation using Adjacency List


def add_edge_adj(adj,i,j):

    adj[i].append(j) # Undirected Graph
    adj[j].append(i)


def display_adj_list(adj):

    for i in range(len(adj)):
        print(f"{i}: ",end=" ")

        for j in adj[i]:
            print(j,end=" ")

        print()


V = 4

adj = [[] for _ in range(V)]

add_edge_adj(adj,0,1)
add_edge_adj(adj,0,2)
add_edge_adj(adj,1,2)
add_edge_adj(adj,2,3)

display_adj_list(adj)
print(adj)

