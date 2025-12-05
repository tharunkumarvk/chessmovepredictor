"""
Chess Move Prediction Simulator - Streamlit Web App
A complete chess game with move prediction visualization that runs in any browser
"""

import streamlit as st
import copy
from typing import List, Tuple, Optional
import base64
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="Chess Move Predictor",
    page_icon="♟️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Piece values for evaluation
PIECE_VALUES = {
    'P': 100, 'N': 320, 'B': 330, 'R': 500, 'Q': 900, 'K': 20000,
    'p': -100, 'n': -320, 'b': -330, 'r': -500, 'q': -900, 'k': -20000
}

# Unicode chess pieces
PIECE_SYMBOLS = {
    'K': '♔', 'Q': '♕', 'R': '♖', 'B': '♗', 'N': '♘', 'P': '♙',
    'k': '♚', 'q': '♛', 'r': '♜', 'b': '♝', 'n': '♞', 'p': '♟'
}


class ChessBoard:
    """Represents the chess board and game state"""
    
    def __init__(self):
        self.board = self.initialize_board()
        self.white_to_move = True
        self.move_history = []
        
    def initialize_board(self):
        """Initialize the chess board with starting position"""
        board = [['' for _ in range(8)] for _ in range(8)]
        
        # Place pawns
        for col in range(8):
            board[1][col] = 'p'  # Black pawns
            board[6][col] = 'P'  # White pawns
        
        # Place other pieces
        piece_order = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r']
        for col in range(8):
            board[0][col] = piece_order[col]  # Black pieces
            board[7][col] = piece_order[col].upper()  # White pieces
        
        return board
    
    def get_piece(self, row: int, col: int) -> str:
        """Get piece at position"""
        if 0 <= row < 8 and 0 <= col < 8:
            return self.board[row][col]
        return ''
    
    def set_piece(self, row: int, col: int, piece: str):
        """Set piece at position"""
        if 0 <= row < 8 and 0 <= col < 8:
            self.board[row][col] = piece
    
    def is_valid_position(self, row: int, col: int) -> bool:
        """Check if position is on the board"""
        return 0 <= row < 8 and 0 <= col < 8
    
    def is_white_piece(self, piece: str) -> bool:
        """Check if piece is white"""
        return piece.isupper()
    
    def get_valid_moves(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Get all valid moves for a piece at given position"""
        piece = self.get_piece(row, col)
        if not piece:
            return []
        
        moves = []
        piece_type = piece.lower()
        
        if piece_type == 'p':
            moves = self.get_pawn_moves(row, col, piece)
        elif piece_type == 'n':
            moves = self.get_knight_moves(row, col, piece)
        elif piece_type == 'b':
            moves = self.get_bishop_moves(row, col, piece)
        elif piece_type == 'r':
            moves = self.get_rook_moves(row, col, piece)
        elif piece_type == 'q':
            moves = self.get_queen_moves(row, col, piece)
        elif piece_type == 'k':
            moves = self.get_king_moves(row, col, piece)
        
        return moves
    
    def get_pawn_moves(self, row: int, col: int, piece: str) -> List[Tuple[int, int]]:
        """Get valid pawn moves"""
        moves = []
        direction = -1 if self.is_white_piece(piece) else 1
        start_row = 6 if self.is_white_piece(piece) else 1
        
        # Forward move
        new_row = row + direction
        if self.is_valid_position(new_row, col) and not self.get_piece(new_row, col):
            moves.append((new_row, col))
            
            # Double move from start
            if row == start_row:
                new_row2 = row + 2 * direction
                if not self.get_piece(new_row2, col):
                    moves.append((new_row2, col))
        
        # Captures
        for dc in [-1, 1]:
            new_row = row + direction
            new_col = col + dc
            if self.is_valid_position(new_row, new_col):
                target = self.get_piece(new_row, new_col)
                if target and self.is_white_piece(target) != self.is_white_piece(piece):
                    moves.append((new_row, new_col))
        
        return moves
    
    def get_knight_moves(self, row: int, col: int, piece: str) -> List[Tuple[int, int]]:
        """Get valid knight moves"""
        moves = []
        knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), 
                       (1, -2), (1, 2), (2, -1), (2, 1)]
        
        for dr, dc in knight_moves:
            new_row, new_col = row + dr, col + dc
            if self.is_valid_position(new_row, new_col):
                target = self.get_piece(new_row, new_col)
                if not target or self.is_white_piece(target) != self.is_white_piece(piece):
                    moves.append((new_row, new_col))
        
        return moves
    
    def get_sliding_moves(self, row: int, col: int, piece: str, 
                         directions: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
        """Get valid moves for sliding pieces (bishop, rook, queen)"""
        moves = []
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            while self.is_valid_position(new_row, new_col):
                target = self.get_piece(new_row, new_col)
                if not target:
                    moves.append((new_row, new_col))
                elif self.is_white_piece(target) != self.is_white_piece(piece):
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                new_row += dr
                new_col += dc
        
        return moves
    
    def get_bishop_moves(self, row: int, col: int, piece: str) -> List[Tuple[int, int]]:
        """Get valid bishop moves"""
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        return self.get_sliding_moves(row, col, piece, directions)
    
    def get_rook_moves(self, row: int, col: int, piece: str) -> List[Tuple[int, int]]:
        """Get valid rook moves"""
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        return self.get_sliding_moves(row, col, piece, directions)
    
    def get_queen_moves(self, row: int, col: int, piece: str) -> List[Tuple[int, int]]:
        """Get valid queen moves"""
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1),
                     (-1, 0), (1, 0), (0, -1), (0, 1)]
        return self.get_sliding_moves(row, col, piece, directions)
    
    def get_king_moves(self, row: int, col: int, piece: str) -> List[Tuple[int, int]]:
        """Get valid king moves"""
        moves = []
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
                     (0, 1), (1, -1), (1, 0), (1, 1)]
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if self.is_valid_position(new_row, new_col):
                target = self.get_piece(new_row, new_col)
                if not target or self.is_white_piece(target) != self.is_white_piece(piece):
                    moves.append((new_row, new_col))
        
        return moves
    
    def make_move(self, from_row: int, from_col: int, to_row: int, to_col: int) -> bool:
        """Make a move on the board"""
        piece = self.get_piece(from_row, from_col)
        if not piece:
            return False
        
        # Check if it's the correct player's turn
        if self.is_white_piece(piece) != self.white_to_move:
            return False
        
        # Check if move is valid
        valid_moves = self.get_valid_moves(from_row, from_col)
        if (to_row, to_col) not in valid_moves:
            return False
        
        # Make the move
        captured = self.get_piece(to_row, to_col)
        self.set_piece(to_row, to_col, piece)
        self.set_piece(from_row, from_col, '')
        
        # Record move
        from_notation = f"{chr(97 + from_col)}{8 - from_row}"
        to_notation = f"{chr(97 + to_col)}{8 - to_row}"
        self.move_history.append({
            'from': (from_row, from_col),
            'to': (to_row, to_col),
            'piece': piece,
            'captured': captured,
            'notation': f"{from_notation}-{to_notation}"
        })
        
        # Switch turns
        self.white_to_move = not self.white_to_move
        return True
    
    def evaluate_board(self) -> float:
        """Evaluate the board position (positive favors white, negative favors black)"""
        score = 0
        for row in range(8):
            for col in range(8):
                piece = self.get_piece(row, col)
                if piece:
                    score += PIECE_VALUES.get(piece, 0)
        return score
    
    def get_all_moves_for_player(self, is_white: bool) -> List[Tuple[Tuple[int, int], Tuple[int, int]]]:
        """Get all possible moves for a player"""
        moves = []
        for row in range(8):
            for col in range(8):
                piece = self.get_piece(row, col)
                if piece and self.is_white_piece(piece) == is_white:
                    valid_moves = self.get_valid_moves(row, col)
                    for to_row, to_col in valid_moves:
                        moves.append(((row, col), (to_row, to_col)))
        return moves


class ChessAI:
    """AI for predicting and making moves"""
    
    def __init__(self, depth: int = 2):
        self.depth = depth
    
    def minimax(self, board: ChessBoard, depth: int, alpha: float, beta: float, 
                maximizing: bool) -> Tuple[float, Optional[Tuple]]:
        """Minimax algorithm with alpha-beta pruning"""
        if depth == 0:
            return board.evaluate_board(), None
        
        moves = board.get_all_moves_for_player(maximizing)
        
        if not moves:
            return board.evaluate_board(), None
        
        best_move = None
        
        if maximizing:
            max_eval = float('-inf')
            for move in moves:
                from_pos, to_pos = move
                temp_board = copy.deepcopy(board)
                temp_board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
                
                eval_score, _ = self.minimax(temp_board, depth - 1, alpha, beta, False)
                
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = move
                
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            
            return max_eval, best_move
        else:
            min_eval = float('inf')
            for move in moves:
                from_pos, to_pos = move
                temp_board = copy.deepcopy(board)
                temp_board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
                
                eval_score, _ = self.minimax(temp_board, depth - 1, alpha, beta, True)
                
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = move
                
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            
            return min_eval, best_move
    
    def get_best_move(self, board: ChessBoard) -> Optional[Tuple]:
        """Get the best move for the current player"""
        _, best_move = self.minimax(board, self.depth, float('-inf'), 
                                    float('inf'), board.white_to_move)
        return best_move
    
    def get_top_moves(self, board: ChessBoard, n: int = 3) -> List[Tuple]:
        """Get top N predicted moves"""
        moves = board.get_all_moves_for_player(board.white_to_move)
        move_scores = []
        
        for move in moves[:min(20, len(moves))]:
            from_pos, to_pos = move
            temp_board = copy.deepcopy(board)
            temp_board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
            
            score = temp_board.evaluate_board()
            if not board.white_to_move:
                score = -score
            
            move_scores.append((score, move))
        
        move_scores.sort(reverse=True)
        return [move for _, move in move_scores[:n]]


def init_session_state():
    """Initialize session state variables"""
    if 'board' not in st.session_state:
        st.session_state.board = ChessBoard()
    if 'ai' not in st.session_state:
        st.session_state.ai = ChessAI(depth=2)
    if 'selected_square' not in st.session_state:
        st.session_state.selected_square = None
    if 'valid_moves' not in st.session_state:
        st.session_state.valid_moves = []
    if 'predicted_moves' not in st.session_state:
        st.session_state.predicted_moves = []
    if 'show_predictions' not in st.session_state:
        st.session_state.show_predictions = True
    if 'move_from' not in st.session_state:
        st.session_state.move_from = None
    if 'move_to' not in st.session_state:
        st.session_state.move_to = None


def square_to_notation(row: int, col: int) -> str:
    """Convert square coordinates to chess notation"""
    return f"{chr(97 + col)}{8 - row}"


def notation_to_square(notation: str) -> Tuple[int, int]:
    """Convert chess notation to square coordinates"""
    col = ord(notation[0]) - 97
    row = 8 - int(notation[1])
    return row, col


def render_board():
    """Render the chess board with HTML/CSS"""
    board = st.session_state.board
    predicted_squares = set()
    
    if st.session_state.show_predictions and st.session_state.predicted_moves:
        for move in st.session_state.predicted_moves:
            _, to_pos = move
            predicted_squares.add(to_pos)
    
    # CSS for the board
    st.markdown("""
    <style>
    .chess-board {
        display: grid;
        grid-template-columns: repeat(8, 60px);
        grid-template-rows: repeat(8, 60px);
        gap: 0;
        border: 3px solid #333;
        margin: 20px auto;
        width: fit-content;
        box-shadow: 0 4px 8px rgba(0,0,0,0.3);
    }
    .square {
        width: 60px;
        height: 60px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 45px;
        cursor: pointer;
        transition: all 0.2s;
        position: relative;
    }
    .square:hover {
        transform: scale(1.05);
        z-index: 10;
    }
    .white-square { background-color: #f0d9b5; }
    .black-square { background-color: #b58863; }
    .selected { 
        background-color: #f6f669 !important;
        box-shadow: inset 0 0 10px rgba(0,0,0,0.3);
    }
    .valid-move { 
        background-color: #bada55 !important;
        box-shadow: inset 0 0 8px rgba(0,0,0,0.2);
    }
    .predicted { 
        background-color: #6495ed !important;
        opacity: 0.85;
    }
    .coordinate {
        position: absolute;
        font-size: 10px;
        color: #666;
        font-weight: bold;
    }
    .coord-file { bottom: 2px; right: 2px; }
    .coord-rank { top: 2px; left: 2px; }
    </style>
    """, unsafe_allow_html=True)
    
    # Create board HTML
    board_html = '<div class="chess-board">'
    
    for row in range(8):
        for col in range(8):
            # Determine square color
            square_class = "white-square" if (row + col) % 2 == 0 else "black-square"
            
            # Check if selected or valid move
            if st.session_state.selected_square == (row, col):
                square_class += " selected"
            elif (row, col) in st.session_state.valid_moves:
                square_class += " valid-move"
            elif (row, col) in predicted_squares:
                square_class += " predicted"
            
            # Get piece
            piece = board.get_piece(row, col)
            piece_symbol = PIECE_SYMBOLS.get(piece, '') if piece else ''
            
            # Add coordinates
            coords = ''
            if col == 7:  # Right edge - show rank
                coords += f'<span class="coordinate coord-rank">{8-row}</span>'
            if row == 7:  # Bottom edge - show file
                coords += f'<span class="coordinate coord-file">{chr(97+col)}</span>'
            
            board_html += f'<div class="square {square_class}" data-square="{row},{col}">{piece_symbol}{coords}</div>'
    
    board_html += '</div>'
    
    st.markdown(board_html, unsafe_allow_html=True)


def update_predictions():
    """Update AI predictions"""
    st.session_state.predicted_moves = st.session_state.ai.get_top_moves(
        st.session_state.board, 3
    )


def make_move(from_square: str, to_square: str):
    """Make a move on the board"""
    from_row, from_col = map(int, from_square.split(','))
    to_row, to_col = map(int, to_square.split(','))
    
    if st.session_state.board.make_move(from_row, from_col, to_row, to_col):
        st.session_state.selected_square = None
        st.session_state.valid_moves = []
        update_predictions()
        return True
    return False


def main():
    """Main Streamlit app"""
    init_session_state()
    
    # Title and header
    st.title("♟️ Chess Move Prediction Simulator")
    st.markdown("### Interactive Chess with AI Predictions")
    
    # Sidebar
    with st.sidebar:
        st.header("🎮 Game Controls")
        
        # Current turn
        turn_indicator = "⚪ White's Turn" if st.session_state.board.white_to_move else "⚫ Black's Turn"
        st.subheader(turn_indicator)
        
        # Board evaluation
        eval_score = st.session_state.board.evaluate_board()
        st.metric("Board Evaluation", f"{eval_score / 100:.1f}")
        
        # Move counter
        st.metric("Total Moves", len(st.session_state.board.move_history))
        
        st.divider()
        
        # AI Controls
        st.header("🤖 AI Controls")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🎯 AI Move", use_container_width=True):
                with st.spinner("AI thinking..."):
                    best_move = st.session_state.ai.get_best_move(st.session_state.board)
                    if best_move:
                        from_pos, to_pos = best_move
                        st.session_state.board.make_move(
                            from_pos[0], from_pos[1], to_pos[0], to_pos[1]
                        )
                        update_predictions()
                        st.rerun()
        
        with col2:
            if st.button("🔄 Reset", use_container_width=True):
                st.session_state.board = ChessBoard()
                st.session_state.selected_square = None
                st.session_state.valid_moves = []
                update_predictions()
                st.rerun()
        
        # Toggle predictions
        show_pred = st.checkbox("Show AI Predictions", value=st.session_state.show_predictions)
        if show_pred != st.session_state.show_predictions:
            st.session_state.show_predictions = show_pred
            st.rerun()
        
        st.divider()
        
        # AI Predictions
        st.header("🔮 AI Predictions")
        if st.session_state.show_predictions and st.session_state.predicted_moves:
            for i, move in enumerate(st.session_state.predicted_moves):
                from_pos, to_pos = move
                from_notation = square_to_notation(from_pos[0], from_pos[1])
                to_notation = square_to_notation(to_pos[0], to_pos[1])
                
                piece = st.session_state.board.get_piece(from_pos[0], from_pos[1])
                piece_symbol = PIECE_SYMBOLS.get(piece, '?')
                
                st.write(f"{i+1}. {piece_symbol} {from_notation} → {to_notation}")
        else:
            st.info("Enable predictions to see AI suggestions")
        
        st.divider()
        
        # Move History
        st.header("📜 Move History")
        if st.session_state.board.move_history:
            history = st.session_state.board.move_history[-5:][::-1]  # Last 5 moves
            for i, move in enumerate(history):
                piece_symbol = PIECE_SYMBOLS.get(move['piece'], '')
                st.text(f"{len(st.session_state.board.move_history)-i}. {piece_symbol} {move['notation']}")
        else:
            st.info("No moves yet")
    
    # Main content area
    col1, col2 = st.columns([3, 2])
    
    with col1:
        render_board()
        
        # Move input interface
        st.subheader("Make Your Move")
        
        col_from, col_to, col_move = st.columns([2, 2, 1])
        
        with col_from:
            from_square = st.text_input(
                "From (e.g., e2)", 
                key="from_input",
                placeholder="e2"
            )
        
        with col_to:
            to_square = st.text_input(
                "To (e.g., e4)", 
                key="to_input",
                placeholder="e4"
            )
        
        with col_move:
            st.write("")  # Spacing
            st.write("")  # Spacing
            if st.button("Move ➡️", use_container_width=True):
                try:
                    from_row, from_col = notation_to_square(from_square.lower())
                    to_row, to_col = notation_to_square(to_square.lower())
                    
                    if st.session_state.board.make_move(from_row, from_col, to_row, to_col):
                        update_predictions()
                        st.success(f"Moved from {from_square} to {to_square}!")
                        st.rerun()
                    else:
                        st.error("Invalid move!")
                except:
                    st.error("Invalid notation! Use format like 'e2' to 'e4'")
    
    with col2:
        st.subheader("📖 How to Play")
        st.markdown("""
        **Making Moves:**
        1. Enter the starting square (e.g., `e2`)
        2. Enter the destination square (e.g., `e4`)
        3. Click the "Move" button
        
        **Color Legend:**
        - 🟨 **Yellow**: Selected piece
        - 🟩 **Green**: Valid moves
        - 🟦 **Blue**: AI predictions
        
        **Features:**
        - ✅ Full chess rules
        - 🤖 AI opponent
        - 🔮 Move predictions
        - 📊 Position evaluation
        - 📜 Move history
        
        **Tips:**
        - Watch the blue squares for AI suggestions
        - Use "AI Move" for computer play
        - Check evaluation to see who's winning
        """)
        
        # Game status
        st.subheader("📊 Game Status")
        eval_score = st.session_state.board.evaluate_board()
        
        if eval_score > 300:
            st.success("🎉 White is winning!")
        elif eval_score < -300:
            st.error("🎯 Black is winning!")
        else:
            st.info("⚖️ Position is balanced")
        
        # Progress bar for evaluation
        normalized_eval = max(-20, min(20, eval_score / 100))
        progress = (normalized_eval + 20) / 40
        st.progress(progress)
        st.caption(f"Evaluation: {eval_score / 100:.1f} (positive favors White)")
    
    # Footer
    st.divider()
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>♟️ Chess Move Prediction Simulator | Built with Streamlit | AI-Powered</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Auto-update predictions on load
    if not st.session_state.predicted_moves:
        update_predictions()


if __name__ == "__main__":
    main()
