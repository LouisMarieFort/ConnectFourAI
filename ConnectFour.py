



class ConnectFour():

    def __init__(self, player1, player2):
        self.board = [[0 for _ in range(12)] for _ in range(6)]
        self.players = [player1, player2]
        self.current_player = 0


    def make_move(self, column):
        for row in range(5, -1, -1):
            if self.board[row][column] == 0:
                self.board[row][column] = self.current_player + 1
                self.current_player = (self.current_player + 1) % 2
                return True
        return False
    

    def check_winner(self):
        if self.last_move is None:
            return 0
            
        row, col = self.last_move
        player = self.board[row][col]
        
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        
        for d_row, d_col in directions:
            count = 1
            
            r, c = row + d_row, col + d_col
            while 0 <= r < 6 and 0 <= c < 12 and self.board[r][c] == player:
                count += 1
                r += d_row
                c += d_col
                
            r, c = row - d_row, col - d_col
            while 0 <= r < 6 and 0 <= c < 12 and self.board[r][c] == player:
                count += 1
                r -= d_row
                c -= d_col
                
            if count >= 4:
                return player
                
        return 0
    

    def display_board(self):
        for row in self.board:
            print(' '.join(str(cell) for cell in row))
        print()