# LinguaCLI

> Interactive language learning powered by Claude AI

LinguaCLI is a command-line tool that helps you learn languages through AI-powered conversations, vocabulary exercises, grammar lessons, and realistic scenario practice.

## Features

- **Conversational Practice**: Have natural conversations with an AI tutor in your target language
- **Vocabulary Building**: Learn new words with flashcards, quizzes, and contextual examples
- **Grammar Lessons**: Master grammar concepts with clear explanations and interactive exercises
- **Scenario Role-Play**: Practice real-world situations like ordering at restaurants, checking into hotels, and more
- **Progress Tracking**: Track your learning journey with SQLite-based progress tracking
- **Beautiful Terminal UI**: Enjoy a rich, colorful CLI experience powered by Rich

## Installation

### Prerequisites

- Python 3.10 or higher
- An Anthropic API key ([get one here](https://console.anthropic.com/))

### Install from source

```bash
# Clone the repository
git clone <your-repo-url>
cd LinguaCLI

# Install in development mode
pip install -e .

# Or install with dev dependencies
pip install -e ".[dev]"
```

## Quick Start

### 1. Set up your API key

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:

```
ANTHROPIC_API_KEY=your_api_key_here
```

### 2. Run the setup

```bash
linguacli setup
```

### 3. Start learning!

```bash
# Start a conversation in Spanish
linguacli conversation --language Spanish --level beginner

# Practice French vocabulary
linguacli vocabulary --language French --topic food --count 10

# Learn German grammar
linguacli grammar --language German --topic "past tense"

# Practice a restaurant scenario in Italian
linguacli scenario --language Italian --scenario restaurant

# Check your progress
linguacli progress
```

## Commands

### `linguacli conversation`

Start an interactive conversation practice session.

**Options:**
- `--language, -l`: Target language to practice (required)
- `--level, -v`: Your proficiency level (`beginner`, `intermediate`, `advanced`)

**Example:**
```bash
linguacli conversation -l Japanese -v intermediate
```

### `linguacli vocabulary`

Practice vocabulary with flashcards and quizzes.

**Options:**
- `--language, -l`: Target language (required)
- `--count, -c`: Number of vocabulary items (default: 10)
- `--topic, -t`: Specific topic (e.g., 'travel', 'business', 'food')

**Example:**
```bash
linguacli vocabulary -l French -c 15 -t travel
```

### `linguacli grammar`

Learn grammar rules with explanations and exercises.

**Options:**
- `--language, -l`: Target language (required)
- `--topic, -t`: Grammar topic (e.g., 'conditionals', 'past tense')

**Example:**
```bash
linguacli grammar -l Spanish -t "subjunctive mood"
```

### `linguacli scenario`

Practice real-world scenarios through role-playing.

**Options:**
- `--language, -l`: Target language (required)
- `--scenario, -s`: Specific scenario type

**Available scenarios:**
- `restaurant` - Ordering food, asking about menu items
- `airport` - Checking in, asking for directions
- `hotel` - Checking in/out, requesting services
- `shopping` - Asking about products, making purchases
- `meeting` - Professional introductions and small talk
- `interview` - Job interview practice
- `doctor` - Describing symptoms, medical appointments
- `customs` - Immigration and customs interactions

**Example:**
```bash
linguacli scenario -l Italian -s restaurant
```

### `linguacli progress`

View your learning progress and statistics.

**Options:**
- `--language, -l`: Filter by specific language

**Example:**
```bash
linguacli progress --language Spanish
```

### `linguacli setup`

Run the initial setup and configuration wizard.

## Configuration

### Environment Variables

Create a `.env` file with the following options:

```env
# Required
ANTHROPIC_API_KEY=your_api_key_here

# Optional
DATABASE_URL=sqlite:///linguacli.db
CLAUDE_MODEL=claude-sonnet-4-5-20250929
DEBUG=false
DEFAULT_LEVEL=intermediate
MAX_CONVERSATION_TOKENS=1024
DEFAULT_VOCABULARY_COUNT=10
```

### Supported Languages

LinguaCLI supports learning any language, but is optimized for:

Spanish, French, German, Italian, Portuguese, Chinese (Mandarin), Japanese, Korean, Russian, Arabic, Hindi, Dutch, Swedish, Turkish, Polish, Vietnamese, Thai, Greek, and many more!

## Project Structure

```
linguacli/
├── src/linguacli/
│   ├── __init__.py
│   ├── cli.py              # Main CLI entry point
│   ├── tutor.py            # Claude API integration
│   ├── conversation.py     # Conversation management
│   ├── exercises.py        # Exercise generators
│   ├── progress.py         # Progress tracking
│   ├── prompts/            # System prompt templates
│   │   ├── conversation.txt
│   │   ├── vocabulary.txt
│   │   ├── grammar.txt
│   │   └── scenario.txt
│   └── config/             # Configuration files
│       └── settings.py
├── tests/
├── pyproject.toml
├── README.md
├── .env.example
└── .gitignore
```

## Development

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
# Format code with black
black src/

# Lint with ruff
ruff check src/
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Roadmap

- [ ] Implement full interactive conversation mode
- [ ] Add vocabulary spaced repetition system
- [ ] Implement grammar exercise feedback
- [ ] Add scenario completion with detailed feedback
- [ ] Export progress to CSV/PDF
- [ ] Add pronunciation practice (with speech-to-text)
- [ ] Multi-user support with profiles
- [ ] Lesson plans and structured courses
- [ ] Integration with popular language learning resources
- [ ] Mobile companion app

## Tips for Effective Learning

1. **Practice Daily**: Even 10-15 minutes a day is better than one long session per week
2. **Mix Modes**: Alternate between conversation, vocabulary, and grammar for well-rounded learning
3. **Don't Fear Mistakes**: The AI tutor is patient and helpful - mistakes are part of learning
4. **Use Scenarios**: Practice situations you'll actually encounter
5. **Review Progress**: Check your progress regularly to stay motivated
6. **Set Goals**: Focus on specific topics or scenarios you want to master

## Troubleshooting

### API Key Issues

If you get an API key error:
1. Make sure your `.env` file exists in the project root
2. Verify your API key is correct
3. Check that the `.env` file is not in `.gitignore` (it should be!)

### Database Issues

If you encounter database errors:
```bash
# Delete and recreate the database
rm linguacli.db
linguacli setup
```

### Import Errors

If you get module import errors:
```bash
# Reinstall in development mode
pip install -e .
```

## License

MIT License - see LICENSE file for details

## Acknowledgments

- Powered by [Anthropic's Claude](https://www.anthropic.com/)
- Built with [Click](https://click.palletsprojects.com/) and [Rich](https://rich.readthedocs.io/)
- Database management with [SQLAlchemy](https://www.sqlalchemy.org/)

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

Happy Learning! 🌍📚✨
