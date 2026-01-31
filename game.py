"""
Tic-Tac-Toe Game Logic Moduledocker build -t tictactoe_ai .
Implements the core game mechanics for Tic-Tac-Toe
"""


class TicTacToe:
    """Represents a Tic-Tac-Toe game board and handles game logic."""

    def __init__(self):
        """Initialize an empty game board."""
        self.board = [' ' for _ in range(9)]  # 3x3 board represented as list
        self.current_player = 'X'  # Human player
        self.ai_player = 'O'  # AI player

    def print_board(self):
        """Display the current game board in a readable format."""
        print("\n")
        print(f" {self.board[0]} | {self.board[1]} | {self.board[2]}")
        print("---+---+---")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]}")
        print("---+---+---")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]}")
        print("\n")

    def print_positions(self):
        """Display the board with position numbers for user reference."""
        print("\nPosition mapping:")
        print(" 0 | 1 | 2")
        print("---+---+---")
        print(" 3 | 4 | 5")
        print("---+---+---")
        print(" 6 | 7 | 8")
        print("\n")

    def is_valid_move(self, position):
        """
        Check if a move is valid.
        
        Args:
            position: The board position (0-8) to place the mark
            
        Returns:
            True if the position is empty and within bounds, False otherwise
        """
        return 0 <= position <= 8 and self.board[position] == ' '

    def make_move(self, position, player):
        """
        Make a move on the board.
        
        Args:
            position: The board position (0-8) to place the mark
            player: The player making the move ('X' or 'O')
            
        Returns:
            True if the move was successful, False otherwise
        """
        if self.is_valid_move(position):
            self.board[position] = player
            return True
        return False

    def get_available_moves(self):
        """
        Get a list of available moves.
        
        Returns:
            List of available positions (indices where the board is empty)
        """
        return [i for i in range(9) if self.board[i] == ' ']

    def check_winner(self, player):
        """
        Check if a player has won the game.
        
        Args:
            player: The player to check for ('X' or 'O')
            
        Returns:
            True if the player has won, False otherwise
        """
        # Define winning combinations (rows, columns, diagonals)
        winning_combinations = [
            [0, 1, 2],  # Top row
            [3, 4, 5],  # Middle row
            [6, 7, 8],  # Bottom row
            [0, 3, 6],  # Left column
            [1, 4, 7],  # Middle column
            [2, 5, 8],  # Right column
            [0, 4, 8],  # Diagonal (top-left to bottom-right)
            [2, 4, 6],  # Diagonal (top-right to bottom-left)
        ]

        for combination in winning_combinations:
            if all(self.board[i] == player for i in combination):
                return True
        return False

    def is_board_full(self):
        """
        Check if the board is completely filled.
        
        Returns:
            True if no empty spaces remain, False otherwise
        """
        return ' ' not in self.board

    def is_game_over(self):
        """
        Check if the game has ended (win or draw).
        
        Returns:
            True if the game is over, False otherwise
        """
        return self.check_winner('X') or self.check_winner('O') or self.is_board_full()

    def reset_board(self):
        """Reset the game board to its initial empty state."""
        self.board = [' ' for _ in range(9)]
        self.current_player = 'X'
