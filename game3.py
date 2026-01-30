import numpy as np
import pygame
import sys
import math
from enum import Enum

# -------------------------
# Configuration
# -------------------------
class GameConfig:
    """Configuration class for game settings"""
    def __init__(self):
        self.rows = 6
        self.columns = 7
        self.square_size = 100
        self.game_end_delay = 5000  # ms

# -------------------------
# Enums & Colors
# -------------------------
class Player(Enum):
    PLAYER1 = 1
    PLAYER2 = 2
    NONE = 0

class GameState(Enum):
    PLAYING = 0
    PLAYER1_WON = 1
    PLAYER2_WON = 2
    DRAW = 3

class Color:
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    YELLOW = (255, 255, 0)
    WHITE = (255, 255, 255)

# -------------------------
# Main Game Class
# -------------------------
class ConnectFourGame:

    # Main game class implementing Connect Four for two human players
    
    
    def __init__(self, config: GameConfig = GameConfig()):
        self.config = config
        self.board = self._create_board()
        self.game_state = GameState.PLAYING
        self.current_player = Player.PLAYER1
        self.screen = None
        self.font = None
        self.radius = int(config.square_size / 2 - 5)
        # ✅ Add width/height here so they exist before draw_board is called
        self.width = self.config.columns * self.config.square_size
        self.height = (self.config.rows + 1) * self.config.square_size
        
    def _create_board(self) -> np.ndarray:
        # Initialize an empty game board
        return np.zeros((self.config.rows, self.config.columns), dtype=int)
    
    def is_valid_location(self, column: int) -> bool:
        # Check if a column has available space
        if column < 0 or column >= self.config.columns:
            return False
        return self.board[self.config.rows - 1][column] == Player.NONE.value
    
    def get_next_open_row(self, column: int) -> int:
        # Find the next available row in a column
        for row in range(self.config.rows):
            if self.board[row][column] == Player.NONE.value:
                return row
        return -1  # Column is full
    
    def drop_piece(self, row: int, column: int, player: Player) -> None:
        # """Place a piece on the board"""
        self.board[row][column] = player.value
    
    def is_board_full(self) -> bool:
        # """Check if the board is completely filled"""
        return all(self.board[self.config.rows - 1][col] != Player.NONE.value 
                  for col in range(self.config.columns))
    
    def check_winning_move(self, player: Player) -> bool:
        # Check if the specified player has a winning position
        piece = player.value
        
        # Check horizontal locations
        for row in range(self.config.rows):
            for col in range(self.config.columns - 3):
                if all(self.board[row][col + i] == piece for i in range(4)):
                    return True
        
        # Check vertical locations
        for row in range(self.config.rows - 3):
            for col in range(self.config.columns):
                if all(self.board[row + i][col] == piece for i in range(4)):
                    return True
        
        # Check positively sloped diagonals
        for row in range(self.config.rows - 3):
            for col in range(self.config.columns - 3):
                if all(self.board[row + i][col + i] == piece for i in range(4)):
                    return True
        
        # Check negatively sloped diagonals
        for row in range(3, self.config.rows):
            for col in range(self.config.columns - 3):
                if all(self.board[row - i][col + i] == piece for i in range(4)):
                    return True
        
        return False
    
    def make_move(self, column: int) -> bool:
        # Make a move in the specified column, returns True if successful
        if not self.is_valid_location(column):
            return False
        
        row = self.get_next_open_row(column)
        self.drop_piece(row, column, self.current_player)
        
        # Check for win
        if self.check_winning_move(self.current_player):
            self.game_state = GameState.PLAYER1_WON if self.current_player == Player.PLAYER1 else GameState.PLAYER2_WON
        elif self.is_board_full():
            self.game_state = GameState.DRAW
        
        # Switch player
        self.current_player = Player.PLAYER2 if self.current_player == Player.PLAYER1 else Player.PLAYER1
        return True
    
    def print_board(self) -> None:
        # Print the board to console (flipped for correct orientation)
        print(np.flip(self.board, 0))
    
    def draw_board(self) -> None:
        """Draw the game board and pieces"""
        # Draw the board background
        for col in range(self.config.columns):
            for row in range(self.config.rows):
                pygame.draw.rect(
                    self.screen, 
                    Color.BLUE, 
                    (col * self.config.square_size, 
                     row * self.config.square_size + self.config.square_size, 
                     self.config.square_size, 
                     self.config.square_size)
                )
                pygame.draw.circle(
                    self.screen, 
                    Color.BLACK, 
                    (int(col * self.config.square_size + self.config.square_size / 2), 
                     int(row * self.config.square_size + self.config.square_size + self.config.square_size / 2)), 
                    self.radius
                )
        
        # Draw the pieces
        for col in range(self.config.columns):
            for row in range(self.config.rows):
                if self.board[row][col] == Player.PLAYER1.value:
                    pygame.draw.circle(
                        self.screen, 
                        Color.RED, 
                        (int(col * self.config.square_size + self.config.square_size / 2), 
                         self.height - int(row * self.config.square_size + self.config.square_size / 2)), 
                        self.radius
                    )
                elif self.board[row][col] == Player.PLAYER2.value:
                    pygame.draw.circle(
                        self.screen, 
                        Color.YELLOW, 
                        (int(col * self.config.square_size + self.config.square_size / 2), 
                         self.height - int(row * self.config.square_size + self.config.square_size / 2)), 
                        self.radius
                    )
        
        pygame.display.update()
    # ------------------------------------------------
    def draw_ui(self, mouse_x: int = 0) -> None:
        pygame.draw.rect(self.screen, Color.BLACK, (0, 0, self.width, self.config.square_size))
        
        if self.game_state == GameState.PLAYING:
            color = Color.RED if self.current_player == Player.PLAYER1 else Color.YELLOW
            pygame.draw.circle(
                self.screen, 
                color, 
                (mouse_x, int(self.config.square_size / 2)), 
                self.radius
            )
        #----------------------------------------------------------------
        # Display game status
        if self.game_state != GameState.PLAYING:
            if self.game_state == GameState.PLAYER1_WON:
                label = self.font.render("Player 1 wins!!", 1, Color.RED)
            elif self.game_state == GameState.PLAYER2_WON:
                label = self.font.render("Player 2 wins!!", 1, Color.YELLOW)
            else:  # Draw
                label = self.font.render("Game Draw!!", 1, Color.WHITE)
            self.screen.blit(label, (40, 10))
        
        pygame.display.update()
    
    def initialize_pygame(self) -> None:
        # Initialize pygame and create the game window
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Connect Four - Human vs Human")
        self.font = pygame.font.SysFont("monospace", 75)
    
    def run(self) -> None:
        """Main game loop"""
        self.initialize_pygame()
        self.print_board()
        self.draw_board()
        
        mouse_x = 0
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                if event.type == pygame.MOUSEMOTION:
                    mouse_x = event.pos[0]
                    self.draw_ui(mouse_x)
                
                if event.type == pygame.MOUSEBUTTONDOWN and self.game_state == GameState.PLAYING:
                    column = int(math.floor(mouse_x / self.config.square_size))
                    if self.make_move(column):
                        self.print_board()
                        self.draw_board()
            
            self.draw_ui(mouse_x)
            
            # Check if game has ended
            if self.game_state != GameState.PLAYING:
                pygame.time.wait(self.config.game_end_delay)
                pygame.quit()
                sys.exit()

# -------------------------
# Entry Point
# -------------------------
if __name__ == "__main__":
    config = GameConfig()
    game = ConnectFourGame(config)
    game.run()