def adjacency_list_to_matrix(adj):
    size = len(adj)
    matrix = []

    for i in range(size):
        row = [0] * size

        for j in adj[i]:
            row[j] = 1

        matrix.append(row)

    return matrix


adjacency_list_to_matrix({0: [1, 2], 1: [2], 2: [0, 3], 3: [2]})
