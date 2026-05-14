class ChessBoard:
    def __init__(self):
        self.board = self.initialize_board()

    def initialize_board(self):
        board = []
        for i in range(8):
            row = []
            for j in range(8):
                if i == 1:
                    row.append('P')
                elif i == 6:
                    row.append('p')
                elif i == 0:
                    if j in [0, 7]:
                        row.append('R')
                    elif j in [1, 6]:
                        row.append('N')
                    elif j in [2, 5]:
                        row.append('B')
                    elif j == 3:
                        row.append('Q')
                    elif j == 4:
                        row.append('K')
                elif i == 7:
                    if j in [0, 7]:
                        row.append('r')
                    elif j in [1, 6]:
                        row.append('n')
                    elif j in [2, 5]:
                        row.append('b')
                    elif j == 3:
                        row.append('q')
                    elif j == 4:
                        row.append('k')
                else:
                    row.append('-')
            board.append(row)
        return board

    def print_board(self):
        print('  a b c d e f g h')
        for i in range(8):
            print(i + 1, end=' ')
            for j in range(8):
                print(self.board[i][j], end=' ')
            print()

    def move_piece(self, start, end):
        start_x = ord(start[0]) - ord('a')
        start_y = int(start[1]) - 1
        end_x = ord(end[0]) - ord('a')
        end_y = int(end[1]) - 1
        piece = self.board[start_y][start_x]
        self.board[start_y][start_x] = '-'
        self.board[end_y][end_x] = piece

    def check_valid_move(self, start, end):
        start_x = ord(start[0]) - ord('a')
        start_y = int(start[1]) - 1
        end_x = ord(end[0]) - ord('a')
        end_y = int(end[1]) - 1
        piece = self.board[start_y][start_x]
        if piece == '-':
            return False
        if piece.isupper() and self.board[end_y][end_x].isupper():
            return False
        if piece.islower() and self.board[end_y][end_x].islower():
            return False
        if piece.upper() == 'P' and start_y == 1 and start_y + 2 == end_y:
            return True
        if piece.upper() == 'P' and start_y == 6 and start_y - 2 == end_y:
            return True
        if piece.upper() == 'K' and abs(start_x - end_x) <= 1 and abs(start_y - end_y) <= 1:
            return True
        if piece.upper() == 'Q' and (abs(start_x - end_x) == abs(start_y - end_y) or start_x == end_x or start_y == end_y):
            return True
        if piece.upper() == 'B' and abs(start_x - end_x) == abs(start_y - end_y):
            return True
        if piece.upper() == 'N' and (abs(start_x - end_x) == 2 and abs(start_y - end_y) == 1 or abs(start_x - end_x) == 1 and abs(start_y - end_y) == 2):
            return True
        if piece.upper() == 'R' and (start_x == end_x or start_y == end_y):
            return True
        return False

chess = ChessBoard()
chess.print_board()
while True:
    start = input("Enter start position (e.g. a2): ")
    end = input("Enter end position (e.g. a3): ")
    if chess.check_valid_move(start, end):
        chess.move_piece(start, end)
        chess.print_board()
    else:
        print("Invalid move")