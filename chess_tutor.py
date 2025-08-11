#!/usr/bin/env python3
"""
Chess Tutor - A RAG-powered chess application for practicing without looking at the board.
"""

import argparse
import chess
import chess.engine
import re
import sys
from typing import List, Dict, Optional, Tuple
from ai import create_openai, LLM


class ChessRAG:
    """RAG system for chess knowledge and move suggestions."""
    
    def __init__(self, llm: LLM):
        self.llm = llm
        self.chess_knowledge = self._load_chess_knowledge()
    
    def _load_chess_knowledge(self) -> str:
        """Load chess opening principles and basic knowledge."""
        return """
        Chess Opening Principles:
        1. Control the center with pawns (e4, d4, e5, d5)
        2. Develop knights before bishops
        3. Castle early for king safety
        4. Don't move the same piece twice in the opening
        5. Connect your rooks
        
        Tactical Patterns:
        - Fork: Attack two pieces at once
        - Pin: Attack a piece that cannot move without exposing a more valuable piece
        - Skewer: Force a valuable piece to move and capture a less valuable piece behind it
        - Discovered attack: Move one piece to reveal an attack from another
        
        Endgame Principles:
        - King activity is crucial
        - Passed pawns are powerful
        - Centralize your king
        - Opposition in king and pawn endgames
        """
    
    def get_move_suggestion(self, board: chess.Board, difficulty: int) -> str:
        """Get a move suggestion based on difficulty level."""
        board_state = self._describe_board_state(board)
        legal_moves = [move.uci() for move in board.legal_moves]
        
        # Adjust AI personality based on difficulty
        if difficulty < 1400:
            personality = "a beginner chess player who makes simple, safe moves"
        elif difficulty < 1600:
            personality = "an intermediate chess player who looks for basic tactics"
        elif difficulty < 1800:
            personality = "an advanced chess player who considers strategy and tactics"
        else:
            personality = "an expert chess player who plays precise, sophisticated moves"
        
        system_prompt = f"""You are {personality} with an ELO rating around {difficulty}.
        
        Chess Knowledge:
        {self.chess_knowledge}
        
        Analyze the position and suggest the best move considering your skill level.
        Provide only the move in algebraic notation (like e4, Nf3, O-O, etc.), no explanation."""
        
        user_prompt = f"""Current board position (FEN): {board.fen()}
        
        Board state:
        {board_state}
        
        Legal moves available: {', '.join(legal_moves[:20])}...
        
        What is your move?"""
        
        try:
            response = self.llm.query(system_prompt, user_prompt)
            return response.strip()
        except Exception as e:
            print(f"Error getting AI move: {e}")
            # Fallback to a random legal move
            import random
            return str(random.choice(list(board.legal_moves)))
    
    def answer_question(self, board: chess.Board, question: str) -> str:
        """Answer questions about the current board state."""
        board_state = self._describe_board_state(board)
        
        system_prompt = f"""You are a chess coach helping a student understand the game.
        
        Chess Knowledge:
        {self.chess_knowledge}
        
        Answer the student's question about the current position clearly and educationally."""
        
        user_prompt = f"""Current board position (FEN): {board.fen()}
        
        Board state:
        {board_state}
        
        Student's question: {question}"""
        
        try:
            return self.llm.query(system_prompt, user_prompt)
        except Exception as e:
            return f"Sorry, I couldn't process your question: {e}"
    
    def get_hint(self, board: chess.Board) -> str:
        """Get a hint for the current position."""
        board_state = self._describe_board_state(board)
        
        system_prompt = f"""You are a helpful chess coach providing hints.
        
        Chess Knowledge:
        {self.chess_knowledge}
        
        Give a helpful hint about what to look for in this position. Don't give the exact move, 
        but guide the player's thinking."""
        
        user_prompt = f"""Current board position (FEN): {board.fen()}
        
        Board state:
        {board_state}
        
        What should the player be thinking about in this position?"""
        
        try:
            return self.llm.query(system_prompt, user_prompt)
        except Exception as e:
            return f"Sorry, I couldn't generate a hint: {e}"
    
    def _describe_board_state(self, board: chess.Board) -> str:
        """Create a text description of the board state."""
        description = []
        
        # Current turn
        description.append(f"Turn: {'White' if board.turn else 'Black'}")
        
        # Castling rights
        if board.has_kingside_castling_rights(chess.WHITE):
            description.append("White can castle kingside")
        if board.has_queenside_castling_rights(chess.WHITE):
            description.append("White can castle queenside")
        if board.has_kingside_castling_rights(chess.BLACK):
            description.append("Black can castle kingside")
        if board.has_queenside_castling_rights(chess.BLACK):
            description.append("Black can castle queenside")
        
        # Check status
        if board.is_check():
            description.append("King is in check!")
        
        # Material count
        white_material = self._count_material(board, chess.WHITE)
        black_material = self._count_material(board, chess.BLACK)
        description.append(f"Material: White {white_material}, Black {black_material}")
        
        # En passant
        if board.ep_square:
            description.append(f"En passant possible on {chess.square_name(board.ep_square)}")
        
        # Move count
        description.append(f"Move number: {board.fullmove_number}")
        
        return "\n".join(description)
    
    def _count_material(self, board: chess.Board, color: chess.Color) -> int:
        """Count material value for a color."""
        values = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3, 
                 chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 0}
        
        total = 0
        for square in chess.SQUARES:
            piece = board.piece_at(square)
            if piece and piece.color == color:
                total += values[piece.piece_type]
        return total


class ChessTutor:
    """Main chess tutor application."""
    
    def __init__(self, difficulty: int = 1500):
        self.board = chess.Board()
        self.difficulty = difficulty
        self.llm = create_openai()
        self.rag = ChessRAG(self.llm)
        self.move_history = []
        
    def display_board_ascii(self) -> str:
        """Display the board in ASCII format."""
        return str(self.board)
    
    def display_position_text(self) -> str:
        """Display current position in text format."""
        lines = []
        lines.append("Current Position:")
        lines.append("=" * 40)
        
        # Show last move if any
        if self.move_history:
            lines.append(f"Last move: {self.move_history[-1]}")
        
        lines.append(f"Turn: {'White' if self.board.turn else 'Black'}")
        lines.append(f"Move number: {self.board.fullmove_number}")
        
        if self.board.is_check():
            lines.append("⚠️  CHECK!")
        
        if self.board.is_checkmate():
            lines.append("🏁 CHECKMATE!")
        elif self.board.is_stalemate():
            lines.append("🤝 STALEMATE!")
        elif self.board.is_insufficient_material():
            lines.append("🤝 DRAW - Insufficient material")
        
        return "\n".join(lines)
    
    def _normalize_move_input(self, move_str: str) -> str:
        """Normalize move input to handle common variations."""
        move = move_str.strip()
        
        # Handle castling variations
        if move.lower() in ['o-o', '0-0', 'oo', 'castle', 'short castle']:
            return 'O-O'
        elif move.lower() in ['o-o-o', '0-0-0', 'ooo', 'long castle', 'queenside castle']:
            return 'O-O-O'
        
        # Handle piece moves - capitalize first letter if it's a piece
        if len(move) >= 2:
            first_char = move[0].upper()
            if first_char in 'NBRQK':  # Knight, Bishop, Rook, Queen, King
                return first_char + move[1:]
        
        # Handle pawn moves (lowercase is fine)
        return move
    
    def make_player_move(self, move_str: str) -> bool:
        """Process player's move."""
        try:
            # Handle different move formats
            move_str = move_str.strip()
            
            # Normalize move format for better user experience
            normalized_move = self._normalize_move_input(move_str)
            
            # Try to parse as SAN (Standard Algebraic Notation)
            try:
                move = self.board.parse_san(normalized_move)
            except:
                # Try to parse as UCI format
                try:
                    move = chess.Move.from_uci(normalized_move.lower())
                except:
                    # Try original input as fallback
                    try:
                        move = self.board.parse_san(move_str)
                    except:
                        print(f"Invalid move format: {move_str}")
                        print("Try moves like: e4, Nf3, O-O, Qh4, etc.")
                        return False
            
            if move in self.board.legal_moves:
                san_move = self.board.san(move)
                self.board.push(move)
                self.move_history.append(san_move)
                return True
            else:
                print(f"Illegal move: {move_str}")
                return False
                
        except Exception as e:
            print(f"Error processing move: {e}")
            return False
    
    def make_ai_move(self) -> bool:
        """Make AI move."""
        if self.board.is_game_over():
            return False
        
        try:
            ai_move_str = self.rag.get_move_suggestion(self.board, self.difficulty)
            
            # Try to parse the AI's move
            try:
                ai_move = self.board.parse_san(ai_move_str)
            except:
                # If SAN parsing fails, try to find a legal move that matches
                ai_move = None
                for legal_move in self.board.legal_moves:
                    if ai_move_str.lower() in self.board.san(legal_move).lower():
                        ai_move = legal_move
                        break
                
                if not ai_move:
                    # Fallback to a random legal move
                    import random
                    ai_move = random.choice(list(self.board.legal_moves))
            
            san_move = self.board.san(ai_move)
            current_move_number = self.board.fullmove_number
            self.board.push(ai_move)
            self.move_history.append(san_move)
            print(f"#{current_move_number}.{san_move}")
            return True
            
        except Exception as e:
            print(f"Error with AI move: {e}")
            return False
    
    def handle_question(self, question: str) -> str:
        """Handle player's question about the position."""
        return self.rag.answer_question(self.board, question)
    
    def get_hint(self) -> str:
        """Get a hint for the current position."""
        return self.rag.get_hint(self.board)
    
    def run(self):
        """Main game loop."""
        print("🏆 Welcome to Chess Tutor!")
        print(f"🤖 AI Difficulty: {self.difficulty} ELO")
        print("\nCommands:")
        print("  - Enter moves in algebraic notation (e.g., e4, Nf3, O-O)")
        print("  - 'board' - Show current board position")
        print("  - 'hint' - Get a hint for your move")
        print("  - 'question <your question>' - Ask about the position")
        print("  - 'quit' - Exit the game")
        print("  - 'help' - Show this help")
        print("\nYou are playing as White. Make your first move!")
        print()
        
        while not self.board.is_game_over():
            if self.board.turn == chess.WHITE:
                # Player's turn
                user_input = input(f"#{self.board.fullmove_number}.").strip().lower()
                
                if user_input == 'quit':
                    print("Thanks for playing!")
                    break
                elif user_input == 'board':
                    print(self.display_board_ascii())
                    continue
                elif user_input == 'hint':
                    hint = self.get_hint()
                    print(f"💡 Hint: {hint}")
                    continue
                elif user_input.startswith('question '):
                    question = user_input[9:]  # Remove 'question ' prefix
                    answer = self.handle_question(question)
                    print(f"🎓 Coach: {answer}")
                    continue
                elif user_input == 'help':
                    print("\nCommands:")
                    print("  - Enter moves in algebraic notation (e.g., e4, Nf3, O-O)")
                    print("  - 'board' - Show current board position")
                    print("  - 'hint' - Get a hint for your move")
                    print("  - 'question <your question>' - Ask about the position")
                    print("  - 'quit' - Exit the game")
                    print("  - 'help' - Show this help")
                    continue
                else:
                    if self.make_player_move(user_input):
                        if self.board.is_game_over():
                            break
                    else:
                        continue
            else:
                # AI's turn
                if not self.make_ai_move():
                    break
        
        # Game over
        print("\n" + "="*50)
        print("GAME OVER")
        print("="*50)
        
        if self.board.is_checkmate():
            winner = "Black" if self.board.turn else "White"
            print(f"🏆 {winner} wins by checkmate!")
        elif self.board.is_stalemate():
            print("🤝 Draw by stalemate!")
        elif self.board.is_insufficient_material():
            print("🤝 Draw by insufficient material!")
        elif self.board.is_seventyfive_moves():
            print("🤝 Draw by 75-move rule!")
        elif self.board.is_fivefold_repetition():
            print("🤝 Draw by repetition!")
        
        print(f"\nGame lasted {len(self.move_history)} moves.")
        print("Thanks for playing Chess Tutor!")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Chess Tutor - Practice chess without looking at the board")
    parser.add_argument(
        "--difficulty", 
        type=int, 
        default=1500,
        help="AI difficulty level (ELO rating, 1200-2000). Default: 1500"
    )
    
    args = parser.parse_args()
    
    # Validate difficulty range
    if args.difficulty < 1200 or args.difficulty > 2000:
        print("Error: Difficulty must be between 1200 and 2000 ELO")
        sys.exit(1)
    
    try:
        tutor = ChessTutor(difficulty=args.difficulty)
        tutor.run()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
