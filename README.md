# mcp-scalekit

A [FastMCP](https://github.com/jlowin/fastmcp) server that exposes Notion actions via [Scalekit](https://scalekit.com). It allows AI agents and MCP clients to interact with Notion pages on behalf of a connected user — without managing OAuth tokens directly.

## Tools

| Tool | Description |
|------|-------------|
| `notion_get_magic_link` | Returns an OAuth authorization link for the user to connect their Notion account |
| `notion_read_page` | Reads all blocks/content from a Notion page by page ID |
| `notion_create_page` | Creates a new Notion page under a given parent page |
| `notion_insert_blocks` | Appends a predefined set of content blocks to a Notion page |

## How it works

This server uses Scalekit to execute Notion tools on behalf of a configured user identifier. Scalekit handles OAuth token management, so no access tokens are stored or managed in this project.

```
MCP Client → FastMCP Server → Scalekit SDK → Notion API
```

## Setup

### 1. Install dependencies

```bash
uv sync
```

### 2. Configure environment

Copy `.env.example` to `.env` and fill in your Scalekit credentials:

```bash
cp .env.example .env
```

```env
SCALEKIT_ENVIRONMENT_URL=https://your-env.scalekit.cloud
SCALEKIT_CLIENT_ID=skc_...
SCALEKIT_CLIENT_SECRET=your_client_secret
TOOL_IDENTIFIER=your-user-id
TOOL_CONNECTION_NAME=notion-xxxxxxxx
```

- **`SCALEKIT_ENVIRONMENT_URL`** — Your Scalekit environment URL
- **`SCALEKIT_CLIENT_ID`** — Scalekit OAuth client ID
- **`SCALEKIT_CLIENT_SECRET`** — Scalekit OAuth client secret
- **`TOOL_IDENTIFIER`** — Unique identifier for the connected user (e.g. email or user ID)
- **`TOOL_CONNECTION_NAME`** — The Scalekit connection key for Notion (found in your Scalekit dashboard)

### 3. Authorize Notion

Call `notion_get_magic_link` to get an OAuth link, open it in a browser, and authorize Notion access.

### 4. Run the server

```bash
uv run main.py
```

The server starts on `http://localhost:8000` using streamable HTTP transport.

## Requirements

- Python 3.11+
- [uv](https://github.com/astral-sh/uv)
- A [Scalekit](https://scalekit.com) account with a Notion connection configured
