# Contributing to Jira & Confluence CLI

Thank you for your interest in contributing! This guide will help you get started.

## Code Quality Standards

This project maintains high code quality standards:

- **Type Hints**: All functions must have complete type hints
- **Docstrings**: All public functions and classes must have Google-style docstrings
- **Formatting**: Code must be formatted with `black` (line length: 100)
- **Imports**: Imports must be sorted with `isort`
- **Linting**: Code must pass `ruff` checks
- **Type Safety**: Code must pass `mypy` type checking
- **Tests**: New features must have tests with >90% coverage

## Development Setup

### With UV (Recommended)

```bash
# Clone the repo
git clone https://github.com/tommed/jira-confluence-cli.git
cd jira-confluence-cli

# Create virtual environment and install dependencies
uv sync

# Activate the environment
source .venv/bin/activate
```

### With pip

```bash
git clone https://github.com/tommed/jira-confluence-cli.git
cd jira-confluence-cli

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"
```

## Making Changes

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

Branch naming conventions:
- `feature/`: New features
- `bugfix/`: Bug fixes
- `docs/`: Documentation updates
- `refactor/`: Code refactoring

### 2. Make Your Changes

Follow these guidelines:

- Keep commits atomic and well-described
- One feature or fix per pull request
- Update tests and documentation as needed

### 3. Format and Lint

Before committing, ensure code quality:

```bash
# Format code
black src/ tests/
isort src/ tests/

# Check formatting
black --check src/ tests/

# Lint
ruff check src/ tests/

# Type check
mypy src/

# Run tests
pytest
```

### 4. Write Tests

- Add tests for new functionality in `tests/`
- Ensure tests cover both happy path and error cases
- Aim for >90% code coverage

Example test:

```python
def test_my_feature() -> None:
    """Test my feature description."""
    result = my_function()
    assert result is not None
```

## Pull Request Process

1. **Fork** the repository
2. **Create** a feature branch
3. **Commit** your changes with clear messages
4. **Push** to your fork
5. **Open** a Pull Request with:
   - Clear title describing the change
   - Description of what changed and why
   - Reference to any related issues
   - Screenshots/examples if applicable

### PR Template

```markdown
## Description
Brief description of what this PR does.

## Related Issue
Closes #issue_number (if applicable)

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Testing
- [ ] Added/updated tests
- [ ] All tests pass locally
- [ ] Code coverage maintained

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] No breaking changes
- [ ] Commit messages are clear
```

## Coding Standards

### Type Hints

Always use complete type hints:

```python
# ✅ Good
def fetch_data(url: str, timeout: int = 30) -> dict[str, Any]:
    """Fetch data from URL with timeout."""
    pass

# ❌ Bad
def fetch_data(url, timeout=30):
    pass
```

### Docstrings

Use Google-style docstrings:

```python
def my_function(param1: str, param2: int) -> str:
    """Short description.
    
    Longer description if needed, explaining the purpose and behavior.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When something is invalid
    """
    pass
```

### Code Style

```python
# Line length: 100 chars
# Use f-strings for formatting
message = f"User {name} logged in at {timestamp}"

# Use pathlib for file operations
from pathlib import Path
config = Path("config.yml").read_text()

# Use type hints with generics
items: list[str] = ["a", "b"]
mapping: dict[str, int] = {"key": 1}
```

## Reporting Issues

Found a bug? Have a suggestion? Open an issue with:

1. **Clear title** describing the problem
2. **Description** of the issue
3. **Steps to reproduce** (for bugs)
4. **Expected behavior** vs. actual behavior
5. **Environment** (OS, Python version, etc.)

## Documentation

Help us improve documentation! This includes:

- README updates
- Inline code comments
- Docstring improvements
- Tutorial/example additions

## Questions?

Feel free to:
- Open a discussion issue
- Comment on existing issues
- Check existing documentation first

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
