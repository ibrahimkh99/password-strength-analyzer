# Contributing to Password Strength Analyzer

Thank you for considering contributing to this project! Here's how you can help:

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/password-strength-analyzer.git
   cd password-strength-analyzer
   ```
3. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Making Changes

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following these guidelines:
   - Write clean, readable code with type hints
   - Add docstrings to functions
   - Test your changes thoroughly
   - Update README.md if adding new features

3. **Commit your changes** with clear messages:
   ```bash
   git commit -m "Add: Brief description of your change"
   ```

4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create a Pull Request** on GitHub with:
   - Clear title and description
   - Reference to any related issues
   - Testing instructions

## Code Style

- Use Python 3.10+ features
- Include type hints
- Follow PEP 8 conventions
- Maximum line length: 100 characters (where reasonable)
- Write docstrings for all functions

## Testing

Before submitting a PR, test your changes:

```bash
# Test CLI modes
python strength.py "TestPassword123!" --json
python strength.py "password123" --json

# Test web UI
python strength.py --web

# Verify syntax
python -m py_compile strength.py
```

## Feature Ideas

Some areas where contributions are welcome:

- **Pattern Detection**: Keyboard walks, dictionary words, spatial patterns
- **Performance**: Optimize scoring for very large password batches
- **Web UI**: Enhanced styling, additional charts/metrics
- **Testing**: Unit tests, integration tests
- **Documentation**: Better examples, video tutorials
- **i18n**: Multi-language support

## Reporting Bugs

1. Check if the bug has already been reported
2. Create an issue with:
   - Clear title
   - Detailed description
   - Steps to reproduce
   - Expected vs. actual behavior
   - Python version and OS

## Questions?

Feel free to:
- Open an issue with your question
- Check existing issues for answers
- Review the README.md for common scenarios

Thank you for helping make this project better! 🚀
