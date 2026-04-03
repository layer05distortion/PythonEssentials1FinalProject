# PROYECTO FINAL CURSO PYTHON
# TIC TAC TOE
from random import randrange

board = [['' for i in range(3)] for j in range(3)]

for i in range(3):
    board[0][i] = i + 1
for i in range(3):
    board[1][i] = i + 4
for i in range(3):
    board[2][i] = i + 7
        
board[1][1] = 'X'

def display_board(board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.
    
    print(' +-------+-------+-------+\n',
          '|       |       |       |\n',
          '|  ', board[0][0],'  |  ',board[0][1],'  |  ',board[0][2],'  |\n',
          '|       |       |       |\n',
          '+-------+-------+-------+\n',
          '|       |       |       |\n',
          '|  ',board[1][0],'  |  ',board[1][1],'  |  ',board[1][2],'  |\n',
          '|       |       |       |\n',
          '+-------+-------+-------+\n',
          '|       |       |       |\n',
          '|  ',board[2][0],'  |  ',board[2][1],'  |  ',board[2][2],'  |\n',
          '|       |       |       |\n',
          '+-------+-------+-------+\n')

def enter_move(board):
    # The function accepts the board's current status, asks the user about their move, 
    # checks the input, and updates the board according to the user's decision.
    while True:
        try:
            move = int(input("Your move: "))
            
            for i in range(len(board)):
                for j in range(len(board[i])):
                    if board[i][j] == move:
                        board[i][j] = 'O'
                        return

            print("That spot is already taken or it doesn't exist!")
        except:
            print("Enter a valid number!!")
    
def make_list_of_free_fields(board):
    # The function browses the board and builds a list of all the free squares; 
    # the list consists of tuples, while each tuple is a pair of row and column numbers.
    free_squares = []
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] not in('X', 'O'):
                free_squares.append((i, j))

    return free_squares


def victory_for(board, sign):
    # The function analyzes the board's status in order to check if 
    # the player using 'O's or 'X's has won the game
    
    for i in range(3):
        if sign == board[i][0] == board[i][1] == board[i][2]:
            print(sign, "wins!")
            return False
    
    for i in range(3):
        if sign == board[0][i] == board[1][i] == board[2][i]:
            print(sign, "wins!")
            return False
        
    if sign == board[0][0] == board[1][1] == board[2][2]:
        print(sign, "wins!")
        return False
    if sign == board[2][0] == board[1][1] == board[0][2]:
        print(sign, "wins!")
        return False

    return True

def draw_move(board):
    # The function draws the computer's move and updates the board.
    print("Opponent move: ")
    while True:
        pc_move = randrange(1,10)
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == pc_move:
                    board[i][j] = 'X'
                    return

print("Opponent move: ")
display_board(board)
verif = True
while verif:
    enter_move(board)
    verif = victory_for(board, 'O')
    display_board(board)
    if not verif:
        break
    draw_move(board)
    verif = victory_for(board, 'X')
    display_board(board)
    if not verif:
        break
    
    if make_list_of_free_fields(board) == []:
        print("DRAW!!")
        break
    

    

