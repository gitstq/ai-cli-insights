# Contributing to AI CLI Insights

First off, thank you for considering contributing to AI CLI Insights! It's people like you that make this tool better for everyone.

## 🌟 Ways to Contribute

### 🐛 Report Bugs

If you find a bug, please create an issue with:
- A clear title and description
- Steps to reproduce the bug
- Expected behavior
- Actual behavior
- Your environment (Python version, OS, etc.)

### 💡 Suggest Features

We love new ideas! Please create an issue with:
- A clear title describing the feature
- A detailed description of the proposed feature
- Any relevant examples or mockups
- Why this feature would be useful

### 📝 Improve Documentation

Documentation improvements are always welcome:
- Fix typos or unclear explanations
- Add examples or use cases
- Translate documentation to other languages

### 🔧 Submit Code

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Ensure tests pass (`pytest tests/ -v`)
6. Format your code (`black .` and `isort .`)
7. Commit with a descriptive message
8. Push to your branch
9. Create a Pull Request

## 📋 Code Style

We follow these conventions:
- Use [Black](https://black.readthedocs.io/) for code formatting
- Use [isort](https://pycqa.github.io/isort/) for import sorting
- Follow [PEP 8](https://peps.python.org/pep-0008/) style guide
- Write docstrings for public functions and classes
- Add type hints where appropriate

## 🧪 Testing

Please ensure all tests pass before submitting a PR:

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=ai_cli_insights
```

## 📝 Commit Messages

We use [Angular Commit Convention](https://www.conventionalcommits.org/):

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks

Example: `feat: add support for Cursor AI logs`

## 🔍 Pull Request Process

1. Ensure your PR has a clear title and description
2. Link any related issues
3. Make sure CI passes
4. Request review from maintainers
5. Address review feedback

## 📜 Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help each other learn

---

Thank you for contributing! 🎉
