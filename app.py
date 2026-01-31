"""
Flask Web Application for Tic-Tac-Toe AI Game
Provides REST API endpoints for game interaction
"""

from flask import Flask, render_template, jsonify, request
from game import TicTacToe
from ai import TicTacToeAI
import json

app = Flask(__name__)

# Store game instances for each session
games = {}
ais = {}


@app.route('/')
def index():
    """Serve the main game page."""
    return render_template('index.html')


@app.route('/api/new_game', methods=['POST'])
def new_game():
    """
    Create a new game session.
    
    Request JSON:
    {
        "game_id": "unique_session_id",
        "ai_first": true/false
    }
    """
    try:
        data = request.get_json()
        game_id = data.get('game_id', 'default')
        ai_first = data.get('ai_first', False)

        # Create new game
        game = TicTacToe()
        ai = TicTacToeAI()

        games[game_id] = game
        ais[game_id] = ai

        # Make AI's first move if AI starts
        if ai_first:
            ai_move = ai.get_best_move(game)
            game.make_move(ai_move, 'O')

        # Normalize board for frontend: use '' for empty cells
        board_out = [c if c in ('X', 'O') else '' for c in game.board]
        return jsonify({
            'status': 'success',
            'game_id': game_id,
            'board': board_out,
            'ai_first': ai_first,
            'message': 'Game started. ' + ('AI has made the first move!' if ai_first else 'Your turn!')
        }), 200

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400


@app.route('/api/game/<game_id>', methods=['GET'])
def get_game_state(game_id):
    """Get the current game state."""
    try:
        if game_id not in games:
            return jsonify({'status': 'error', 'message': 'Game not found'}), 404

        game = games[game_id]

        board_out = [c if c in ('X', 'O') else '' for c in game.board]
        return jsonify({
            'status': 'success',
            'board': board_out,
            'is_game_over': game.is_game_over(),
            'winner': 'X' if game.check_winner('X') else ('O' if game.check_winner('O') else None),
            'is_draw': game.is_board_full() and not game.check_winner('X') and not game.check_winner('O'),
            'available_moves': game.get_available_moves()
        }), 200

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400


@app.route('/api/move/<game_id>', methods=['POST'])
def make_move(game_id):
    """
    Make a player move and get AI response.
    
    Request JSON:
    {
        "position": 0-8
    }
    """
    try:
        if game_id not in games:
            return jsonify({'status': 'error', 'message': 'Game not found'}), 404

        data = request.get_json()
        position = data.get('position')

        if position is None:
            return jsonify({'status': 'error', 'message': 'Position is required'}), 400

        game = games[game_id]
        ai = ais[game_id]

        # Validate and make player move
        if not game.is_valid_move(position):
            return jsonify({
                'status': 'error',
                'message': f'Invalid move at position {position}'
            }), 400

        game.make_move(position, 'X')

        # Check if game is over
        if game.is_game_over():
            board_out = [c if c in ('X', 'O') else '' for c in game.board]
            return jsonify({
                'status': 'success',
                'board': board_out,
                'game_over': True,
                'winner': 'X' if game.check_winner('X') else ('O' if game.check_winner('O') else 'Draw'),
                'message': 'You won!' if game.check_winner('X') else "It's a draw!"
            }), 200

        # AI makes its move
        ai_move = ai.get_best_move(game)
        game.make_move(ai_move, 'O')

        # Check if game is over after AI move
        if game.is_game_over():
            board_out = [c if c in ('X', 'O') else '' for c in game.board]
            return jsonify({
                'status': 'success',
                'board': board_out,
                'game_over': True,
                'ai_move': ai_move,
                'winner': 'X' if game.check_winner('X') else ('O' if game.check_winner('O') else 'Draw'),
                'message': 'AI won!' if game.check_winner('O') else "It's a draw!"
            }), 200

        # Game continues
        board_out = [c if c in ('X', 'O') else '' for c in game.board]
        return jsonify({
            'status': 'success',
            'board': board_out,
            'game_over': False,
            'player_move': position,
            'ai_move': ai_move,
            'available_moves': game.get_available_moves(),
            'message': 'Your turn!'
        }), 200

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400


@app.route('/api/reset/<game_id>', methods=['POST'])
def reset_game(game_id):
    """Reset the current game."""
    try:
        if game_id not in games:
            return jsonify({'status': 'error', 'message': 'Game not found'}), 404

        games[game_id].reset_board()

        board_out = [c if c in ('X', 'O') else '' for c in games[game_id].board]
        return jsonify({
            'status': 'success',
            'board': board_out,
            'message': 'Game reset. Your turn!'
        }), 200

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'status': 'error', 'message': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'status': 'error', 'message': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
