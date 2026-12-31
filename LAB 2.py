N = 8

def is_safe(queens, row, col):
    for r, c in enumerate(queens):
        if c == col or abs(row - r) == abs(col - c):
            return False
    return True

def solve(queens):
    row = len(queens)
    if row == N:
        return True
    for col in range(N):
        if is_safe(queens, row, col):
            queens.append(col)
            if solve(queens):
                return True
            queens.pop()      # backtrack
    return False

queens = []
if solve(queens):
    for col in queens:
        print(" ".join("Q" if i == col else "." for i in range(N)))
else:
    print("No solution")
