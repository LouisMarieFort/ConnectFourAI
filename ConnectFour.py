import math
import time



class ConnectFour():

    def __init__(self, player1, player2):
        self.board = [[0 for _ in range(12)] for _ in range(6)]
        self.players = [player1, player2]
        self.current_player = 0
        self.history = []


    def get_valid_moves(self):
        return [col for col in range(12) if self.board[0][col] == 0]


    def make_move(self, column):
        for row in range(5, -1, -1):
            if self.board[row][column] == 0:
                self.board[row][column] = self.current_player + 1
                self.history.append((row, column))
                self.current_player = (self.current_player + 1) % 2
                return True
        return False
    

    def undo_move(self):
        if not self.history:
            return False
        row, col = self.history.pop()
        self.board[row][col] = 0
        self.current_player = (self.current_player + 1) % 2
        return True
    

    def is_draw(self):
        return (len(self.history) == 42)
    

    def check_winner(self):
        if not self.history:
            return 0
            
        row, col = self.history[-1] 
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
            print(' '.join(f"{cell:2}" for cell in row))
        print("-" * 35)
        print(' '.join(f"{i:2}" for i in range(12)))
        print()


class TimeoutException(Exception):
    pass



def evaluate_window(window, piece):
    score = 0
    opponent_piece = 2 if piece == 1 else 1

    ai_count = window.count(piece)
    empty_count = window.count(0)
    opp_count = window.count(opponent_piece)

    if ai_count == 4:
        score += 100000
    elif ai_count == 3 and empty_count == 1:
        score += 100
    elif ai_count == 2 and empty_count == 2:
        score += 10

    if opp_count == 4:
        score -= 100000
    elif opp_count == 3 and empty_count == 1:
        score -= 80

    return score


def evaluate_board(game):
    winner = game.check_winner()
    if winner == 1:
        return 1000000
    elif winner == 2:
        return -1000000

    score = 0
    piece = 1
    board = game.board
    
    center_col_5 = [board[row][5] for row in range(6)]
    center_col_6 = [board[row][6] for row in range(6)]
    score += center_col_5.count(piece) * 3
    score += center_col_6.count(piece) * 3

    for row in range(6):
        row_array = board[row]
        for col in range(12 - 3):
            window = row_array[col:col+4]
            score += evaluate_window(window, piece)

    for col in range(12):
        col_array = [board[row][col] for row in range(6)]
        for row in range(6 - 3):
            window = col_array[row:row+4]
            score += evaluate_window(window, piece)

    for row in range(6 - 3):
        for col in range(12 - 3):
            window = [board[row + i][col + i] for i in range(4)]
            score += evaluate_window(window, piece)

    for row in range(6 - 3):
        for col in range(12 - 3):
            window = [board[row + 3 - i][col + i] for i in range(4)]
            score += evaluate_window(window, piece)

    return score


def Terminal_Test(matrix):
    for r in range(6):
        for c in range(12):
            p = matrix[r][c]
            if p != 0:
                if c <= 8 and all(matrix[r][c+i] == p for i in range(4)): return True
                if r <= 2 and all(matrix[r+i][c] == p for i in range(4)): return True
                if r >= 3 and c <= 8 and all(matrix[r-i][c+i] == p for i in range(4)): return True
                if r <= 2 and c <= 8 and all(matrix[r+i][c+i] == p for i in range(4)): return True
    
    return sum(1 for row in matrix for cell in row if cell != 0) >= 42


def minimax(game, depth, alpha, beta, maximizing_player, start_time, time_limit=9.5):
    if time.time() - start_time > time_limit:
        raise TimeoutException()

    is_terminal = game.check_winner() != 0 or game.is_draw()
    if depth == 0 or is_terminal:
        return evaluate_board(game)

    valid_moves = game.get_valid_moves()

    if maximizing_player:
        max_eval = -math.inf
        for col in valid_moves:
            game.make_move(col)
            try:
                eval_score = minimax(game, depth - 1, alpha, beta, False, start_time, time_limit)
            except TimeoutException:
                game.undo_move()
                raise 
            game.undo_move()

            max_eval = max(max_eval, eval_score)
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return max_eval

    else:
        min_eval = math.inf
        for col in valid_moves:
            game.make_move(col)
            try:
                eval_score = minimax(game, depth - 1, alpha, beta, True, start_time, time_limit)
            except TimeoutException:
                game.undo_move()
                raise
            game.undo_move()

            min_eval = min(min_eval, eval_score)
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval
    

def IA_Decision(matrix):
    game = ConnectFour("AI", "Human")
    pieces = 0
    
    for r in range(6):
        for c in range(12):
            if matrix[r][c] == 1:
                game.board[r][c] = 1
                pieces += 1
            elif matrix[r][c] == -1:
                game.board[r][c] = 2
                pieces += 1
            else:
                game.board[r][c] = 0
                
    game.history = [(0, 0)] * pieces
    game.current_player = 0

    start_time = time.time()
    time_limit = 9.86
    valid_moves = game.get_valid_moves()
    
    if not valid_moves:
        return -1
        
    best_col_overall = valid_moves[0] 
    depth = 1

    while True:
        try:
            best_score = -math.inf
            best_col_current_depth = best_col_overall
            
            for col in valid_moves:
                game.make_move(col)
                score = minimax(game, depth - 1, -math.inf, math.inf, False, start_time, time_limit)
                game.undo_move()

                if score > best_score:
                    best_score = score
                    best_col_current_depth = col

            best_col_overall = best_col_current_depth
            
            if best_score >= 100000:
                break
                
            depth += 1

        except TimeoutException:
            break

    return best_col_overall


def play_game():
    game = ConnectFour("Human", "AI")
    
    while True:
        game.display_board()
        
        winner = game.check_winner()
        if winner != 0:
            print(f"Player {winner} wins!")
            break
        if game.is_draw():
            print("Draw!")
            break

        if game.current_player == 0:
            valid_moves = game.get_valid_moves()
            col = -1
            while col not in valid_moves:
                try:
                    col = int(input(f"Choose a column {valid_moves}: "))
                except ValueError:
                    pass
            game.make_move(col)
        else:
            matrix = []
            for r in range(6):
                row_data = []
                for c in range(12):
                    if game.board[r][c] == 2:
                        row_data.append(1)
                    elif game.board[r][c] == 1:
                        row_data.append(-1)
                    else:
                        row_data.append(0)
                matrix.append(row_data)

            t0 = time.time()
            col = IA_Decision(matrix)
            t1 = time.time()
            
            print(f"AI response time: {t1 - t0:.3f} seconds\n")
            print(f"--> The AI played in column: {col}\n")
            game.make_move(col)



if __name__ == "__main__":
    play_game()