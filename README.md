# Jira & Confluence CLI

A modern Python CLI tool for fetching tickets from on-premise Jira and pages from on-premise Confluence instances.

## Supported Versions

- **Jira**: 9.12.27 (REST API v2)
- **Confluence**: 10.0.3 (REST API v1)

## Features

- ✅ Fetch Jira tickets by project ID and ticket number
- ✅ Fetch Confluence pages by space ID and page ID
- ✅ Full type hints and modern Python practices
- ✅ Environment variable support for credentials
- ✅ Comprehensive error handling
- ✅ Full test coverage with pytest
- ✅ Automated linting and code quality checks (GitHub Actions)

## Installation

### From Source

```bash
git clone https://github.com/tommed/jira-confluence-cli.git
cd jira-confluence-cli
pip install -e ".[dev]"
```

### Using UV (Recommended)

```bash
git clone https://github.com/tommed/jira-confluence-cli.git
cd jira-confluence-cli
uv sync
```

## Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
# Jira Configuration
JIRA_BASE_URL=https://jira.yourdomain.com
JIRA_TOKEN=your_personal_access_token_here

# Confluence Configuration
CONFLUENCE_BASE_URL=https://confluence.yourdomain.com
CONFLUENCE_TOKEN=your_personal_access_token_here
```

### Generating Personal Access Tokens

#### Jira Personal Access Token

1. Log in to your Jira instance
2. Click your profile picture → **Settings**
3. Go to **Personal Access Tokens**
4. Click **Create token**
5. Name it and set an expiration date
6. Copy the token (you'll only see it once)

#### Confluence Personal Access Token

1. Log in to your Confluence instance
2. Click your profile picture → **Settings**
3. Go to **Personal Access Tokens**
4. Click **Create token**
5. Name it and set an expiration date
6. Copy the token (you'll only see it once)

## Usage

### Fetch a Jira Ticket

```bash
jira-confluence-cli fetch-jira-ticket --project-id PROJ --ticket-id 123
```

With explicit URL and token (overrides environment variables):

```bash
jira-confluence-cli fetch-jira-ticket \
  --project-id PROJ \
  --ticket-id 123 \
  --base-url https://jira.yourdomain.com \
  --token your_token
```

### Fetch a Confluence Page

```bash
jira-confluence-cli fetch-confluence-page --space-id SPACE --page-id 789
```

With explicit URL and token:

```bash
jira-confluence-cli fetch-confluence-page \
  --space-id SPACE \
  --page-id 789 \
  --base-url https://confluence.yourdomain.com \
  --token your_token
```

## Project Structure

```
jira-confluence-cli/
├── src/jira_confluence_cli/
│   ├── __init__.py              # Package initialization
│   ├── cli.py                   # CLI entry point and commands
│   ├── clients.py               # Jira and Confluence API clients
│   └── models.py                # Data models (JiraTicket, ConfluencePage)
├── tests/
│   └── test_clients.py          # Unit tests
├── pyproject.toml               # Project configuration (uv, build, deps)
├── .env.example                 # Example environment variables
├── .gitignore                   # Git ignore rules
├── README.md                    # This file
└── .github/workflows/
    └── lint.yml                 # GitHub Actions CI/CD for linting
```

## API Architecture

### JiraClient

Implements a synchronous client for Jira REST API v2. Key methods:

- `get_ticket(project_id: str, ticket_id: str) -> JiraTicket`: Fetch a ticket
- `_parse_ticket(data: dict) -> JiraTicket`: Parse API response

### ConfluenceClient

Implements a synchronous client for Confluence REST API v1. Key methods:

- `get_page(space_id: str, page_id: str) -> ConfluencePage`: Fetch a page
- `_parse_page(data: dict, space_id: str) -> ConfluencePage`: Parse API response

### Data Models

- **JiraTicket**: Represents a Jira ticket with summary, status, priority, assignee, etc.
- **ConfluencePage**: Represents a Confluence page with title, content, author, etc.

## Development

### Running Tests

```bash
# With pytest
pytest

# With coverage report
pytest --cov=src/jira_confluence_cli

# With UV
uv run pytest
```

### Code Quality

The project uses:

- **black**: Code formatting
- **isort**: Import sorting
- **ruff**: Fast linting
- **mypy**: Type checking

Run all checks:

```bash
# Format
black src/ tests/
isort src/ tests/

# Lint
ruff check src/ tests/

# Type check
mypy src/
```

### GitHub Actions CI/CD

Every commit triggers:

1. **Lint Check** (ruff)
2. **Type Check** (mypy)
3. **Format Check** (black)
4. **Tests** (pytest with coverage)

See `.github/workflows/lint.yml` for details.

## Extending the CLI

### Adding a New Command

1. Define a new function in `cli.py`:

```python
@main.command()
@click.option("--my-option", required=True)
def my_new_command(my_option: str) -> None:
    """My new command description."""
    click.echo(f"Option: {my_option}")
```

2. The command will automatically be available as:

```bash
jira-confluence-cli my-new-command --my-option value
```

### Adding New Client Methods

1. Add the method to the appropriate client class (`JiraClient` or `ConfluenceClient`)
2. Create a corresponding parser method (e.g., `_parse_*`)
3. Add tests in `tests/test_clients.py`
4. Update the CLI to expose the new functionality

### Adding New Data Models

1. Define the model in `models.py` with type hints
2. Update the corresponding client's parser method
3. Add model tests in `tests/`

## Error Handling

The CLI provides helpful error messages for common issues:

- Missing environment variables
- API authentication failures
- Invalid project/ticket IDs
- Network timeouts

Example error handling:

```python
try:
    client = JiraClient(base_url=base_url, token=token)
    ticket = client.get_ticket(project_id=project_id, ticket_id=ticket_id)
except Exception as e:
    raise click.ClickException(f"Failed to fetch Jira ticket: {str(e)}")
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Please ensure:

- All tests pass (`pytest`)
- Code is formatted (`black`, `isort`)
- Linting passes (`ruff`)
- Types are correct (`mypy`)

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Future Enhancements

- [ ] Async/await support for better performance
- [ ] Support for Jira issue search (JQL)
- [ ] Support for Confluence page search
- [ ] Support for creating/updating tickets and pages
- [ ] Support for attachments
- [ ] Better formatting options (JSON, CSV output)
- [ ] Configuration file support (pyproject.toml)
