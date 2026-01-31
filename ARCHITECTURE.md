# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    USERS / BROWSER                               │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ HTTP/AJAX
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                   WEB FRONTEND (Browser)                          │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ HTML5 (index.html)                                       │   │
│  │  - Game setup screen                                     │   │
│  │  - Interactive board (3x3 grid)                          │   │
│  │  - Result modal                                          │   │
│  │  - Game controls                                         │   │
│  └──────────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ CSS3 (style.css)                                         │   │
│  │  - Gradient background                                   │   │
│  │  - Smooth animations                                     │   │
│  │  - Mobile responsive design                              │   │
│  │  - Interactive visual feedback                           │   │
│  └──────────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ JavaScript (game.js)                                     │   │
│  │  - TicTacToeGame class                                   │   │
│  │  - Event handling                                        │   │
│  │  - Board rendering                                       │   │
│  │  - API communication                                     │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────┬────────────────────────────────────────────┘
                      │
                      │ REST API (JSON)
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│               FLASK WEB SERVER (app.py)                          │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Flask Application & Routes                               │   │
│  │  POST   /api/new_game       → Create game session        │   │
│  │  GET    /api/game/<id>      → Get game state             │   │
│  │  POST   /api/move/<id>      → Player move                │   │
│  │  POST   /api/reset/<id>     → Reset game                 │   │
│  │  GET    /                   → Serve index.html           │   │
│  │  GET    /static/*           → Serve CSS & JS             │   │
│  └──────────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Session Management                                       │   │
│  │  - Stores game instances (games dict)                    │   │
│  │  - Stores AI instances (ais dict)                        │   │
│  │  - Tracks multiple concurrent games                      │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────┬────────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                  GAME LOGIC LAYER                                │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ TicTacToe Class (game.py)                                │   │
│  │  - Board state (3x3 grid)                                │   │
│  │  - Move validation                                       │   │
│  │  - Win detection (8 combinations)                        │   │
│  │  - Draw detection                                        │   │
│  │  - Game state queries                                    │   │
│  │                                                          │   │
│  │ Methods:                                                 │   │
│  │  - make_move(position, player)                           │   │
│  │  - check_winner(player)                                  │   │
│  │  - is_board_full()                                       │   │
│  │  - is_game_over()                                        │   │
│  │  - get_available_moves()                                 │   │
│  └──────────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ TicTacToeAI Class (ai.py)                                │   │
│  │  - Minimax algorithm with alpha-beta pruning             │   │
│  │  - Board evaluation                                      │   │
│  │  - Best move calculation                                 │   │
│  │                                                          │   │
│  │ Methods:                                                 │   │
│  │  - minimax(game, depth, is_maximizing, alpha, beta)      │   │
│  │  - evaluate(game, depth)                                 │   │
│  │  - get_best_move(game)                                   │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Game Initialization
```
Browser                Flask                  Game Logic
  │                      │                        │
  ├─ POST /new_game ────>│                        │
  │                      ├─ Create TicTacToe() ──>│
  │                      │                        │
  │                      ├─ Create TicTacToeAI() >│
  │                      │                        │
  │                      │ <─ Return game state ──┤
  │  <─ JSON response ────┤                        │
  │                      │                        │
```

### 2. Player Move
```
Browser                Flask                  Game Logic
  │                      │                        │
  ├─ POST /move ────────>│                        │
  │ (position: 4)        │                        │
  │                      ├─ validate move ───────>│
  │                      │                        │
  │                      │ <─ move valid? ────────┤
  │                      │                        │
  │                      ├─ make_move(4, 'X') ───>│
  │                      │                        │
  │                      ├─ check_winner() ──────>│
  │                      │                        │
  │                      │ <─ game_over? ─────────┤
  │                      │                        │
  │                      ├─ get_best_move() ─────>│
  │                      │                        │
  │                      │ (Minimax calculation)  │
  │                      │                        │
  │                      │ <─ AI move (0) ────────┤
  │                      │                        │
  │  <─ JSON response ────┤                        │
  │   (board, ai_move)   │                        │
```

### 3. Game State Update
```
Browser (JavaScript)    Flask                  Game Logic
  │                      │                        │
  ├─ Render Board ───────────────────────────────>│
  │                      │                        │
  ├─ Update Status ──────────────────────────────>│
  │                      │                        │
  ├─ Highlight Moves ────────────────────────────>│
  │                      │                        │
  ├─ Show Result Modal ──────────────────────────>│
  │  (if game over)      │                        │
```

## Component Interaction

```
┌─────────────────────────────────────┐
│     Browser (Client-Side)            │
│                                      │
│  ┌────────────────────────────────┐ │
│  │  HTML (Structure)               │ │
│  │  - Board grid (9 cells)         │ │
│  │  - Setup screen                 │ │
│  │  - Result modal                 │ │
│  └────────────────────────────────┘ │
│                 △                    │
│                 │                    │
│  ┌────────────────────────────────┐ │
│  │  CSS (Presentation)             │ │
│  │  - Colors & Fonts               │ │
│  │  - Layout & Positioning         │ │
│  │  - Animations                   │ │
│  └────────────────────────────────┘ │
│                 △                    │
│                 │                    │
│  ┌────────────────────────────────┐ │
│  │  JavaScript (Behavior)          │ │
│  │  - Event Handlers               │ │
│  │  - API Calls (fetch)            │ │
│  │  - DOM Manipulation             │ │
│  │  - State Management             │ │
│  └────────────────────────────────┘ │
└──────────────────────┬───────────────┘
                       │ HTTP/JSON
                       ▼
┌─────────────────────────────────────┐
│  Flask Web Server (app.py)           │
│                                      │
│  ┌────────────────────────────────┐ │
│  │  REST API Endpoints             │ │
│  │  - Route handlers               │ │
│  │  - Request validation           │ │
│  │  - Response formatting          │ │
│  └────────────────────────────────┘ │
└──────────────────────┬───────────────┘
                       │
                       ▼
┌─────────────────────────────────────┐
│  Game Logic (Python)                 │
│                                      │
│  ┌────────────────────────────────┐ │
│  │  TicTacToe Class                │ │
│  │  - Board management             │ │
│  │  - Win detection                │ │
│  │  - Game state                   │ │
│  └────────────────────────────────┘ │
│                                      │
│  ┌────────────────────────────────┐ │
│  │  TicTacToeAI Class              │ │
│  │  - Minimax algorithm            │ │
│  │  - Alpha-beta pruning           │ │
│  │  - Move evaluation              │ │
│  └────────────────────────────────┘ │
└─────────────────────────────────────┘
```

## API Contract

### Request/Response Examples

**New Game Request:**
```json
POST /api/new_game
{
  "game_id": "game_1706116265_abc123def",
  "ai_first": false
}
```

**New Game Response:**
```json
{
  "status": "success",
  "game_id": "game_1706116265_abc123def",
  "board": [" ", " ", " ", " ", " ", " ", " ", " ", " "],
  "ai_first": false,
  "message": "Game started. Your turn!"
}
```

**Move Request:**
```json
POST /api/move/game_1706116265_abc123def
{
  "position": 4
}
```

**Move Response (Game Continues):**
```json
{
  "status": "success",
  "board": [" ", " ", " ", " ", "X", " ", " ", " ", " "],
  "game_over": false,
  "player_move": 4,
  "ai_move": 0,
  "available_moves": [1, 2, 3, 5, 6, 7, 8],
  "message": "Your turn!"
}
```

**Move Response (Game Over):**
```json
{
  "status": "success",
  "board": ["O", " ", " ", " ", "X", " ", " ", " ", "X"],
  "game_over": true,
  "ai_move": 8,
  "winner": "Draw",
  "message": "It's a draw!"
}
```

## Performance Characteristics

### Time Complexity
- **Minimax**: O(b^d) where b=branching factor, d=depth
- **With Alpha-Beta Pruning**: O(b^(d/2)) average case
- **For Tic-Tac-Toe**: Evaluates ~300-5000 nodes typically

### Space Complexity
- **Minimax Stack**: O(d) = O(9) for Tic-Tac-Toe
- **Board State**: O(1) = Fixed 9 cells
- **Game Sessions**: O(n) where n = concurrent games

### Typical Response Times
- New game: <10ms
- Player move (with AI response): 500-2000ms
- Reset game: <5ms

## Security Considerations

1. **Input Validation**
   - Position must be 0-8 integer
   - Game ID must be valid
   - Board state verified before moves

2. **Rate Limiting** (Optional)
   - Can add Flask-Limiter
   - Prevent brute force attacks
   - 10 moves per minute per IP

3. **Session Management**
   - In-memory storage (development)
   - Can upgrade to Redis (production)
   - Unique game IDs with timestamps

4. **HTTPS** (Production)
   - Use SSL/TLS certificates
   - Encrypt data in transit
   - Secure headers

## Scalability

### Current (Single Instance)
- Max ~50 concurrent games
- Response time: ~1-2 seconds
- AI calculation: Synchronous

### Scaled Deployment
- Multiple Flask instances behind load balancer
- Shared session store (Redis)
- Async AI calculation (Celery)
- Database for game history (SQLAlchemy)

### Optimization Opportunities
1. **Caching**: Transposition tables for evaluated positions
2. **Async**: Background AI calculation
3. **Database**: Store game history
4. **CDN**: Cache static assets
5. **Compression**: Gzip responses

## Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | HTML5 | Structure |
| Frontend | CSS3 | Styling |
| Frontend | JavaScript | Interactivity |
| Backend | Python 3.6+ | Language |
| Backend | Flask 2.0+ | Web framework |
| Logic | Game Theory | Minimax Algorithm |
| Testing | pytest | Unit tests |
| Deployment | Gunicorn | WSGI server |
| Deployment | Docker | Containerization |

## File Locations

```
Game Logic:     game.py, ai.py
Web Backend:    app.py
Web Frontend:   templates/index.html
Styling:        static/style.css
Interactivity:  static/game.js
CLI Interface:  main.py
Testing:        test_tictactoe.py
Config:         requirements.txt
Docs:           README.md, DEPLOYMENT.md, QUICKSTART.md
```

---

**Architecture Version**: 1.0
**Last Updated**: January 24, 2026
