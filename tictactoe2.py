class TicTacToe:
    def __init__(self):
        self.board = [[' ' for i in range(3)] for j in range(3)]
        self.player='X'
    def print_board(self):
        for row in self.board:
            print(" | ".join(row))
    def is_draw(self,board=None):
        if board is None:
            board=self.board
        for row in board:
            if ' ' in row:
                return False
        return True

    def is_game_over(self,board=None):
        if board is None:
            board=self.board
        for row in board:
            if row.count(row[0])==len(row) and row[0]!=' ':
                return row[0]
        for col in zip(*board):
            if col.count(col[0])==len(col) and col[0]!=' ':
                return col[0]
        if board[0][0]==board[1][1]==board[2][2]!=' ':
            return board[0][0]
        if board[0][2]==board[1][1]==board[2][0]!=' ':
            return board[0][2]

        return False
    def dfs(self,board,depth,player):
        winner = self.is_game_over(board)
        if winner=='X':
            return {'score':10-depth}
        elif winner=='O':
            return {'score':depth-10}
        if self.is_draw(board):
            return {'score':0}

        is_max = player=='X'
        best = {'score':-float('inf') if is_max else float('inf')}
        symbol='X' if is_max else 'O'
        next_player = 'O' if is_max else 'X'

        for i in range(3):
            for j in range(3):
                if (board[i][j]==' '):
                    board[i][j]=symbol
                    result=self.dfs(board,depth+1,player)
                    board[i][j]=' '
                    if is_max and result['score']>best['score']:
                        best={'score':result['score'],'row':i,'col':j}
                    elif not is_max and result['score']<best['score']:
                        best={'score':result['score'],'row':i,'col':j}
        return best

    def play(self):
        while True:
            self.print_board()
            winner = self.is_game_over()
            if (winner):
                print("Game Over!")
                print(winner,"won")
                break
            elif (self.is_draw()):
                print("The game was a draw")
                break

            if (self.player=='X'):
                print("AI is making the move")
                best_move = self.dfs(self.board,0,'X')
                row=best_move['row']
                col=best_move['col']
                self.board[row][col]='X'
            else:
                while True:
                    try:
                        row = int(input("Enter the row"))
                        col = int(input("Enter the col"))

                        if (self.board[row][col]==' '):
                            self.board[row][col]='O'
                            break
                        print("Invalid Move")

                    except (ValueError,IndexError):
                        print("Invalid input")
            self.player='O' if self.player=='X' else 'X'
if (__name__=="__main__"):
    game=TicTacToe()
    game.play()
