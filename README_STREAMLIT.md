# Chess Move Prediction Simulator - Streamlit Version

A web-based chess game with AI move prediction that runs anywhere - locally, in Google Colab, or deployed online!

## 🌟 Features

- **Web-Based**: Runs in any browser
- **Full Chess Game**: Complete chess implementation
- **AI Predictions**: See top 3 predicted moves
- **Interactive UI**: Clean, modern interface
- **Move History**: Track all moves
- **Board Evaluation**: Real-time position analysis
- **Mobile Friendly**: Works on all devices

## 🚀 Quick Start

### Option 1: Run Locally

```bash
# Install dependencies
pip install -r requirements_streamlit.txt

# Run the app
streamlit run chess_streamlit.py
```

The app will open in your browser at `http://localhost:8501`

### Option 2: Run in Google Colab

1. Upload `colab_setup.ipynb` to Google Colab
2. Get a free ngrok token from https://ngrok.com
3. Follow the notebook instructions
4. Click the generated URL to play!

### Option 3: Deploy Online

Deploy to **Streamlit Cloud** (Free):

1. Push this code to GitHub
2. Go to https://streamlit.io/cloud
3. Connect your GitHub repo
4. Deploy with one click!

## 🎮 How to Play

### Making Moves:
1. Enter starting square in chess notation (e.g., `e2`)
2. Enter destination square (e.g., `e4`)
3. Click "Move ➡️" button

### Using AI:
- Click "🎯 AI Move" to let the computer play
- Toggle "Show AI Predictions" to see suggestions
- Blue squares show AI-recommended moves

### Game Controls:
- **🔄 Reset**: Start a new game
- **AI Move**: Let AI make the best move
- **Show Predictions**: Toggle AI hints on/off

## 🎨 Interface Guide

### Color Coding:
- 🟨 **Yellow** = Selected piece
- 🟩 **Green** = Valid moves for selected piece
- 🟦 **Blue** = AI predicted best moves
- ⬜ **Light** = White squares
- 🟫 **Brown** = Black squares

### Information Panel:
- **Current Turn**: Shows whose turn it is
- **Board Evaluation**: Positive = White winning, Negative = Black winning
- **AI Predictions**: Top 3 suggested moves with notation
- **Move History**: Last 5 moves played

## 🧠 AI Features

The AI uses:
- **Minimax Algorithm** with alpha-beta pruning
- **Position Evaluation** based on material and board control
- **Multi-depth Search** for strategic planning
- **Real-time Predictions** showing best moves

## 📱 Mobile Usage

The app is fully responsive and works on:
- ✅ Desktop browsers
- ✅ Tablets
- ✅ Mobile phones
- ✅ Any device with a web browser

## 🔧 Advanced Configuration

### Adjust AI Difficulty

Edit `chess_streamlit.py`:

```python
# Line ~300
st.session_state.ai = ChessAI(depth=2)  # Change depth (1-4)
```

- `depth=1`: Easy (fast, basic moves)
- `depth=2`: Medium (default, balanced)
- `depth=3`: Hard (slower, better moves)
- `depth=4`: Expert (very slow, best moves)

### Customize Appearance

Edit the CSS in the `render_board()` function to change:
- Square colors
- Piece sizes
- Highlight colors
- Board shadows

## 📦 Dependencies

- **streamlit**: Web app framework
- **Python 3.7+**: Programming language

That's it! No heavy dependencies, no complex setup.

## 🌐 Deployment Options

### Streamlit Cloud (Recommended - Free):
1. Push to GitHub
2. Connect at streamlit.io/cloud
3. Auto-deploys on push

### Heroku:
```bash
# Add Procfile
echo "web: streamlit run chess_streamlit.py --server.port=$PORT" > Procfile
git push heroku main
```

### Docker:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements_streamlit.txt .
RUN pip install -r requirements_streamlit.txt
COPY chess_streamlit.py .
EXPOSE 8501
CMD ["streamlit", "run", "chess_streamlit.py"]
```

## 🐛 Troubleshooting

### App won't start:
```bash
# Kill existing processes
pkill -f streamlit
# Try again
streamlit run chess_streamlit.py
```

### Port already in use:
```bash
# Use a different port
streamlit run chess_streamlit.py --server.port 8502
```

### Can't connect in Colab:
- Make sure you set your ngrok token
- Wait 10-15 seconds after starting
- Check that the cell is still running

### Slow AI:
- Reduce AI depth in the code
- Use "AI Move" sparingly
- Close other browser tabs

## 📊 Performance

- **Local**: Instant response, smooth gameplay
- **Colab**: ~1-2 second delay per move
- **Deployed**: Depends on hosting plan

AI move calculation time:
- Depth 1: <0.1 seconds
- Depth 2: ~0.5 seconds
- Depth 3: ~2-5 seconds
- Depth 4: ~10-30 seconds

## 🎯 Future Enhancements

Possible additions:
- [ ] Multiplayer mode (two players)
- [ ] Save/load games
- [ ] Opening book integration
- [ ] Chess puzzle mode
- [ ] Tournament mode
- [ ] Undo/redo moves
- [ ] Export PGN format
- [ ] Sound effects
- [ ] Themes and skins
- [ ] Mobile app version

## 📝 Chess Notation Guide

### Files (columns): a-h (left to right)
### Ranks (rows): 1-8 (bottom to top for white)

Examples:
- `e2` = Pawn starting square
- `e4` = Popular opening move
- `g1` = Knight starting square
- `f3` = Knight development square

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Share your games!

## 📄 License

Free to use and modify for educational purposes.

## 🎉 Enjoy!

Have fun playing chess with AI predictions! ♟️

---

**Questions?** Open an issue or reach out!

**Share your games:** Tag us when you share your chess simulator online!
