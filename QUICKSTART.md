# Quick Start Guide

## 🚀 Getting Started

### Step 1: Install Dependencies
```bash
cd tictactoe_ai
pip install -r requirements.txt
```

### Step 2: Choose Your Mode

#### Option A: Web Version (Recommended) 🌐
```bash
python app.py
```
Then open: **http://localhost:5000**

#### Option B: CLI Version 💻
```bash
python main.py
```

## 📋 Web Version Features

- 🎨 Beautiful, modern interface
- ⚡ Real-time game updates
- 📱 Mobile-responsive design
- 🎭 Smooth animations
- 🎮 Interactive gameplay

## 🎮 How to Play

1. **Start**: Click "You Go First" or "AI Goes First"
2. **Click**: Select empty board positions to make moves
3. **Win**: Get three in a row (horizontal, vertical, or diagonal)
4. **Repeat**: Play multiple games with instant reset

## ⚙️ Game Modes

- **You Go First**: You (X) start - balanced difficulty
- **AI Goes First**: AI (O) starts - maximum challenge
- **AI Strength**: Unbeatable - plays optimally using Minimax algorithm

## 💡 Tips

- The AI uses Minimax with alpha-beta pruning
- First player always has an advantage in Tic-Tac-Toe
- AI never loses - it's mathematically optimal
- Try to get a draw against the AI to prove your skill

## 🐛 Troubleshooting

### Port Already in Use
If port 5000 is busy, modify in app.py:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use port 5001
```

### Module Not Found
```bash
pip install Flask python-dotenv
```

### Browser Won't Connect
- Ensure app.py is running
- Check that http://localhost:5000 loads
- Try http://127.0.0.1:5000 instead
- Verify no firewall is blocking port 5000

## 📊 Project Statistics

- **Lines of Code**: ~600 (game logic) + ~400 (web) + ~300 (tests)
- **Test Coverage**: 25+ unit tests
- **Algorithm Complexity**: O(b^(d/2)) with pruning
- **Game States**: 5,478 possible positions

## 🎓 Learning Resources

Inside the code:
- Detailed comments explaining Minimax algorithm
- Game tree evaluation mechanics
- Alpha-beta pruning optimization
- REST API design patterns
- Frontend state management

## 📝 Example Games

### You Beat the AI (Rare!)
- Requires perfect play
- AI must make a mistake (won't happen)
- Only possible if AI gets limited depth

### Draw (Most Likely)
- Both players play optimally
- Demonstrates AI strength
- Shows balanced gameplay

### AI Wins (Likely)
- AI exploits any mistake
- Demonstrates Minimax effectiveness
- Learn from the losses!

## 🚀 Next Steps

1. Play several games to understand AI behavior
2. Read the code comments to understand Minimax
3. Modify AI search depth for weaker play
4. Add difficulty levels
5. Implement multiplayer mode

## 📞 Support

Issues or questions?
1. Check error messages in browser console (F12)
2. Review app.py terminal output
3. Verify all files are in correct folders
4. Reinstall dependencies

Enjoy! 🎉
