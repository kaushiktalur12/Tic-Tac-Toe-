"""
Minimax Algorithm for Tic-Tac-Toe AI Agent
Implements the Minimax algorithm with alpha-beta pruning optimization
"""

from game import TicTacToe


class TicTacToeAI:
    """AI agent using the Minimax algorithm to play optimally."""

    def __init__(self, depth=9):
        """
        Initialize the AI agent.
        
        Args:
            depth: Maximum depth for recursion (controls search depth)
        """
        self.depth = depth
        self.human_player = 'X'
        self.ai_player = 'O'

    def evaluate(self, game, depth):
        """
        Evaluate the terminal state of the game board.
        
        Args:
            game: The TicTacToe game instance
            depth: Current depth in the game tree
            
        Returns:
            Score: +10 if AI wins, -10 if human wins, 0 if draw
        """
        if game.check_winner(self.ai_player):
            return 10 - depth  # Prefer faster wins
        elif game.check_winner(self.human_player):
            return depth - 10  # Prefer slower losses
        else:
            return 0  # Draw

    def minimax(self, game, depth, is_maximizing, alpha=float('-inf'), beta=float('inf')):
        """
        Minimax algorithm with alpha-beta pruning.
        
        Args:
            game: The TicTacToe game instance
            depth: Current depth in the game tree
            is_maximizing: True if maximizing player's turn (AI), False if minimizing (Human)
            alpha: Alpha value for pruning
            beta: Beta value for pruning
            
        Returns:
            The best score for the current position
        """
        # Terminal state evaluation
        if game.is_game_over():
            return self.evaluate(game, depth)

        # Maximizing player (AI)
        if is_maximizing:
            max_eval = float('-inf')
            for move in game.get_available_moves():
                game.make_move(move, self.ai_player)
                eval_score = self.minimax(game, depth + 1, False, alpha, beta)
                game.board[move] = ' '  # Undo move
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break  # Beta cutoff
            return max_eval

        # Minimizing player (Human)
        else:
            min_eval = float('inf')
            for move in game.get_available_moves():
                game.make_move(move, self.human_player)
                eval_score = self.minimax(game, depth + 1, True, alpha, beta)
                game.board[move] = ' '  # Undo move
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break  # Alpha cutoff
            return min_eval

    def get_best_move(self, game):
        """
        Find the best move for the AI using the Minimax algorithm.
        
        Args:
            game: The TicTacToe game instance
            
        Returns:
            The position (0-8) of the best move for the AI
        """
        best_score = float('-inf')
        best_move = None

        for move in game.get_available_moves():
            game.make_move(move, self.ai_player)
            score = self.minimax(game, 0, False)
            game.board[move] = ' '  # Undo move

            if score > best_score:
                best_score = score
                best_move = move

        return best_move
