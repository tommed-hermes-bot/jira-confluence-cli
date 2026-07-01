"""Clients for interacting with Jira and Confluence APIs."""

from datetime import datetime
from typing import Any

import httpx

from jira_confluence_cli.models import ConfluencePage, JiraTicket


class JiraClient:
    """Client for interacting with on-premise Jira API (v2).

    Supports Jira version 9.12.27 and uses the REST API v2 endpoints.
    Documentation: https://docs.atlassian.com/software/jira/docs/api/REST/9.12.27/

    Attributes:
        base_url: The base URL of the Jira instance (e.g., https://jira.company.com)
        token: The personal access token for authentication
    """

    def __init__(self, base_url: str, token: str) -> None:
        """Initialize the Jira client.

        Args:
            base_url: The base URL of the Jira instance
            token: The personal access token for authentication
        """
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.client = httpx.Client(
            base_url=self.base_url,
            headers=self._get_headers(),
            timeout=30.0,
        )

    def _get_headers(self) -> dict[str, str]:
        """Get HTTP headers for authentication.

        Returns:
            Dictionary of HTTP headers
        """
        return {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

    def get_ticket(self, project_id: str, ticket_id: str) -> JiraTicket:
        """Fetch a Jira ticket by project ID and ticket number.

        Args:
            project_id: The project key or ID (e.g., PROJ)
            ticket_id: The ticket number (e.g., 123)

        Returns:
            JiraTicket object with ticket details

        Raises:
            httpx.HTTPError: If the API request fails
        """
        issue_key = f"{project_id}-{ticket_id}"
        endpoint = f"/rest/api/2/issue/{issue_key}"

        response = self.client.get(endpoint)
        response.raise_for_status()

        data = response.json()
        return self._parse_ticket(data)

    def _parse_ticket(self, data: dict[str, Any]) -> JiraTicket:
        """Parse raw Jira API response into JiraTicket object.

        Args:
            data: Raw JSON response from Jira API

        Returns:
            Parsed JiraTicket object
        """
        fields = data.get("fields", {})

        created = self._parse_datetime(fields.get("created"))
        updated = self._parse_datetime(fields.get("updated"))
        due_date = None
        if fields.get("duedate"):
            due_date = datetime.fromisoformat(fields.get("duedate"))

        assignee = fields.get("assignee")
        assignee_name = assignee.get("displayName") if assignee else None

        reporter = fields.get("reporter", {})
        reporter_name = reporter.get("displayName", "Unknown")

        return JiraTicket(
            key=data.get("key", ""),
            summary=fields.get("summary", ""),
            description=fields.get("description"),
            status=fields.get("status", {}).get("name", "Unknown"),
            priority=fields.get("priority", {}).get("name", "Unknown"),
            assignee=assignee_name,
            reporter=reporter_name,
            created=created,
            updated=updated,
            due_date=due_date,
        )

    @staticmethod
    def _parse_datetime(date_string: str | None) -> datetime:
        """Parse ISO format datetime string.

        Args:
            date_string: ISO format datetime string

        Returns:
            Parsed datetime object
        """
        if not date_string:
            return datetime.now()
        return datetime.fromisoformat(date_string.replace("Z", "+00:00"))

    def __del__(self) -> None:
        """Clean up HTTP client connection."""
        if hasattr(self, "client"):
            self.client.close()


class ConfluenceClient:
    """Client for interacting with on-premise Confluence API (v1).

    Supports Confluence version 10.0.3 and uses the REST API v1 endpoints.
    Documentation: https://docs.atlassian.com/confluence/REST/10.0.3/

    Attributes:
        base_url: The base URL of the Confluence instance (e.g., https://confluence.company.com)
        token: The personal access token for authentication
    """

    def __init__(self, base_url: str, token: str) -> None:
        """Initialize the Confluence client.

        Args:
            base_url: The base URL of the Confluence instance
            token: The personal access token for authentication
        """
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.client = httpx.Client(
            base_url=self.base_url,
            headers=self._get_headers(),
            timeout=30.0,
        )

    def _get_headers(self) -> dict[str, str]:
        """Get HTTP headers for authentication.

        Returns:
            Dictionary of HTTP headers
        """
        return {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

    def get_page(self, space_id: str, page_id: str) -> ConfluencePage:
        """Fetch a Confluence page by space ID and page ID.

        Args:
            space_id: The space ID/key
            page_id: The page ID

        Returns:
            ConfluencePage object with page details

        Raises:
            httpx.HTTPError: If the API request fails
        """
        endpoint = f"/rest/api/content/{page_id}"
        params = {"expand": "body.storage"}

        response = self.client.get(endpoint, params=params)
        response.raise_for_status()

        data = response.json()
        return self._parse_page(data, space_id)

    def _parse_page(self, data: dict[str, Any], space_id: str) -> ConfluencePage:
        """Parse raw Confluence API response into ConfluencePage object.

        Args:
            data: Raw JSON response from Confluence API
            space_id: The space ID for the page

        Returns:
            Parsed ConfluencePage object
        """
        # v1 API uses 'created' and 'lastModified'
        # v2 API uses 'createdAt' and 'updatedAt'
        created = self._parse_datetime(data.get("created") or data.get("createdAt"))
        updated = self._parse_datetime(data.get("lastModified") or data.get("updatedAt"))

        # Author info - v1 API nests it in metadata.createdBy
        author_info = data.get("metadata", {}).get("createdBy") or data.get("createdBy", {})
        author_name = author_info.get("displayName", "Unknown")

        # Extract content from body.storage
        body = data.get("body", {})
        storage = body.get("storage", {})
        content = storage.get("value")

        return ConfluencePage(
            page_id=data.get("id", ""),
            title=data.get("title", ""),
            space_key=space_id,
            content=content,
            created=created,
            updated=updated,
            author=author_name,
        )

    @staticmethod
    def _parse_datetime(date_string: str | None) -> datetime:
        """Parse ISO format datetime string.

        Args:
            date_string: ISO format datetime string

        Returns:
            Parsed datetime object
        """
        if not date_string:
            return datetime.now()
        return datetime.fromisoformat(date_string.replace("Z", "+00:00"))

    def __del__(self) -> None:
        """Clean up HTTP client connection."""
        if hasattr(self, "client"):
            self.client.close()
