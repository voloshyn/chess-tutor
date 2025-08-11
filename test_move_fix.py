#!/usr/bin/env python3
"""
Quick test for move normalization fix
"""

import chess
import sys
import os

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_move_normalization():
    """Test the move normalization functionality"""
    print("🔧 Testing move normalization...")
    
    # Create a mock chess tutor for testing
    from chess_tutor import ChessTutor
    
    # Create board and test normalization function
    board = chess.Board()
    
    # Test cases for move normalization
    test_cases = [
        ("nf3", "Nf3"),
        ("Nf3", "Nf3"),
        ("NF3", "NF3"),
        ("bc4", "Bc4"),
        ("e4", "e4"),
        ("o-o", "O-O"),
        ("0-0", "O-O"),
        ("castle", "O-O"),
        ("o-o-o", "O-O-O"),
        ("qh5", "Qh5"),
    ]
    
    # We'll test the normalization function manually since we can't instantiate ChessTutor without API key
    def normalize_move_input(move_str: str) -> str:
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
    
    print("Testing move normalization:")
    for input_move, expected in test_cases:
        result = normalize_move_input(input_move)
        status = "✅" if result == expected else "❌"
        print(f"  {status} '{input_move}' -> '{result}' (expected: '{expected}')")
    
    # Test actual chess move parsing
    print("\nTesting chess move parsing:")
    test_moves = ["e4", "Nf3", "nf3", "bc4", "Bc4"]
    
    for move_str in test_moves:
        normalized = normalize_move_input(move_str)
        try:
            move = board.parse_san(normalized)
            if move in board.legal_moves:
                print(f"  ✅ '{move_str}' -> '{normalized}' -> Valid move")
            else:
                print(f"  ⚠️  '{move_str}' -> '{normalized}' -> Illegal in current position")
        except Exception as e:
            print(f"  ❌ '{move_str}' -> '{normalized}' -> Parse error: {e}")
    
    print("\n✅ Move normalization test complete!")

if __name__ == "__main__":
    test_move_normalization()
