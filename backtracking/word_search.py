
def word_search(board,word):

    path = set()
    rows = len(board)
    cols = len(board[0])

    def backtrack(row,col,i):

        if i == len(word):
            return True

        if not (0<=row<=rows and 0<=col<=cols):
            return False

        if (row,col) in path and board[row][col]!=word[i]:
            return False

        path.add((row,col))

        for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            if backtrack(row+dr,col+dc,i+1):
                return True
        path.remove((row,col))

    for r in range(rows):
        for c in range(cols):
            if backtrack(r,c,0):
                return True

    return False


if __name__ == '__main__':
    board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
]

word = "SEEM"

print(word_search(board,word))