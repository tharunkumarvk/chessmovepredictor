"""
Chess Move Prediction Simulator - End-to-End Graphical Application
A complete chess game with move prediction visualization
"""

import pygame
import sys
from typing import List, Tuple, Optional
import copy

# Initialize Pygame
pygame.init()

# Constants
WINDOW_SIZE = 800
BOARD_SIZE = 8
SQUARE_SIZE = WINDOW_SIZE // BOARD_SIZE
FPS = 60

# Colors
WHITE = (240, 217, 181)
BLACK = (181, 136, 99)
HIGHLIGHT_COLOR = (186, 202, 68, 180)
SELECTED_COLOR = (246, 246, 105, 180)
PREDICTION_COLOR = (100, 149, 237, 180)
TEXT_COLOR = (50, 50, 50)
PANEL_BG = (240, 240, 240)

# Piece values for evaluation
PIECE_VALUES = {
    'P': 100, 'N': 320, 'B': 330, 'R': 500, 'Q': 900, 'K': 20000,
    'p': -100, 'n': -320, 'b': -330, 'r': -500, 'q': -900, 'k': -20000
}


class ChessBoard:
    """Represents the chess board and game state"""
    
    def __init__(self):
        self.board = self.initialize_board()
        self.white_to_move = True
        self.move_history = []
        self.selected_piece = None
        self.valid_moves = []
        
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
        self.move_history.append({
            'from': (from_row, from_col),
            'to': (to_row, to_col),
            'piece': piece,
            'captured': captured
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
    
    def __init__(self, depth: int = 3):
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
                # Make move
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
                # Make move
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
        
        for move in moves[:min(20, len(moves))]:  # Limit for performance
            from_pos, to_pos = move
            temp_board = copy.deepcopy(board)
            temp_board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
            
            score = temp_board.evaluate_board()
            if not board.white_to_move:
                score = -score
            
            move_scores.append((score, move))
        
        move_scores.sort(reverse=True)
        return [move for _, move in move_scores[:n]]


class ChessGUI:
    """Graphical user interface for the chess game"""
    
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_SIZE + 300, WINDOW_SIZE))
        pygame.display.set_caption("Chess Move Prediction Simulator")
        self.clock = pygame.time.Clock()
        
        self.board = ChessBoard()
        self.ai = ChessAI(depth=2)
        
        self.selected_square = None
        self.dragging_piece = None
        self.drag_pos = None
        self.predicted_moves = []
        self.show_predictions = True
        self.ai_thinking = False
        
        self.load_pieces()
        self.font = pygame.font.Font(None, 28)
        self.title_font = pygame.font.Font(None, 36)
        
    def load_pieces(self):
        """Load piece images (create detailed graphical representations)"""
        self.pieces = {}
        piece_size = SQUARE_SIZE - 20  # Padding
        
        for piece_char in ['K', 'Q', 'R', 'B', 'N', 'P', 'k', 'q', 'r', 'b', 'n', 'p']:
            surface = pygame.Surface((piece_size, piece_size), pygame.SRCALPHA)
            is_white = piece_char.isupper()
            piece_type = piece_char.lower()
            
            # Colors for pieces
            if is_white:
                main_color = (240, 240, 240)
                outline_color = (100, 100, 100)
                detail_color = (220, 220, 220)
            else:
                main_color = (40, 40, 40)
                outline_color = (200, 200, 200)
                detail_color = (60, 60, 60)
            
            center_x = piece_size // 2
            
            # Draw different shapes for each piece type
            if piece_type == 'k':  # King
                # Base
                pygame.draw.ellipse(surface, outline_color, (10, piece_size-20, piece_size-20, 15), 3)
                pygame.draw.rect(surface, main_color, (15, piece_size-35, piece_size-30, 20))
                pygame.draw.rect(surface, outline_color, (15, piece_size-35, piece_size-30, 20), 3)
                # Body
                pygame.draw.polygon(surface, main_color, [
                    (center_x, 15), (center_x-20, piece_size-35), (center_x+20, piece_size-35)
                ])
                pygame.draw.polygon(surface, outline_color, [
                    (center_x, 15), (center_x-20, piece_size-35), (center_x+20, piece_size-35)
                ], 3)
                # Crown
                pygame.draw.circle(surface, main_color, (center_x, 20), 8)
                pygame.draw.circle(surface, outline_color, (center_x, 20), 8, 2)
                # Cross on top
                pygame.draw.rect(surface, outline_color, (center_x-6, 5, 3, 12))
                pygame.draw.rect(surface, outline_color, (center_x-2, 8, 6, 3))
                
            elif piece_type == 'q':  # Queen
                # Base
                pygame.draw.ellipse(surface, outline_color, (10, piece_size-20, piece_size-20, 15), 3)
                pygame.draw.rect(surface, main_color, (15, piece_size-35, piece_size-30, 20))
                pygame.draw.rect(surface, outline_color, (15, piece_size-35, piece_size-30, 20), 3)
                # Body
                pygame.draw.polygon(surface, main_color, [
                    (center_x, 20), (center_x-20, piece_size-35), (center_x+20, piece_size-35)
                ])
                pygame.draw.polygon(surface, outline_color, [
                    (center_x, 20), (center_x-20, piece_size-35), (center_x+20, piece_size-35)
                ], 3)
                # Crown points
                points = [
                    (center_x-15, 15), (center_x-10, 8), (center_x-5, 15),
                    (center_x, 5), (center_x+5, 15), (center_x+10, 8), (center_x+15, 15)
                ]
                for i, (px, py) in enumerate(points):
                    if i % 2 == 1:  # Peak points
                        pygame.draw.circle(surface, main_color, (px, py), 4)
                        pygame.draw.circle(surface, outline_color, (px, py), 4, 2)
                
            elif piece_type == 'r':  # Rook
                # Base
                pygame.draw.ellipse(surface, outline_color, (10, piece_size-20, piece_size-20, 15), 3)
                pygame.draw.rect(surface, main_color, (15, piece_size-35, piece_size-30, 20))
                pygame.draw.rect(surface, outline_color, (15, piece_size-35, piece_size-30, 20), 3)
                # Tower body
                pygame.draw.rect(surface, main_color, (20, 20, piece_size-40, piece_size-55))
                pygame.draw.rect(surface, outline_color, (20, 20, piece_size-40, piece_size-55), 3)
                # Battlements
                pygame.draw.rect(surface, main_color, (18, 12, piece_size-36, 12))
                pygame.draw.rect(surface, outline_color, (18, 12, piece_size-36, 12), 3)
                pygame.draw.rect(surface, outline_color, (24, 12, 8, 8))
                pygame.draw.rect(surface, outline_color, (center_x-4, 12, 8, 8))
                pygame.draw.rect(surface, outline_color, (piece_size-32, 12, 8, 8))
                
            elif piece_type == 'b':  # Bishop
                # Base
                pygame.draw.ellipse(surface, outline_color, (10, piece_size-20, piece_size-20, 15), 3)
                pygame.draw.rect(surface, main_color, (15, piece_size-35, piece_size-30, 20))
                pygame.draw.rect(surface, outline_color, (15, piece_size-35, piece_size-30, 20), 3)
                # Body
                pygame.draw.polygon(surface, main_color, [
                    (center_x, 15), (center_x-15, piece_size-35), (center_x+15, piece_size-35)
                ])
                pygame.draw.polygon(surface, outline_color, [
                    (center_x, 15), (center_x-15, piece_size-35), (center_x+15, piece_size-35)
                ], 3)
                # Ball on top
                pygame.draw.circle(surface, main_color, (center_x, 15), 6)
                pygame.draw.circle(surface, outline_color, (center_x, 15), 6, 2)
                # Slit
                pygame.draw.circle(surface, outline_color, (center_x, 12), 3, 2)
                # Decorative line
                pygame.draw.circle(surface, outline_color, (center_x, piece_size-50), 8, 2)
                
            elif piece_type == 'n':  # Knight
                # Base
                pygame.draw.ellipse(surface, outline_color, (10, piece_size-20, piece_size-20, 15), 3)
                pygame.draw.rect(surface, main_color, (15, piece_size-35, piece_size-30, 20))
                pygame.draw.rect(surface, outline_color, (15, piece_size-35, piece_size-30, 20), 3)
                # Horse head
                pygame.draw.polygon(surface, main_color, [
                    (center_x-10, piece_size-35), (center_x-10, 25),
                    (center_x, 10), (center_x+12, 15), (center_x+15, 25),
                    (center_x+10, 35), (center_x+5, piece_size-35)
                ])
                pygame.draw.polygon(surface, outline_color, [
                    (center_x-10, piece_size-35), (center_x-10, 25),
                    (center_x, 10), (center_x+12, 15), (center_x+15, 25),
                    (center_x+10, 35), (center_x+5, piece_size-35)
                ], 3)
                # Eye
                pygame.draw.circle(surface, outline_color, (center_x+5, 22), 2)
                # Mane
                pygame.draw.arc(surface, outline_color, (center_x-12, 18, 15, 15), 0, 3.14, 2)
                
            elif piece_type == 'p':  # Pawn
                # Base
                pygame.draw.ellipse(surface, outline_color, (15, piece_size-20, piece_size-30, 15), 3)
                # Body
                pygame.draw.polygon(surface, main_color, [
                    (center_x, 25), (center_x-12, piece_size-20), (center_x+12, piece_size-20)
                ])
                pygame.draw.polygon(surface, outline_color, [
                    (center_x, 25), (center_x-12, piece_size-20), (center_x+12, piece_size-20)
                ], 3)
                # Head
                pygame.draw.circle(surface, main_color, (center_x, 25), 10)
                pygame.draw.circle(surface, outline_color, (center_x, 25), 10, 3)
            
            self.pieces[piece_char] = surface
    
    def draw_board(self):
        """Draw the chess board"""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                color = WHITE if (row + col) % 2 == 0 else BLACK
                pygame.draw.rect(self.screen, color,
                               (col * SQUARE_SIZE, row * SQUARE_SIZE, 
                                SQUARE_SIZE, SQUARE_SIZE))
        
        # Draw coordinates
        coord_font = pygame.font.Font(None, 20)
        for i in range(8):
            # Files (a-h)
            file_label = coord_font.render(chr(97 + i), True, TEXT_COLOR)
            self.screen.blit(file_label, (i * SQUARE_SIZE + SQUARE_SIZE - 15, 
                                         WINDOW_SIZE - 15))
            # Ranks (1-8)
            rank_label = coord_font.render(str(8 - i), True, TEXT_COLOR)
            self.screen.blit(rank_label, (5, i * SQUARE_SIZE + 5))
    
    def draw_highlights(self):
        """Draw highlighted squares for valid moves and predictions"""
        # Highlight selected square
        if self.selected_square:
            row, col = self.selected_square
            s = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
            s.set_alpha(128)
            s.fill(SELECTED_COLOR[:3])
            self.screen.blit(s, (col * SQUARE_SIZE, row * SQUARE_SIZE))
        
        # Highlight valid moves
        for row, col in self.board.valid_moves:
            s = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
            s.set_alpha(128)
            s.fill(HIGHLIGHT_COLOR[:3])
            self.screen.blit(s, (col * SQUARE_SIZE, row * SQUARE_SIZE))
        
        # Highlight predicted moves
        if self.show_predictions and self.predicted_moves:
            for move in self.predicted_moves:
                from_pos, to_pos = move
                to_row, to_col = to_pos
                s = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
                s.set_alpha(100)
                s.fill(PREDICTION_COLOR[:3])
                self.screen.blit(s, (to_col * SQUARE_SIZE, to_row * SQUARE_SIZE))
    
    def draw_pieces(self):
        """Draw chess pieces on the board"""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board.get_piece(row, col)
                if piece and (row, col) != self.dragging_piece:
                    piece_img = self.pieces[piece]
                    x = col * SQUARE_SIZE + 10  # 10 pixel padding
                    y = row * SQUARE_SIZE + 10  # 10 pixel padding
                    self.screen.blit(piece_img, (x, y))
        
        # Draw dragging piece
        if self.dragging_piece and self.drag_pos:
            row, col = self.dragging_piece
            piece = self.board.get_piece(row, col)
            if piece:
                piece_img = self.pieces[piece]
                x = self.drag_pos[0] - piece_img.get_width() // 2
                y = self.drag_pos[1] - piece_img.get_height() // 2
                self.screen.blit(piece_img, (x, y))
    
    def draw_panel(self):
        """Draw the information panel"""
        panel_x = WINDOW_SIZE
        panel_width = 300
        
        # Background
        pygame.draw.rect(self.screen, PANEL_BG, (panel_x, 0, panel_width, WINDOW_SIZE))
        
        # Title
        title = self.title_font.render("Chess AI", True, TEXT_COLOR)
        self.screen.blit(title, (panel_x + 70, 20))
        
        # Current turn
        turn_text = "White's Turn" if self.board.white_to_move else "Black's Turn"
        turn_color = (255, 255, 255) if self.board.white_to_move else (0, 0, 0)
        turn_bg = pygame.Surface((260, 40))
        turn_bg.fill(turn_color)
        self.screen.blit(turn_bg, (panel_x + 20, 70))
        turn_label = self.font.render(turn_text, True, 
                                     (0, 0, 0) if self.board.white_to_move else (255, 255, 255))
        self.screen.blit(turn_label, (panel_x + 60, 78))
        
        # Board evaluation
        eval_score = self.board.evaluate_board()
        eval_text = f"Eval: {eval_score / 100:.1f}"
        eval_label = self.font.render(eval_text, True, TEXT_COLOR)
        self.screen.blit(eval_label, (panel_x + 20, 130))
        
        # Move count
        move_text = f"Moves: {len(self.board.move_history)}"
        move_label = self.font.render(move_text, True, TEXT_COLOR)
        self.screen.blit(move_label, (panel_x + 20, 170))
        
        # Predictions section
        pred_title = self.font.render("AI Predictions:", True, TEXT_COLOR)
        self.screen.blit(pred_title, (panel_x + 20, 220))
        
        if self.show_predictions and self.predicted_moves:
            for i, move in enumerate(self.predicted_moves[:3]):
                from_pos, to_pos = move
                from_notation = f"{chr(97 + from_pos[1])}{8 - from_pos[0]}"
                to_notation = f"{chr(97 + to_pos[1])}{8 - to_pos[0]}"
                move_text = f"{i+1}. {from_notation} → {to_notation}"
                move_label = self.font.render(move_text, True, TEXT_COLOR)
                self.screen.blit(move_label, (panel_x + 30, 260 + i * 35))
        
        # Controls
        controls_title = self.font.render("Controls:", True, TEXT_COLOR)
        self.screen.blit(controls_title, (panel_x + 20, 420))
        
        controls = [
            "Click: Select piece",
            "Drag: Move piece",
            "P: Toggle predictions",
            "A: AI move",
            "R: Reset game",
            "ESC: Quit"
        ]
        
        for i, control in enumerate(controls):
            control_label = self.font.render(control, True, TEXT_COLOR)
            self.screen.blit(control_label, (panel_x + 20, 460 + i * 30))
    
    def get_square_from_mouse(self, pos: Tuple[int, int]) -> Optional[Tuple[int, int]]:
        """Convert mouse position to board square"""
        x, y = pos
        if 0 <= x < WINDOW_SIZE and 0 <= y < WINDOW_SIZE:
            col = x // SQUARE_SIZE
            row = y // SQUARE_SIZE
            return (row, col)
        return None
    
    def handle_click(self, pos: Tuple[int, int]):
        """Handle mouse click"""
        square = self.get_square_from_mouse(pos)
        if not square:
            return
        
        row, col = square
        piece = self.board.get_piece(row, col)
        
        # If no piece selected, select this piece
        if not self.selected_square:
            if piece and self.board.is_white_piece(piece) == self.board.white_to_move:
                self.selected_square = (row, col)
                self.board.valid_moves = self.board.get_valid_moves(row, col)
                self.update_predictions()
        else:
            # Try to make a move
            from_row, from_col = self.selected_square
            if self.board.make_move(from_row, from_col, row, col):
                self.selected_square = None
                self.board.valid_moves = []
                self.update_predictions()
            else:
                # Select new piece
                if piece and self.board.is_white_piece(piece) == self.board.white_to_move:
                    self.selected_square = (row, col)
                    self.board.valid_moves = self.board.get_valid_moves(row, col)
                else:
                    self.selected_square = None
                    self.board.valid_moves = []
    
    def handle_drag_start(self, pos: Tuple[int, int]):
        """Handle start of drag"""
        square = self.get_square_from_mouse(pos)
        if square:
            row, col = square
            piece = self.board.get_piece(row, col)
            if piece and self.board.is_white_piece(piece) == self.board.white_to_move:
                self.dragging_piece = (row, col)
                self.drag_pos = pos
                self.board.valid_moves = self.board.get_valid_moves(row, col)
    
    def handle_drag(self, pos: Tuple[int, int]):
        """Handle drag movement"""
        if self.dragging_piece:
            self.drag_pos = pos
    
    def handle_drag_end(self, pos: Tuple[int, int]):
        """Handle end of drag"""
        if self.dragging_piece:
            square = self.get_square_from_mouse(pos)
            if square:
                from_row, from_col = self.dragging_piece
                to_row, to_col = square
                if self.board.make_move(from_row, from_col, to_row, to_col):
                    self.update_predictions()
            
            self.dragging_piece = None
            self.drag_pos = None
            self.board.valid_moves = []
    
    def update_predictions(self):
        """Update AI move predictions"""
        self.predicted_moves = self.ai.get_top_moves(self.board, 3)
    
    def make_ai_move(self):
        """Let AI make a move"""
        if not self.ai_thinking:
            self.ai_thinking = True
            best_move = self.ai.get_best_move(self.board)
            if best_move:
                from_pos, to_pos = best_move
                self.board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
                self.update_predictions()
            self.ai_thinking = False
    
    def reset_game(self):
        """Reset the game"""
        self.board = ChessBoard()
        self.selected_square = None
        self.dragging_piece = None
        self.drag_pos = None
        self.predicted_moves = []
        self.update_predictions()
    
    def run(self):
        """Main game loop"""
        self.update_predictions()
        
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        self.handle_drag_start(event.pos)
                
                elif event.type == pygame.MOUSEMOTION:
                    self.handle_drag(event.pos)
                
                elif event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:  # Left click
                        if self.dragging_piece:
                            self.handle_drag_end(event.pos)
                        else:
                            self.handle_click(event.pos)
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_p:
                        self.show_predictions = not self.show_predictions
                    elif event.key == pygame.K_a:
                        self.make_ai_move()
            
            # Draw everything
            self.screen.fill((50, 50, 50))
            self.draw_board()
            self.draw_highlights()
            self.draw_pieces()
            self.draw_panel()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    """Main entry point"""
    game = ChessGUI()
    game.run()


if __name__ == "__main__":
    main()
