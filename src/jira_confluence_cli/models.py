"""Data models for Jira and Confluence API responses."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class JiraTicket:
    """Represents a Jira ticket with common fields.

    Attributes:
        key: The ticket key (e.g., PROJ-123)
        summary: The ticket summary/title
        description: The ticket description
        status: The current status
        priority: The priority level
        assignee: The assigned user (if any)
        reporter: The user who reported the ticket
        created: When the ticket was created
        updated: When the ticket was last updated
        due_date: Optional due date for the ticket
    """

    key: str
    summary: str
    description: str | None
    status: str
    priority: str
    assignee: str | None
    reporter: str
    created: datetime
    updated: datetime
    due_date: datetime | None = None

    def __str__(self) -> str:
        """String representation of the ticket."""
        return f"{self.key}: {self.summary}"


@dataclass
class ConfluencePage:
    """Represents a Confluence page with common fields.

    Attributes:
        page_id: The page ID
        title: The page title
        space_key: The space key
        content: The page content/body
        created: When the page was created
        updated: When the page was last updated
        author: The page author
    """

    page_id: str
    title: str
    space_key: str
    content: str | None
    created: datetime
    updated: datetime
    author: str

    def __str__(self) -> str:
        """String representation of the page."""
        return f"{self.title} ({self.space_key}/{self.page_id})"
