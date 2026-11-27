board = [
    [1, 0, 0, 5, 0, 0, 4, 3, 0],
    [4, 7, 0, 1, 0, 2, 0, 5, 0],
    [0, 0, 0, 0, 0, 0, 2, 9, 1],
    [9, 0, 3, 4, 0, 0, 5, 8, 6],
    [6, 0, 0, 0, 5, 0, 0, 2, 0],
    [0, 5, 0, 0, 0, 0, 1, 7, 4],
    [3, 0, 5, 8, 0, 0, 9, 6, 2],
    [0, 2, 6, 3, 0, 9, 8, 0, 5],
    [8, 0, 0, 0, 5, 0, 0, 0, 0],
]


def printBoard(grid):
    for r in range(len(grid)):
        if r % 3 == 0 and r != 0:
            print("-" * 21)
        rowItems = []
        for c in range(len(grid)):
            if c % 3 == 0 and c != 0:
                rowItems.append("|")
            val = grid[r][c]
            rowItems.append(str(val) if val != 0 else ".")
        print(" ".join(rowItems))


allDigits = set(range(1, 10))


def createCandidates(grid):
    candidate = [
        [{grid[r][c]} if grid[r][c] else set(allDigits) for c in range(9)]
        for r in range(9)
    ]
    for r in range(9):
        for c in range(9):
            val = grid[r][c]
            if val == 0:
                continue
            for i in range(9):
                if i != c:
                    candidate[r][i].discard(val)
                if i != r:
                    candidate[i][c].discard(val)
            boxRStart = (r // 3) * 3
            boxCStart = (c // 3) * 3
            for br in range(boxRStart, boxRStart + 3):
                for bc in range(boxCStart, boxCStart + 3):
                    if (br, bc) != (r, c):
                        candidate[br][bc].discard(val)

    return candidate


if __name__ == "__main__":
    printBoard(board)
    canGrid = createCandidates(board)
    print("\nSample candidate counts (number of possible digits per cell):")
    for r in range(9):
        print([len(canGrid[r][c]) for c in range(9)])
