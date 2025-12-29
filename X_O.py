class Cell:

    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.value = '.'

    def is_free(self):
        if self.value == '.':
            return True
        else:
            return False
        
    def set_value(self, symbol):
        if self.is_free():
            self.value = symbol
            return True
        return False
    
    def __str__(self):
        return self.value
    
        
class Board:
    def __init__(self):
        self.cells = [[Cell(x, y) for y in range(3)] for x in range(3)]

    def __str__(self):
        return '\n'.join(' '.join(str(cell) for cell in row) for row in self.cells)
    
    def check_winner(self):

        for row in self.cells:
            if row[0].value == row[1].value == row[2].value != '.':
                return f'Հաղթեց {row[0].value} սիմվոլով խաղացողը :)'
            
        for col in range(3):
            if self.cells[0][col].value == self.cells[1][col].value == self.cells[2][col].value != '.':
                return f'Հաղթեց {self.cells[0][col].value} սիմվոլով խաղացողը :)'
            
        if self.cells[0][0].value == self.cells[1][1].value == self.cells[2][2].value != '.':
            return f'Հաղթեց {self.cells[0][0].value} սիմվոլով խաղացողը :)'
        
        if self.cells[0][2].value == self.cells[1][1].value == self.cells[2][0].value != '.':
            return f'Հաղթեց {self.cells[0][2].value} սիմվոլով խաղացողը ։)'

class Player:

    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol
        self.last_move = None 

    def make_move(self, board, row, col):
        cell = board.cells[row][col]
        if cell.set_value(self.symbol):
            self.last_move = cell
            return True
        return False


board = Board()
player1 = Player("Meri", "X")
player2 = Player("Ani", "O")

player1.make_move(board, 1, 1)
player2.make_move(board, 0, 0)
player1.make_move(board, 0, 2)
player2.make_move(board, 2, 0)
player1.make_move(board, 1, 0)
player2.make_move(board, 1, 2)
player1.make_move(board, 0, 1)
player2.make_move(board, 2, 2)
player1.make_move(board, 2, 1)

print(board)
print(board.check_winner())

