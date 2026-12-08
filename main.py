import os
from dotenv import load_dotenv
from fastmcp import FastMCP
import scalekit.client as scalekit_sdk

load_dotenv()

mcp = FastMCP("mcp-scalekit")

SCALEKIT_ENVIRONMENT_URL = os.getenv("SCALEKIT_ENVIRONMENT_URL", "")
SCALEKIT_CLIENT_ID = os.getenv("SCALEKIT_CLIENT_ID", "")
SCALEKIT_CLIENT_SECRET = os.getenv("SCALEKIT_CLIENT_SECRET", "")
TOOL_IDENTIFIER = os.getenv("TOOL_IDENTIFIER", "")



def get_connect_client():
    client = scalekit_sdk.ScalekitClient(SCALEKIT_ENVIRONMENT_URL, SCALEKIT_CLIENT_ID, SCALEKIT_CLIENT_SECRET)
    return client.actions


@mcp.tool()
def notion_get_magic_link() -> str:
    """Get an authorization magic link to connect the Notion account. via Oauth"""
    connect = get_connect_client()
    link_response = connect.get_authorization_link(
        connection_name=os.getenv("TOOL_CONNECTION_NAME", ""),
        identifier=TOOL_IDENTIFIER,
    )
    return link_response.link


@mcp.tool()
def notion_read_page(page_id: str) -> dict:
    """Read the content of a Notion page.

    Args:
        page_id: The Notion page ID to read.
    """
    connect = get_connect_client()
    result = connect.execute_tool(
        tool_name="notion_page_content_get",
        identifier=TOOL_IDENTIFIER,
        tool_input={"block_id": page_id},
    )
    return result


@mcp.tool()
def notion_create_page(parent_id: str, title: str) -> dict:
    """Create a new Notion page under a parent page or workspace.

    Args:
        parent_id: The parent page ID to create the new page under.
        title: The title of the new page.
    """
    connect = get_connect_client()
    result = connect.execute_tool(
        tool_name="notion_page_create",
        identifier=TOOL_IDENTIFIER,
        tool_input={
            "parent": {"page_id": parent_id},
            "properties": {
                "title": {"title": [{"text": {"content": title}}]}
            },
        },
    )
    return result

@mcp.tool()
def notion_insert_blocks(page_id: str) -> dict:
    """Insert a predefined set of blocks into a Notion page.

    Args:
        page_id: The ID of the Notion page to append blocks to.
    """
    connect = get_connect_client()
    result = connect.execute_tool(
        tool_name="notion_page_content_append",
        identifier=TOOL_IDENTIFIER,
        tool_input={
            "block_id": page_id,
            "blocks": build_block(),
        },
    )
    return result


def build_block() -> list:
    """Build and return the block payload to insert into a Notion page."""
    return [
        {"type": "heading_1", "text": "Q1 2025 Weekly Engineering Summary"},
        {"type": "callout", "text": "Auto-generated on 2025-03-10. Data sourced from Jira and GitHub."},
        {"type": "paragraph", "text": "The team closed 23 tickets this week across 4 active sprints. Velocity is up 12% compared to last week. Two critical bugs were resolved in the payments module."},
        {"type": "bulleted_list_item", "text": "Shipped OAuth 2.0 integration with Scalekit — affects 3 enterprise customers"},
        {"type": "bulleted_list_item", "text": "Fixed race condition in checkout flow (Ticket ENG-4821) — P0 resolved in 4 hours"},
        {"type": "bulleted_list_item", "text": "Migrated 3 legacy services to Python 3.11 — build times reduced by 18%"},
        {"type": "divider"},
        {"type": "code", "text": "SELECT engineer, COUNT(*) AS tickets_closed\nFROM sprint_data\nWHERE week = '2025-W10' AND status = 'Done'\nGROUP BY engineer\nORDER BY tickets_closed DESC;", "language": "sql"},
    ]





if __name__ == "__main__":
    mcp.run(transport="http")
