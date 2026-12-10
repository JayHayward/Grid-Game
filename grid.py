# grid.py

import pygame


### import rules
from logic import reset, set_win_cons, check_winner, next_player
###


# Colors
GREY = (0x1a, 0x1a, 0x21)
BLUE= (0x38, 0x5a, 0x71)
BLACK = (0x22, 0x20, 0x22)
PINK = (0xff, 0x00, 0x90)
CYAN = (0x00, 0xff, 0xff)

# PURPLE = (0x80, 0x00, 0x80)
# ORANGE = (0xEB, 0x52, 0x04)
# GREEN = (0x93, 0xc4, 0x7d)


# Grid settings
GRID_SIZE = 3          # 5x5 cells
CELL_SIZE = 80          # pixels per cell
LINE_WIDTH = 2          # thickness of the separating lines

WINDOW_SIZE = GRID_SIZE * CELL_SIZE


class Shape:
    def __init__(self, color, size):
        self.color = color
        self.size = size

class Circle(Shape):
    # Circle class inherits the __init__ attirbutes of class Shape
    # When draw is called, color and size from __init__ are referenced
    def draw(self, surface, center):
        radius = self.size / 2
        pygame.draw.circle(
            surface = surface,
            color = self.color,
            center = center,
            radius = radius,
            width = 5
        )

class Square(Shape):
    def draw(self, surface, center):
        rect = pygame.Rect(0, 0, self.size, self.size)
        rect.center = center
        pygame.draw.rect(surface, self.color, rect, width=5)



def handle_click(event, board, cell_shapes, player, winner, win_conditions):
    x, y = event.pos                # the pixel coordinates of location of click
    col = x // CELL_SIZE            # coordinates converted to board cell
    row = y // CELL_SIZE

    if (col, row) in cell_shapes:   # if cell is filled
        return player, winner       # cell already taken, nothing changes

    idx = row * GRID_SIZE + col     # The identity of the cell (0-8)

    color = CYAN if player == 'p2' else PINK
    if player == 'p2':
        cell_shapes[(col, row)] = Square(color=color, size = 60)
    else:
        cell_shapes[(col, row)] = Circle(color=color, size = 60)

    board[idx] = player             # the cell identity in the board is a player mark

    winner = check_winner(board, win_conditions)    # returns player or None

    if winner is not None:              # winner is still None after winner check
        print(f'-- WINNER -- {winner}')
    elif '~' not in board:              # there is no empty cell and no winner
        winner = '-- DRAW --'
        print('-- DRAW --')
    else:
        player = next_player(player)    # swap player if no winner

    return player, winner


def main():
    pygame.init()           # initialize the game library
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))

    board, winner, player = reset()         # reset board and start game
    win_conditions = set_win_cons()         

    # dictionary of shapes currently in cells
    # key is coordinate tuple
    cell_shapes = {}


    running = True
    while running:          # while game is active
        # pygame.event is a built-in module to track external input
        for event in pygame.event.get():        
            if event.type == pygame.QUIT:   # when exit box is clicked
                running = False             # stop running
            elif event.type == pygame.MOUSEBUTTONDOWN:      # left click
                if event.button == 1 and winner is None:
                    # Do all the things with all the data when a click event is fired
                    player, winner = handle_click(event, board, cell_shapes, player, winner, win_conditions)


        # Draw grid 
        screen.fill(GREY)
        for i in range(1, GRID_SIZE):
            # vertical lines
            x = i * CELL_SIZE
            pygame.draw.line(screen, BLUE, (x, 0), (x, WINDOW_SIZE), LINE_WIDTH)
            # horizontal lines
            y = i * CELL_SIZE
            pygame.draw.line(screen, BLUE, (0, y), (WINDOW_SIZE, y), LINE_WIDTH)

        # Define the center all the shapes as they are drawn
        for (col, row), shape in cell_shapes.items():
            center_x = col * CELL_SIZE + CELL_SIZE // 2
            center_y = row * CELL_SIZE + CELL_SIZE // 2
            # Actuzally draw the shape once center is set
            shape.draw(screen, (center_x, center_y))

        # cell_shapes.itmes looks like:
        # [
        #     ((0, 0), <Circle object>),
        #     ((2, 3), <Square object>)
        # ]


        pygame.display.flip()

    pygame.quit()





if __name__ == "__main__":
    main()

