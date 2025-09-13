def min_energy_path(energy_matrix: list[list[int]]) -> int:
    m, n = len(energy_matrix), len(energy_matrix[0])
    dp = [[0] * m for _ in range(n)]
    parent_steps = [[(None, None)] * m for _ in range(n)]

    dp[0][0] = energy_matrix[0][0]

    # line
    for j in range(1, m):
        dp[0][j] = dp[0][j - 1] + energy_matrix[0][j]
        parent_steps[0][j] = (0, j-1)

    # column
    for i in range(1, n):
        dp[i][0] = dp[i - 1][0] + energy_matrix[i][0]
        parent_steps[i][0] = (i - 1, 0)

    for i in range(1, n):
        for j in range(1, m):
            choices = [
                (dp[i - 1][j], (i - 1, j)),
                (dp[i][j - 1], (i, j - 1)),
            ]
            min_val, min_parent = min(choices, key=lambda x: x[0])
            dp[i][j] = energy_matrix[i][j] + min_val
            parent_steps[i][j] = min_parent

    path = []
    i, j = n - 1, m - 1

    while (i, j) != (None, None):
        path.append((i, j))
        i, j = parent_steps[i][j]

    path = set(path[::-1])

    visual = []

    for i in range(n):
        row = []
        for j in range(m):
            if (i, j) in path:
                row.append(f"*{energy_matrix[i][j]}*")
            else:
                row.append(f" {energy_matrix[i][j]} ")
        visual.append(row)

    return dp[n-1][m-1], visual


if __name__ == '__main__':
    energy_matrix = [
        [4, 7, 8, 6],
        [6, 7, 3, 9],
        [3, 8, 1, 2],
        [7, 1, 7, 3]
    ]
    # energy_matrix = [
    #     [4, 7],
    #     [6, 7],
    # ]
    min_energy, visual = min_energy_path(energy_matrix)

    for row in visual:
        print(" ".join(row))
