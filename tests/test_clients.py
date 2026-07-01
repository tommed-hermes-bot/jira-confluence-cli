"""Tests for Jira and Confluence clients."""

from datetime import datetime
from unittest.mock import Mock, patch

import pytest

from jira_confluence_cli.clients import ConfluenceClient, JiraClient
from jira_confluence_cli.models import ConfluencePage, JiraTicket


class TestJiraClient:
    """Test cases for JiraClient."""

    @pytest.fixture
    def jira_client(self) -> JiraClient:
        """Create a JiraClient instance for testing."""
        return JiraClient(base_url="https://jira.example.com", token="test-token")

    def test_initialization(self, jira_client: JiraClient) -> None:
        """Test JiraClient initialization."""
        assert jira_client.base_url == "https://jira.example.com"
        assert jira_client.token == "test-token"

    def test_get_headers(self, jira_client: JiraClient) -> None:
        """Test headers generation."""
        headers = jira_client._get_headers()
        assert "Authorization" in headers
        assert headers["Authorization"] == "Bearer test-token"
        assert headers["Accept"] == "application/json"

    def test_parse_datetime(self) -> None:
        """Test datetime parsing."""
        iso_string = "2023-01-15T10:30:00Z"
        parsed = JiraClient._parse_datetime(iso_string)
        assert isinstance(parsed, datetime)
        assert parsed.year == 2023
        assert parsed.month == 1
        assert parsed.day == 15

    def test_parse_datetime_none(self) -> None:
        """Test datetime parsing with None."""
        parsed = JiraClient._parse_datetime(None)
        assert isinstance(parsed, datetime)

    @patch("httpx.Client.get")
    def test_get_ticket(self, mock_get: Mock, jira_client: JiraClient) -> None:
        """Test fetching a Jira ticket."""
        mock_response = Mock()
        mock_response.json.return_value = {
            "key": "PROJ-123",
            "fields": {
                "summary": "Test ticket",
                "description": "This is a test",
                "status": {"name": "In Progress"},
                "priority": {"name": "High"},
                "assignee": {"displayName": "John Doe"},
                "reporter": {"displayName": "Jane Smith"},
                "created": "2023-01-15T10:30:00Z",
                "updated": "2023-01-16T14:45:00Z",
                "duedate": "2023-01-20",
            },
        }
        mock_get.return_value = mock_response

        ticket = jira_client.get_ticket(project_id="PROJ", ticket_id="123")

        assert ticket.key == "PROJ-123"
        assert ticket.summary == "Test ticket"
        assert ticket.status == "In Progress"
        assert ticket.priority == "High"
        assert ticket.assignee == "John Doe"
        assert ticket.reporter == "Jane Smith"

    def test_parse_ticket(self, jira_client: JiraClient) -> None:
        """Test parsing Jira ticket response."""
        data = {
            "key": "PROJ-456",
            "fields": {
                "summary": "Another test",
                "description": None,
                "status": {"name": "Done"},
                "priority": {"name": "Low"},
                "assignee": None,
                "reporter": {"displayName": "Alice Johnson"},
                "created": "2023-01-10T08:00:00Z",
                "updated": "2023-01-18T16:20:00Z",
                "duedate": None,
            },
        }

        ticket = jira_client._parse_ticket(data)

        assert ticket.key == "PROJ-456"
        assert ticket.summary == "Another test"
        assert ticket.description is None
        assert ticket.assignee is None
        assert ticket.due_date is None


class TestConfluenceClient:
    """Test cases for ConfluenceClient."""

    @pytest.fixture
    def confluence_client(self) -> ConfluenceClient:
        """Create a ConfluenceClient instance for testing."""
        return ConfluenceClient(base_url="https://confluence.example.com", token="test-token")

    def test_initialization(self, confluence_client: ConfluenceClient) -> None:
        """Test ConfluenceClient initialization."""
        assert confluence_client.base_url == "https://confluence.example.com"
        assert confluence_client.token == "test-token"

    def test_get_headers(self, confluence_client: ConfluenceClient) -> None:
        """Test headers generation."""
        headers = confluence_client._get_headers()
        assert "Authorization" in headers
        assert headers["Authorization"] == "Bearer test-token"
        assert headers["Accept"] == "application/json"

    def test_parse_datetime(self) -> None:
        """Test datetime parsing."""
        iso_string = "2023-02-20T15:45:30Z"
        parsed = ConfluenceClient._parse_datetime(iso_string)
        assert isinstance(parsed, datetime)
        assert parsed.year == 2023
        assert parsed.month == 2
        assert parsed.day == 20

    @patch("httpx.Client.get")
    def test_get_page(self, mock_get: Mock, confluence_client: ConfluenceClient) -> None:
        """Test fetching a Confluence page."""
        mock_response = Mock()
        mock_response.json.return_value = {
            "id": "789",
            "title": "Test Page",
            "createdAt": "2023-02-15T10:00:00Z",
            "updatedAt": "2023-02-18T14:30:00Z",
            "createdBy": {"displayName": "John Developer"},
            "body": {
                "storage": {
                    "value": "<p>This is test content</p>",
                }
            },
        }
        mock_get.return_value = mock_response

        page = confluence_client.get_page(space_id="SPACE", page_id="789")

        assert page.page_id == "789"
        assert page.title == "Test Page"
        assert page.space_key == "SPACE"
        assert "<p>This is test content</p>" in page.content

    def test_parse_page(self, confluence_client: ConfluenceClient) -> None:
        """Test parsing Confluence page response."""
        data = {
            "id": "123",
            "title": "Documentation",
            "createdAt": "2023-02-10T09:00:00Z",
            "updatedAt": "2023-02-19T11:20:00Z",
            "createdBy": {"displayName": "Tech Writer"},
            "body": {
                "storage": {
                    "value": "<p>API documentation content</p>",
                }
            },
        }

        page = confluence_client._parse_page(data, "DOC")

        assert page.page_id == "123"
        assert page.title == "Documentation"
        assert page.space_key == "DOC"
        assert page.author == "Tech Writer"
        assert "<p>API documentation content</p>" in page.content


class TestModels:
    """Test cases for data models."""

    def test_jira_ticket_creation(self) -> None:
        """Test JiraTicket creation."""
        ticket = JiraTicket(
            key="PROJ-1",
            summary="Test",
            description="Description",
            status="Open",
            priority="High",
            assignee="John",
            reporter="Jane",
            created=datetime.now(),
            updated=datetime.now(),
        )

        assert ticket.key == "PROJ-1"
        assert str(ticket) == "PROJ-1: Test"

    def test_confluence_page_creation(self) -> None:
        """Test ConfluencePage creation."""
        page = ConfluencePage(
            page_id="123",
            title="Test Page",
            space_key="SPACE",
            content="Test content",
            created=datetime.now(),
            updated=datetime.now(),
            author="John",
        )

        assert page.page_id == "123"
        assert str(page) == "Test Page (SPACE/123)"
