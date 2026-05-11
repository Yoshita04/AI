# N-Queens Problem using Branch and Bound and Backtracking

MAX = 20
N = int(input("Enter number of queens: "))

# Initialize board with 0s
board = [[0 for _ in range(N)] for _ in range(N)]

# Arrays to mark occupied columns and diagonals
column = [False] * MAX
leftDiagonal = [False] * (2 * MAX)
rightDiagonal = [False] * (2 * MAX)

def print_solution():
    for i in range(N):
        for j in range(N):
            print(board[i][j], end=" ")
        print()

def solve(row):
    # All queens placed successfully
    if row >= N:
        print_solution()
        return True

    # Try placing queen in each column
    for col in range(N):
        if (not column[col] and
            not leftDiagonal[row - col + N - 1] and
            not rightDiagonal[row + col]):

            # Place queen
            board[row][col] = 1
            column[col] = True
            leftDiagonal[row - col + N - 1] = True
            rightDiagonal[row + col] = True

            # Recur for next row
            if solve(row + 1):
                return True

            # Backtrack
            board[row][col] = 0
            column[col] = False
            leftDiagonal[row - col + N - 1] = False
            rightDiagonal[row + col] = False

    return False

# Start solving from row 0
if not solve(0):
    print("No solution exists")