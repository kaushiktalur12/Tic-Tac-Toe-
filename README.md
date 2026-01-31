# Tic-Tac-Toe AI Agent

A complete implementation of Tic-Tac-Toe with an AI opponent using the **Minimax algorithm** with **alpha-beta pruning** optimization. Features both CLI and web-based interfaces!

## Project Overview

This project demonstrates:
- **Game Playing AI**: Building an intelligent agent that plays optimally
- **Minimax Algorithm**: Understanding game tree search and decision-making
- **Game Development**: Core game mechanics and flow
- **Algorithm Optimization**: Alpha-beta pruning for efficient computation
- **Web Development**: Flask backend with REST API and interactive frontend

## Project Structure

```
tictactoe_ai/
├── game.py              # Core game logic and board management
├── ai.py                # AI agent with Minimax algorithm
├── app.py               # Flask web server and REST API
├── main.py              # CLI user interface and game loop
├── templates/
│   └── index.html       # Web interface (HTML)
├── static/
│   ├── style.css        # Web interface styling
│   └── game.js          # Web interface interaction logic
├── test_tictactoe.py    # Unit tests
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## Features

✅ **Complete Game Implementation**
- 3x3 game board
- Move validation
- Win condition detection (rows, columns, diagonals)
- Draw detection

✅ **Intelligent AI**
- Minimax algorithm implementation
- Alpha-beta pruning for optimization
- Optimal move calculation
- Guarantees AI never loses

✅ **Dual Interface**
- **CLI Mode**: Terminal-based gameplay
- **Web Mode**: Beautiful, responsive web interface with real-time interaction
  - Modern gradient design
  - Smooth animations
  - Mobile-friendly responsive layout
  - Real-time game state updates
  - Interactive board with visual feedback

## How to Run

### Prerequisites
- Python 3.6 or higher
- Flask (for web version)

### Installation

```bash
# Navigate to project directory
cd tictactoe_ai

# Install dependencies
pip install -r requirements.txt
```

### Option 1: Web Version (Recommended)

```bash
python app.py
```

Then open your browser and visit: **http://localhost:5000**

**Features:**
- Click "You Go First" to play as X with the first move
- Click "AI Goes First" for a greater challenge
- Beautiful interactive board with smooth animations
- Real-time game state updates
- Results modal with statistics

### Option 2: CLI Version

```bash
python main.py
```

Follow the on-screen menu to choose your game mode and make moves by entering position numbers (0-8).

## Game Instructions

### Web Interface

1. **Start the game**: Open http://localhost:5000
2. **Choose your mode**:
   - **You Go First**: Play as X with first move advantage
   - **AI Goes First**: Play as X after AI makes the first move
3. **Make moves**: Click on any empty cell (0-8 positions shown in grid)
4. **View results**: Modal appears when game ends with option to play again

### CLI Interface

1. **Start the program**: Run `python main.py`
2. **Choose your role**:
   - Option 1: Play as X (you go first)
   - Option 2: Play as O (AI goes first)
   - Option 3: Exit the game
3. **Make your moves**: Enter a position number (0-8) based on the position map
4. **Position Map**:
   ```
    0 | 1 | 2
   ---+---+---
    3 | 4 | 5
   ---+---+---
    6 | 7 | 8
   ```
5. **Play until**: Someone wins or the board is full

## Web Application Demo

### Starting the Web Server

```bash
python app.py
```

Output:
```
 * Running on http://127.0.0.1:5000
```

Then navigate to `http://localhost:5000` in your browser.

### User Experience Flow

1. **Welcome Screen**
   - Choose game mode (You First or AI First)
   - View AI information

2. **Game Board**
   - Interactive 3x3 grid
   - Click cells to make moves
   - Real-time move counter
   - Status updates (Your Turn / AI Thinking)

3. **Game End**
   - Modal displays result (Win/Lose/Draw)
   - Option to play again or return to menu
   - Game statistics

## Algorithm Details

### Minimax Algorithm

The Minimax algorithm evaluates all possible game states and selects the move that maximizes the AI's score while assuming the opponent plays optimally.

**Key Components:**

- **Maximizing Player**: The AI tries to maximize the score
- **Minimizing Player**: The human tries to minimize the AI's score
- **Terminal States**: Evaluated as:
  - AI wins: +10 (minus depth for faster wins)
  - Human wins: -10 (plus depth to delay losses)
  - Draw: 0

**Pseudocode:**
```
function minimax(gameState, depth, isMaximizing):
    if gameState is terminal:
        return evaluate(gameState)
    
    if isMaximizing:
        maxEval = -infinity
        for each move in possibleMoves:
            eval = minimax(afterMove, depth + 1, false)
            maxEval = max(maxEval, eval)
        return maxEval
    else:
        minEval = +infinity
        for each move in possibleMoves:
            eval = minimax(afterMove, depth + 1, true)
            minEval = min(minEval, eval)
        return minEval
```

### Alpha-Beta Pruning

Alpha-beta pruning is an optimization technique that eliminates branches that don't affect the final decision:

- **Alpha**: The best value the maximizer can guarantee
- **Beta**: The best value the minimizer can guarantee
- **Pruning**: If beta ≤ alpha, skip remaining branches

This reduces computation from O(b^d) to O(b^(d/2)) in average cases.

## File Descriptions

### game.py
Implements the core Tic-Tac-Toe game logic:
- `TicTacToe` class with:
  - Board management
  - Move validation and execution
  - Win condition checking
  - Game state queries

### ai.py
Implements the AI agent:
- `TicTacToeAI` class with:
  - Minimax algorithm
  - Alpha-beta pruning
  - Board evaluation
  - Best move determination

### app.py (Flask Backend)
REST API server for the web application:
- `POST /api/new_game`: Start a new game session
- `GET /api/game/<game_id>`: Get current game state
- `POST /api/move/<game_id>`: Make a player move
- `POST /api/reset/<game_id>`: Reset the game

### templates/index.html
HTML structure for the web interface:
- Game setup screen
- Interactive game board
- Result modal
- Game controls

### static/style.css
Modern responsive styling:
- Gradient background
- Smooth animations
- Mobile-friendly design
- Interactive visual feedback

### static/game.js
Frontend game logic:
- `TicTacToeGame` class managing UI and API communication
- Event handling for user interactions
- Board rendering and updates
- Game state management

### main.py
Command-line interface:
- Game menu
- Player move input and validation
- Game loop
- Win/loss/draw detection and messaging

### test_tictactoe.py
Comprehensive unit tests covering:
- Game logic and validation
- Win condition detection
- AI algorithm correctness
- Game scenarios and edge cases

## Learning Outcomes

After completing this project, you'll understand:

1. **Game Tree Search**: How AI explores possible game outcomes
2. **Minimax Algorithm**: Decision-making under adversarial conditions
3. **Algorithm Optimization**: How to use pruning to reduce computation
4. **Game Development**: Core mechanics of building turn-based games
5. **Python OOP**: Object-oriented design for game systems
6. **Algorithm Analysis**: Time and space complexity considerations

## Example Game Session

```
========================================
Welcome to Tic-Tac-Toe AI!
========================================

========================================
     TIC-TAC-TOE AI GAME
========================================
1. Play as X (You go first)
2. Play as O (AI goes first)
3. Exit
----------------------------------------
Enter your choice (1-3): 1

You are X, AI is O
You will make the first move

Position mapping:
 0 | 1 | 2
---+---+---
 3 | 4 | 5
---+---+---
 6 | 7 | 8

   |   |
---+---+---
   |   |
---+---+---
   |   |

Enter your move (0-8): 4
You played at position 4

 X |   |
---+---+---
   | O |
---+---+---
   |   |

AI is thinking...
AI played at position 0

AI won! Better luck next time.
```

## Performance Characteristics

- **Time Complexity**: O(b^(d/2)) with alpha-beta pruning (b = branching factor, d = depth)
- **Space Complexity**: O(d) for recursive call stack
- **Optimal Play**: AI is guaranteed to never lose
- **Typical Move Time**: < 1 second for Tic-Tac-Toe

## Possible Enhancements

1. **Advanced Features**
   - Transposition Tables: Cache evaluated positions
   - Opening Book: Pre-computed optimal opening moves
   - Difficulty Levels: Limit search depth for weaker play
   - Move History: Show move sequence
   - Undo Feature: Allow move undo capability

2. **Web Enhancements**
   - User authentication and statistics tracking
   - Multiplayer mode (player vs player)
   - Game replay functionality
   - Dark mode toggle
   - Sound effects and notifications
   - WebSocket for real-time updates

3. **Additional Games**
   - Connect Four
   - Chess implementation
   - Go
   - Checkers

## Tech Stack

### Backend
- **Python 3.6+**: Programming language
- **Flask**: Web framework
- **Game Theory**: Minimax algorithm implementation

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling with gradients and animations
- **Vanilla JavaScript**: No dependencies, pure client-side logic

### API Communication
- **REST API**: JSON endpoints
- **HTTP**: Standard web communication protocol

## Notes

- The AI always plays optimally and will never lose
- First player always has a winning or drawing strategy
- The game demonstrates why Tic-Tac-Toe is a "solved" game
- The algorithm works perfectly for games like Chess and Go (with modifications)

## Author

Created as an AI and Game Development Learning Project

## License

MIT License - Feel free to use and modify for educational purposes
