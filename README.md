# Chess Tutor - RAG-Powered Chess Practice

A command-line chess application that allows you to practice chess without looking at the board. Uses AI to provide intelligent opponents at different skill levels and can answer questions about positions.

## Features

- 🎯 **Blind Chess Practice**: Play chess using only algebraic notation
- 🤖 **AI Opponents**: Configurable difficulty from 1200-2000 ELO
- 🧠 **RAG-Powered Coaching**: Ask questions about positions and get hints
- 📝 **Natural Language Interface**: Understand chess concepts through conversation
- 🎮 **Interactive Commands**: Easy-to-use command system

## Setup

1. **Clone/Download** this repository
2. **Run the setup script**:
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```
3. **Set your OpenAI API key**:
   ```bash
   export OPENAI_API_KEY='your-openai-api-key-here'
   ```

## Usage

### Basic Usage

```bash
# Activate virtual environment
source venv/bin/activate

# Start a game with default difficulty (1500 ELO)
python chess_tutor.py

# Start a game with specific difficulty
python chess_tutor.py --difficulty 1800
```

### In-Game Commands

- **Make moves**: Enter moves in algebraic notation (e.g., `e4`, `Nf3`, `O-O`)
- **`board`**: Display the current board position in ASCII
- **`hint`**: Get a strategic hint for your next move
- **`question <your question>`**: Ask about the current position
- **`help`**: Show available commands
- **`quit`**: Exit the game

### Example Game Session

```
🏆 Welcome to Chess Tutor!
🤖 AI Difficulty: 1500 ELO

You are playing as White. Make your first move!

#1.e4
#1.e5
#2.nf3
#2.Nf6
#3.bc4
#3.Nc6
#4.c3
#4.Bc5
#5.d4
#5.O-O
#6.hint
💡 Hint: In this position, you have a couple of key principles you need to keep in mind.
Firstly, it's your turn and you haven't castled yet. According to the opening principles, castling early for king safety is important. So, consider if it's the right time to do that.
Secondly, your bishop and knight are developed, but your queen and other pieces are still on their initial squares. You should be looking for opportunities to develop your remaining pieces and connect your rooks.
Lastly, look at the center control. You have advanced your d and e pawns, which is good, but your opponent also has a strong presence in the center. Try to find ways to challenge or undermine their control.
Remember, every move should have a purpose. Whether it's developing a piece, protecting the king, or controlling the center, always have a plan.
#6.
```

## Command Line Options

```bash
python chess_tutor.py --help
```

- `--difficulty`: Set AI difficulty level (1200-2000 ELO, default: 1500)

## Move Notation

The application accepts standard algebraic notation with flexible formatting:

- **Pawn moves**: `e4`, `d5`, `exd5` (capture)
- **Piece moves**: `Nf3`, `nf3`, `Bb5`, `bb5`, `Qh4`, `qh4` (case-insensitive for pieces)
- **Castling**: `O-O`, `o-o`, `0-0`, `castle` (kingside), `O-O-O`, `o-o-o`, `0-0-0` (queenside)
- **Check**: `Nf3+`, `Qh5+`
- **Promotion**: `e8=Q`, `a1=N`

The application automatically normalizes move input, so `nf3`, `Nf3`, and `NF3` all work the same way.

## Dependencies

- `python-chess`: Chess game logic and move validation
- `openai`: GPT integration for AI responses
- `sentence-transformers`: For RAG capabilities
- `faiss-cpu`: Vector search for chess knowledge
- `langchain`: Framework for LLM applications

## Configuration

### AI Models

The application uses OpenAI's GPT-4 by default. You can modify the model in the code:

```python
# In chess_tutor.py, ChessTutor.__init__()
self.llm = create_openai(model="gpt-3.5-turbo")  # Use GPT-3.5 for faster/cheaper responses
```

### Difficulty Levels

- **1200-1399**: Beginner level, makes simple moves
- **1400-1599**: Intermediate level, looks for basic tactics
- **1600-1799**: Advanced level, considers strategy and tactics
- **1800-2000**: Expert level, plays sophisticated moves

## Troubleshooting

### Common Issues

1. **Import errors**: Make sure you've activated the virtual environment and installed dependencies
2. **API key errors**: Ensure your OpenAI API key is set correctly
3. **Move parsing errors**: The application is flexible with move formats:
   - Use algebraic notation: `e4`, `Nf3`, `Bc4`, `O-O`
   - Case doesn't matter for pieces: `nf3` = `Nf3`
   - Try variations for castling: `o-o`, `0-0`, `castle`
   - If a move doesn't work, try the `board` command to see the current position

### Getting Help

The application provides helpful error messages for invalid moves and has a built-in help system. Use the `help` command during gameplay for assistance.

**Example of valid moves after 1.e4 e5:**

- `nf3`, `Nf3`, or `NF3` (knight to f3)
- `bc4`, `Bc4` (bishop to c4)
- `f4` (pawn to f4)
- `d3` (pawn to d3)

## Advanced Usage

### Custom Prompts

You can modify the chess knowledge base and AI personalities by editing the `ChessRAG` class in `chess_tutor.py`.

### Adding New Features

The modular design makes it easy to add features like:

- Opening book integration
- Position analysis
- Game saving/loading
- Multiple AI personalities

## Quick Start

1. **Run the setup script**: `./setup.sh`
2. **Set your API key**: `export OPENAI_API_KEY='your-key-here'`
3. **Start playing**: `python chess_tutor.py --difficulty 1500`

## Testing

Run the test suite to verify everything is working:

```bash
python test_chess_tutor.py
```

Run the demo to see features without needing an API key:

```bash
python demo.py
```

## License
This project is open source. Feel free to modify and distribute according to your needs.
