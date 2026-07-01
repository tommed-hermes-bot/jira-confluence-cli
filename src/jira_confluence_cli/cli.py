"""Jira and Confluence CLI tool for on-premise instances."""

import os

import click
from dotenv import load_dotenv

from jira_confluence_cli.clients import ConfluenceClient, JiraClient
from jira_confluence_cli.models import ConfluencePage, JiraTicket

# Load environment variables from .env file
load_dotenv()


@click.group()
def main() -> None:
    """CLI tool to interact with on-premise Jira and Confluence instances."""
    pass


@main.command()
@click.option(
    "--project-id",
    required=True,
    help="Jira project ID (e.g., PROJ, ENG, etc.)",
)
@click.option(
    "--ticket-id",
    required=True,
    help="Jira ticket ID (e.g., 123, 456, etc.)",
)
@click.option(
    "--base-url",
    envvar="JIRA_BASE_URL",
    required=False,
    help="Jira base URL (defaults to JIRA_BASE_URL env var)",
)
@click.option(
    "--token",
    envvar="JIRA_TOKEN",
    required=False,
    help="Jira personal access token (defaults to JIRA_TOKEN env var)",
)
def fetch_jira_ticket(
    project_id: str,
    ticket_id: str,
    base_url: str | None,
    token: str | None,
) -> None:
    """Fetch details of a Jira ticket.

    Args:
        project_id: The Jira project ID
        ticket_id: The ticket number within the project
        base_url: The Jira base URL (uses JIRA_BASE_URL env var if not provided)
        token: The personal access token (uses JIRA_TOKEN env var if not provided)
    """
    try:
        if not base_url:
            base_url = os.getenv("JIRA_BASE_URL")
        if not token:
            token = os.getenv("JIRA_TOKEN")

        if not base_url or not token:
            raise click.ClickException(
                "Jira base URL and token must be provided via --base-url/--token "
                "or JIRA_BASE_URL/JIRA_TOKEN environment variables"
            )

        client = JiraClient(base_url=base_url, token=token)
        ticket = client.get_ticket(project_id=project_id, ticket_id=ticket_id)
        _display_ticket(ticket)

    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(f"Failed to fetch Jira ticket: {str(e)}") from e


@main.command()
@click.option(
    "--space-id",
    required=True,
    help="Confluence space ID",
)
@click.option(
    "--page-id",
    required=True,
    help="Confluence page ID",
)
@click.option(
    "--base-url",
    envvar="CONFLUENCE_BASE_URL",
    required=False,
    help="Confluence base URL (defaults to CONFLUENCE_BASE_URL env var)",
)
@click.option(
    "--token",
    envvar="CONFLUENCE_TOKEN",
    required=False,
    help="Confluence personal access token (defaults to CONFLUENCE_TOKEN env var)",
)
def fetch_confluence_page(
    space_id: str,
    page_id: str,
    base_url: str | None,
    token: str | None,
) -> None:
    """Fetch contents of a Confluence page.

    Args:
        space_id: The Confluence space ID
        page_id: The page ID within the space
        base_url: The Confluence base URL (uses CONFLUENCE_BASE_URL env var if not provided)
        token: The personal access token (uses CONFLUENCE_TOKEN env var if not provided)
    """
    try:
        if not base_url:
            base_url = os.getenv("CONFLUENCE_BASE_URL")
        if not token:
            token = os.getenv("CONFLUENCE_TOKEN")

        if not base_url or not token:
            raise click.ClickException(
                "Confluence base URL and token must be provided via --base-url/--token "
                "or CONFLUENCE_BASE_URL/CONFLUENCE_TOKEN environment variables"
            )

        client = ConfluenceClient(base_url=base_url, token=token)
        page = client.get_page(space_id=space_id, page_id=page_id)
        _display_page(page)

    except click.ClickException:
        raise
    except Exception as e:
        raise click.ClickException(f"Failed to fetch Confluence page: {str(e)}") from e


def _display_ticket(ticket: JiraTicket) -> None:
    """Display Jira ticket in a formatted manner."""
    click.echo("\n" + "=" * 80)
    click.echo(f"Ticket: {ticket.key}")
    click.echo("=" * 80)
    click.echo(f"Summary:     {ticket.summary}")
    click.echo(f"Description: {ticket.description or 'N/A'}")
    click.echo(f"Status:      {ticket.status}")
    click.echo(f"Priority:    {ticket.priority}")
    click.echo(f"Assignee:    {ticket.assignee or 'Unassigned'}")
    click.echo(f"Reporter:    {ticket.reporter}")
    click.echo(f"Created:     {ticket.created}")
    click.echo(f"Updated:     {ticket.updated}")
    if ticket.due_date:
        click.echo(f"Due Date:    {ticket.due_date}")
    click.echo("=" * 80 + "\n")


def _display_page(page: ConfluencePage) -> None:
    """Display Confluence page in a formatted manner."""
    click.echo("\n" + "=" * 80)
    click.echo(f"Page: {page.title}")
    click.echo("=" * 80)
    click.echo(f"Page ID:  {page.page_id}")
    click.echo(f"Space:    {page.space_key}")
    click.echo(f"Created:  {page.created}")
    click.echo(f"Updated:  {page.updated}")
    click.echo(f"Author:   {page.author}")
    click.echo("-" * 80)
    click.echo("Content:")
    click.echo("-" * 80)
    click.echo(page.content or "N/A")
    click.echo("=" * 80 + "\n")


if __name__ == "__main__":
    main()
