# Chess Move Prediction Simulator

A complete end-to-end graphical chess game with AI move prediction visualization.

## Features

- **Full Chess Game**: Complete chess implementation with all piece movements
- **Interactive GUI**: Click or drag-and-drop to move pieces
- **AI Move Prediction**: See the top 3 predicted moves highlighted on the board
- **Minimax Algorithm**: AI uses minimax with alpha-beta pruning for intelligent play
- **Real-time Evaluation**: Board evaluation score displayed in real-time
- **Visual Feedback**: Color-coded highlights for selected pieces, valid moves, and predictions

## Installation

1. Install Python 3.7 or higher
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the simulator:
```bash
python chess_simulator.py
```

## Controls

- **Click**: Select a piece
- **Drag**: Move a piece by dragging
- **P**: Toggle AI predictions on/off
- **A**: Let AI make the best move
- **R**: Reset the game
- **ESC**: Quit the application

## Game Features

### Visual Elements

- **Light Green Highlight**: Valid moves for selected piece
- **Yellow Highlight**: Currently selected piece
- **Blue Highlight**: AI-predicted best moves

### Information Panel

The right panel displays:
- Current turn (White/Black)
- Board evaluation score
- Move count
- Top 3 AI-predicted moves with notation
- Control instructions

## AI Algorithm

The AI uses:
- **Minimax Algorithm** with alpha-beta pruning
- **Depth-limited search** (configurable)
- **Position evaluation** based on material count and piece values
- **Top-N move prediction** for visualization

## Color Scheme

- Light squares: Beige (#F0D9B5)
- Dark squares: Brown (#B58863)
- White pieces: White symbols
- Black pieces: Black symbols

## Technical Details

- Built with Pygame
- Object-oriented design
- Efficient move generation
- Real-time board evaluation
- Unicode chess piece symbols

## Future Enhancements

Possible improvements:
- Opening book integration
- Endgame tablebase
- Move history display
- Save/load game functionality
- Network multiplayer
- Advanced AI evaluation (positional factors)
- Difficulty levels

## License

Free to use and modify for educational purposes.
