 
"""
Main Game Interface for Tic-Tac-Toe
Implements the user interface and game flow
"""

from game import TicTacToe
from ai import TicTacToeAI


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*40)
    print("     TIC-TAC-TOE AI GAME")
    print("="*40)
    print("1. Play as X (You go first)")
    print("2. Play as O (AI goes first)")
    print("3. Exit")
    print("-"*40)


def get_player_move(game):
    """
    Get and validate the player's move input.
    
    Args:
        game: The TicTacToe game instance
        
    Returns:
        Valid position (0-8) for the player's move
    """
    while True:
        try:
            position = int(input("Enter your move (0-8): "))
            if game.is_valid_move(position):
                return position
            else:
                print(f"Position {position} is either out of range or already occupied. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 8.")


def play_game(ai_first=False):
    """
    Main game loop.
    
    Args:
        ai_first: If True, AI plays first (as X), otherwise Human plays first (as X)
    """
    game = TicTacToe()
    ai = TicTacToeAI()

    if ai_first:
        game.current_player = 'O'
        ai.human_player = 'X'
        ai.ai_player = 'O'
    else:
        game.current_player = 'X'
        ai.human_player = 'X'
        ai.ai_player = 'O'

    print("\n" + "="*40)
    if ai_first:
        print("You are X, AI is O")
        print("AI will make the first move")
    else:
        print("You are X, AI is O")
        print("You will make the first move")
    print("="*40)

    game.print_positions()

    # Game loop
    while not game.is_game_over():
        game.print_board()

        if game.current_player == 'X':
            # Human player's turn
            move = get_player_move(game)
            game.make_move(move, 'X')
            print(f"You played at position {move}")
        else:
            # AI player's turn
            print("AI is thinking...")
            move = ai.get_best_move(game)
            game.make_move(move, 'O')
            print(f"AI played at position {move}")

        # Switch player
        game.current_player = 'O' if game.current_player == 'X' else 'X'

    # Game over
    game.print_board()
    print("="*40)
    if game.check_winner('X'):
        print("Congratulations! You won!")
    elif game.check_winner('O'):
        print("AI won! Better luck next time.")
    else:
        print("It's a draw!")
    print("="*40)


def main():
    """Main function to run the game."""
    print("\n" + "="*40)
    print("Welcome to Tic-Tac-Toe AI!")
    print("="*40)

    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':
            play_game(ai_first=False)
        elif choice == '2':
            play_game(ai_first=True)
        elif choice == '3':
            print("\nThank you for playing! Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

        # Ask if user wants to play again
        if choice in ['1', '2']:
            play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
            if play_again != 'yes' and play_again != 'y':
                print("\nThank you for playing! Goodbye!")
                break


if __name__ == "__main__":
    main()
