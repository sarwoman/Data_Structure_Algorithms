n = 4

# create nested or 2D Array with '.' on each field

board = [['.']*n]*n


def isSafe(board,row,col,n):

    # Check horizontally safe

    for i in range(0,n):
        if board[row][i] == 'Q':
            return False
    
    # Check Vertically safe

    for i in range(0,n):
        if board[i][col] == 'Q':
            return False
        
    # Check Left Diagonal

    i = row
    j = col

    while(i>= 0 and j>= 0):
        if board[i][j] == 'Q':
            return False
        i -= 1
        j -= 1

    # Check Right Diagonal

    i = row
    j = col

    while(i>= 0 and j< n):
        if board[i][j] == 'Q':
            return False
        i -= 1
        j += 1

    return True


def n_queens(board,row,n):

    if row == n:
        return
    
    for j in range(0,n):

        if isSafe(board,row,j,n):
            print("OK")
            board[row][j] = 'Q'

            n_queens(board,row+1,n)
            print(board)
            board[row][j] = '.'


n_queens(board,0,n)

print(board)

