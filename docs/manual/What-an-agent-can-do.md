# What an agent can do

Reference for the 18 MCP tools Nova exposes to a coding agent, what agents cannot do, and Undo support.

Each tool maps to actions available in Nova's UI. Agents read each tool's schema and arguments directly from the MCP
server. See [Connect a coding agent](Connect-a-coding-agent.md).

## Context

- **`get_context`**: returns what is currently active in Nova—the selected server and connection state, the nodes
  selected in the Address Space, the active tab, and Nova's version.
- **`reveal`**: selects and shows a server, subscription, monitored item, or the MCP Log in Nova's window when you ask
  to see it. Never opens dialogs or steals keyboard focus.

## Servers and folders

- **`list_servers`**: lists servers with their folders, tags, endpoints, connection states, BuildInfo, and the folder
  tree.
- **`discover_endpoints`**: runs discovery on a URL before adding a server, returning endpoints as Get Endpoints does
  with the Recommended endpoint marked.
- **`add_servers`**: adds servers to folders, creating missing folders along the path. Can also supply user passwords
  (sealed in the workspace unless `save_password` is false).
- **`edit_servers`**: updates server settings, folder and order, tags, disabled state, auto-connect state, and user
  passwords.
- **`remove_servers`**: removes servers along with their subscriptions and forgets their passwords. Folders remain.
- **`edit_folders`**: creates, renames, moves, and deletes folders.

## Connections

- **`connect_servers`**: connects servers respecting the Settings › Connections concurrency limit. Connected servers
  reconnect on Nova's next start.
- **`disconnect_servers`**: disconnects servers. Disconnected servers stay disconnected on Nova's next start.
- **`check_servers`**: checks each server's connection status and, for connected servers, reads ServerStatus (state,
  server clock offset against Nova, and build info) and reports failed subscriptions or monitored items.

## Certificates

- **`list_certificates`**: lists Nova's own certificates, trusted certificates, issuer certificates, and rejected
  certificates.
- **`trust_certificates`**: permanently trusts the certificate a server presented on its last refused connection (or a
  CA along its chain), optionally accepts certificate problems, and reconnects, matching the Untrusted Certificate and
  Certificate Problem prompts.
- **`untrust_certificates`**: removes trust from certificates, matching **Remove** in the Certificates window.

## Subscriptions

- **`list_subscriptions`**: lists subscriptions, their monitored items, and the server's revised settings and status.
- **`edit_subscriptions`**: creates, modifies, and deletes subscriptions.
- **`add_items`**: adds monitored items for Variables on a connected server by NodeId.
- **`edit_items`**: modifies or removes monitored items.

## What an agent cannot do

- Browse the address space, read values, write values, or call methods. Agents never see node values.
- Search or discover nodes on their own. Select nodes in the Address Space first, then ask.
- Reach Nova from another machine. Nova's MCP server listens on `127.0.0.1` only.
- Modify a server, subscription, or monitored item while its settings dialog is open in Nova (the tool reports the
  lock).

## Undo

Organization changes made by an agent—through `edit_servers` (moving, renaming, disabling, enabling, or tagging),
`edit_folders`, and `remove_servers`—register as Edit › Undo (Ctrl+Z · ⌘Z) steps, one per tool call. Edits to a server's
connection settings are not Undo steps.

Because `remove_servers` does not prompt for confirmation, it registers as "Undo Remove". Undoing restores the removed
servers with their settings and subscriptions (disconnected, and Nova prompts again for any passwords). Servers you
remove manually prompt for confirmation and cannot be undone.

Undo keeps up to 50 steps for the current run. See [Organize your servers](Organize-your-servers.md).
