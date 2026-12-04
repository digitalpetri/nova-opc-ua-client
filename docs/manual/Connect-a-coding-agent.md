# Connect a coding agent

Connect a coding agent such as Claude Code, Codex, or Antigravity to Nova's local MCP server to manage servers,
certificates, and subscriptions.

MCP (the [Model Context Protocol](https://modelcontextprotocol.io)) lets a coding agent call tools that other
applications provide. Nova runs a local MCP server so an agent can list, add, edit, and connect servers, manage
certificate trust, and configure subscriptions. Changes appear in Nova's window immediately.

## Enable the MCP server

1. Open Settings… (Ctrl+, · ⌘,), open the **MCP** tab, and check **Enable Nova's MCP server** (or choose Tools › MCP
   Server).
2. Under **Server**, check the **Port** (default 7840). When ready, the status shows "Listening", the server URL
   (`http://127.0.0.1:7840/mcp`), and **Copy URL**.
3. Under **Connect an Agent**, click **Copy** next to your agent's command and run it once in a terminal:
   - Claude Code: `claude mcp add --transport http nova http://127.0.0.1:7840/mcp`
   - Codex: `codex mcp add nova --url http://127.0.0.1:7840/mcp`
   - Antigravity: `agy mcp add nova http://127.0.0.1:7840/mcp`
4. Start the agent and ask it to inspect or update your workspace.

![Settings › MCP with the server listening and setup commands for each agent](images/settings-mcp.png)

### Codex

"Codex needs `codex features enable mcp_2026_07_28` first." Nova implements MCP revision 2026-07-28, which that command
enables in Codex.

## Select, then ask

The agent can query what is currently selected in Nova: the selected server and its connection state, the nodes selected
in the Address Space, and the active work-area tab. Phrases like "this server" and "these nodes" resolve to your current
selection.

Examples:

- "Add the servers in this list to a folder called Line 3, and connect them."
- "Trust the certificates of the servers that just failed."
- "Subscribe to these nodes at 500 ms."
- "Which of my servers are down?"

## Monitor agent activity

While the MCP server is enabled, the status bar shows "MCP enabled" and the last client that called it. Click that
segment for **Disable MCP Server**, **Show MCP Log**, and **MCP Settings…**.

**MCP Log** (Window › MCP Log, Ctrl+3 · ⌘3) records each call, newest first, with columns **Time**, **Client**,
**Tool**, **Target**, **Outcome**, **Detail**, and **Took**. Before the first call, it displays "No calls yet" and
"Calls an agent makes show here, newest first."

- The tab opens automatically the first time you enable the MCP server. Closing the tab does not stop the server.
- Select a call and click **Show** in the tab header to reveal the server, subscription, or item that the call acted on.
- Nova also logs every call to `logs/agent.log`. See [Where Nova keeps its data](Where-Nova-keeps-its-data.md).

## Local access and boundaries

- Nova's MCP server binds to `127.0.0.1` only. Other machines on the network cannot reach it.
- The agent cannot browse, read, write, or call methods, and never sees node values. See
  [What an agent can do](What-an-agent-can-do.md).
- Tool responses (such as server names, addresses, and certificate details) are returned to the agent. Where the agent
  sends that data next depends on the agent.

## Disable the MCP server

Uncheck **Enable Nova's MCP server** in Settings › MCP, uncheck Tools › MCP Server, or choose **Disable MCP Server**
from the status bar. Nova keeps the server disabled on the next start.

## Problems

- "Port N is in use. Choose another port.": pick a different **Port** and re-run your agent's add command with the new
  URL.
- "Nova's MCP server could not start" appears with the error reason.
- "The agent's settings could not be read": Nova moved the damaged file aside and started with the MCP server disabled.
- Codex lists no tools: run `codex features enable mcp_2026_07_28`.
