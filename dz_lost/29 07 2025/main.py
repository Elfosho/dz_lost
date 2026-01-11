
N = 8


moves = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]


board = [[-1 for _ in range(N)] for _ in range(N)]


def knight_tour(x, y, step):
    if step == N * N:
        return True

    for dx, dy in moves:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < N and 0 <= ny < N and board[nx][ny] == -1:
            board[nx][ny] = step
            if knight_tour(nx, ny, step + 1):
                return True
            board[nx][ny] = -1  # откат (backtracking)

    return False

start_x = int(input(f"Введите строку (0–{N-1}): "))
start_y = int(input(f"Введите столбец (0–{N-1}): "))

board[start_x][start_y] = 0

if knight_tour(start_x, start_y, 1):
    print("Путь коня найден:\n")
    for row in board:
        for cell in row:
            print(f"{cell:2}", end=" ")
        print()
else:
    print("Путь не найден")
