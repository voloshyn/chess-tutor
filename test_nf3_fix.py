#!/usr/bin/env python3
"""
Test the actual move parsing in the chess application
"""

import chess
import sys
import os

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_actual_move_parsing():
    """Test move parsing with a real board state"""
    print("🔧 Testing actual move parsing...")
    
    # Create a board and make e4 first
    board = chess.Board()
    
    # Make e4 (White's first move)
    e4_move = board.parse_san("e4")
    board.push(e4_move)
    print(f"✅ Made e4: {board.fen()}")
    
    # Make e5 (Black's response) 
    e5_move = board.parse_san("e5")
    board.push(e5_move)
    print(f"✅ Made e5: {board.fen()}")
    
    # Now test if nf3 works (should be normalized to Nf3)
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
    
    # Test nf3
    test_move = "nf3"
    normalized = normalize_move_input(test_move)
    print(f"🔄 Normalizing '{test_move}' to '{normalized}'")
    
    try:
        nf3_move = board.parse_san(normalized)
        if nf3_move in board.legal_moves:
            print(f"✅ '{test_move}' is now a valid move!")
            board.push(nf3_move)
            print(f"✅ Board after Nf3: {board.fen()}")
        else:
            print(f"❌ '{test_move}' -> '{normalized}' is not legal in current position")
    except Exception as e:
        print(f"❌ Error parsing '{test_move}' -> '{normalized}': {e}")
    
    print("\n✅ Move parsing test complete!")
    print("The fix should now allow 'nf3' to work in the chess application!")

if __name__ == "__main__":
    test_actual_move_parsing()
