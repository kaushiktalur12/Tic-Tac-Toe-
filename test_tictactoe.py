"""
Unit Tests for Tic-Tac-Toe Game and AI
Tests game logic, win conditions, and AI algorithm
"""

import unittest
from game import TicTacToe
from ai import TicTacToeAI


class TestTicTacToe(unittest.TestCase):
    """Test cases for the TicTacToe game class."""

    def setUp(self):
        """Set up a fresh game instance before each test."""
        self.game = TicTacToe()

    def test_initial_board_empty(self):
        """Test that the board starts empty."""
        self.assertTrue(all(cell == ' ' for cell in self.game.board))

    def test_valid_move(self):
        """Test that valid moves are accepted."""
        self.assertTrue(self.game.is_valid_move(0))
        self.assertTrue(self.game.is_valid_move(4))
        self.assertTrue(self.game.is_valid_move(8))

    def test_invalid_move_out_of_bounds(self):
        """Test that out-of-bounds moves are rejected."""
        self.assertFalse(self.game.is_valid_move(-1))
        self.assertFalse(self.game.is_valid_move(9))
        self.assertFalse(self.game.is_valid_move(10))

    def test_invalid_move_occupied(self):
        """Test that occupied positions cannot be played on."""
        self.game.make_move(0, 'X')
        self.assertFalse(self.game.is_valid_move(0))

    def test_make_move(self):
        """Test that moves are correctly placed on the board."""
        self.assertTrue(self.game.make_move(0, 'X'))
        self.assertEqual(self.game.board[0], 'X')
        self.assertTrue(self.game.make_move(4, 'O'))
        self.assertEqual(self.game.board[4], 'O')

    def test_cannot_move_twice_same_position(self):
        """Test that the same position cannot be played twice."""
        self.assertTrue(self.game.make_move(0, 'X'))
        self.assertFalse(self.game.make_move(0, 'O'))

    def test_get_available_moves(self):
        """Test that available moves are correctly identified."""
        available = self.game.get_available_moves()
        self.assertEqual(len(available), 9)
        
        self.game.make_move(0, 'X')
        self.game.make_move(4, 'O')
        available = self.game.get_available_moves()
        self.assertEqual(len(available), 7)
        self.assertNotIn(0, available)
        self.assertNotIn(4, available)

    def test_horizontal_win_top_row(self):
        """Test horizontal win detection in top row."""
        self.game.make_move(0, 'X')
        self.game.make_move(1, 'X')
        self.game.make_move(2, 'X')
        self.assertTrue(self.game.check_winner('X'))

    def test_horizontal_win_middle_row(self):
        """Test horizontal win detection in middle row."""
        self.game.make_move(3, 'O')
        self.game.make_move(4, 'O')
        self.game.make_move(5, 'O')
        self.assertTrue(self.game.check_winner('O'))

    def test_horizontal_win_bottom_row(self):
        """Test horizontal win detection in bottom row."""
        self.game.make_move(6, 'X')
        self.game.make_move(7, 'X')
        self.game.make_move(8, 'X')
        self.assertTrue(self.game.check_winner('X'))

    def test_vertical_win_left_column(self):
        """Test vertical win detection in left column."""
        self.game.make_move(0, 'O')
        self.game.make_move(3, 'O')
        self.game.make_move(6, 'O')
        self.assertTrue(self.game.check_winner('O'))

    def test_vertical_win_middle_column(self):
        """Test vertical win detection in middle column."""
        self.game.make_move(1, 'X')
        self.game.make_move(4, 'X')
        self.game.make_move(7, 'X')
        self.assertTrue(self.game.check_winner('X'))

    def test_vertical_win_right_column(self):
        """Test vertical win detection in right column."""
        self.game.make_move(2, 'O')
        self.game.make_move(5, 'O')
        self.game.make_move(8, 'O')
        self.assertTrue(self.game.check_winner('O'))

    def test_diagonal_win_top_left_to_bottom_right(self):
        """Test diagonal win (top-left to bottom-right)."""
        self.game.make_move(0, 'X')
        self.game.make_move(4, 'X')
        self.game.make_move(8, 'X')
        self.assertTrue(self.game.check_winner('X'))

    def test_diagonal_win_top_right_to_bottom_left(self):
        """Test diagonal win (top-right to bottom-left)."""
        self.game.make_move(2, 'O')
        self.game.make_move(4, 'O')
        self.game.make_move(6, 'O')
        self.assertTrue(self.game.check_winner('O'))

    def test_no_win_incomplete_line(self):
        """Test that incomplete lines are not wins."""
        self.game.make_move(0, 'X')
        self.game.make_move(1, 'X')
        self.assertFalse(self.game.check_winner('X'))

    def test_is_board_full(self):
        """Test board full detection."""
        self.assertFalse(self.game.is_board_full())
        
        # Fill the board
        for i in range(9):
            self.game.make_move(i, 'X' if i % 2 == 0 else 'O')
        
        self.assertTrue(self.game.is_board_full())

    def test_is_game_over_with_win(self):
        """Test that game is over when someone wins."""
        self.game.make_move(0, 'X')
        self.game.make_move(1, 'X')
        self.game.make_move(2, 'X')
        self.assertTrue(self.game.is_game_over())

    def test_is_game_over_with_draw(self):
        """Test that game is over when board is full (draw)."""
        # Set up a draw scenario
        moves = [0, 1, 3, 2, 4, 5, 6, 7, 8]
        for i, move in enumerate(moves):
            self.game.make_move(move, 'X' if i % 2 == 0 else 'O')
        
        self.assertTrue(self.game.is_game_over())

    def test_reset_board(self):
        """Test that board can be reset."""
        self.game.make_move(0, 'X')
        self.game.make_move(4, 'O')
        self.game.reset_board()
        
        self.assertTrue(all(cell == ' ' for cell in self.game.board))
        self.assertEqual(self.game.current_player, 'X')


class TestTicTacToeAI(unittest.TestCase):
    """Test cases for the TicTacToeAI class."""

    def setUp(self):
        """Set up a fresh game and AI instance before each test."""
        self.game = TicTacToe()
        self.ai = TicTacToeAI()

    def test_ai_initialization(self):
        """Test that AI is properly initialized."""
        self.assertEqual(self.ai.human_player, 'X')
        self.assertEqual(self.ai.ai_player, 'O')

    def test_evaluate_ai_win(self):
        """Test evaluation when AI wins."""
        self.game.make_move(0, 'O')
        self.game.make_move(4, 'O')
        self.game.make_move(8, 'O')
        
        score = self.ai.evaluate(self.game, 0)
        self.assertGreater(score, 0)

    def test_evaluate_human_win(self):
        """Test evaluation when human wins."""
        self.game.make_move(0, 'X')
        self.game.make_move(4, 'X')
        self.game.make_move(8, 'X')
        
        score = self.ai.evaluate(self.game, 0)
        self.assertLess(score, 0)

    def test_evaluate_draw(self):
        """Test evaluation when game is a draw."""
        self.game.make_move(0, 'X')
        self.game.make_move(1, 'O')
        self.game.make_move(2, 'X')
        self.game.make_move(3, 'O')
        self.game.make_move(4, 'X')
        self.game.make_move(5, 'O')
        self.game.make_move(6, 'O')
        self.game.make_move(7, 'X')
        self.game.make_move(8, 'X')
        
        score = self.ai.evaluate(self.game, 0)
        self.assertEqual(score, 0)

    def test_get_best_move_exists(self):
        """Test that AI can determine a best move."""
        move = self.ai.get_best_move(self.game)
        self.assertIsNotNone(move)
        self.assertTrue(0 <= move <= 8)

    def test_get_best_move_valid(self):
        """Test that AI suggests only valid moves."""
        move = self.ai.get_best_move(self.game)
        self.assertTrue(self.game.is_valid_move(move))

    def test_ai_blocks_winning_move(self):
        """Test that AI blocks opponent's winning move."""
        # Set up scenario where human is about to win
        self.game.make_move(0, 'X')
        self.game.make_move(1, 'X')
        # AI should block by playing at position 2
        move = self.ai.get_best_move(self.game)
        self.assertEqual(move, 2)

    def test_minimax_returns_valid_score(self):
        """Test that minimax returns reasonable scores."""
        score = self.ai.minimax(self.game, 0, True)
        # Score should be -10, 0, or 10 (possibly with depth modifier)
        self.assertIn(score, [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 
                              1, 2, 3, 4, 5, 6, 7, 8, 9, 10])


class TestGameScenarios(unittest.TestCase):
    """Test realistic game scenarios."""

    def setUp(self):
        """Set up a fresh game instance before each test."""
        self.game = TicTacToe()
        self.ai = TicTacToeAI()

    def test_ai_never_loses(self):
        """Test that AI never loses when playing with optimal strategy."""
        # Simulate multiple games where AI plays second
        for _ in range(3):
            self.game.reset_board()
            
            # Various human first moves
            moves = [0, 4, 8]
            for move in moves:
                self.game.reset_board()
                self.game.make_move(move, 'X')
                
                # Play until game ends
                while not self.game.is_game_over():
                    ai_move = self.ai.get_best_move(self.game)
                    self.game.make_move(ai_move, 'O')
                    
                    if self.game.is_game_over():
                        break
                    
                    # Random human move
                    available = self.game.get_available_moves()
                    if available:
                        self.game.make_move(available[0], 'X')
                
                # Check that AI didn't lose
                self.assertFalse(self.game.check_winner('X'), 
                                f"AI lost when human played first at position {move}")


if __name__ == '__main__':
    unittest.main()
