# The main window

Each part of Nova's window, what it shows, and where its commands live.

![Nova's window: the servers pane, the Address Space, a subscription, and the status bar](images/hero-light.png)

The window has six parts, listed from top to bottom and left to right.

## 1. The toolbar

The toolbar runs across the top of the window. From left to right:

- **Add Server…**.
- The server selector: displays the selected server's state-colored icon, name, and endpoint. Click it, or press
  Ctrl+P · ⌘P, to search all servers. See [Organize your servers](Organize-your-servers.md).
- **Edit Server…**.
- **Identity**: displays and switches the identity Nova signs in with. See
  [Sign in to a server](Sign-in-to-a-server.md).
- The connection status indicator, and **Connect** or **Disconnect**.
- Node commands: **Read**, **Write…**, **Call Method…**, and **Add to Subscription**.

Connection status labels and colors:

- Gray: "No server", "Disconnected", "Disabled".
- Amber, pulsing: "Connecting…", "Retrying in N seconds", "Retrying…", "Reconnecting…".
- Amber: "Waiting to connect", "Password needed".
- Green: "Connected".
- Red: "Connection failed".

Hover the connection status to see why a connection failed or what Nova is doing. See
[Connect and stay connected](Connect-and-stay-connected.md).

On macOS, the toolbar sits in the title bar beside the window controls by default.

## 2. The servers pane

Lists your servers in folders, each with its connection state. View › Servers (Ctrl+B · ⌘B) shows or hides the pane, as
do **Hide Servers** in the pane header and **Show Servers** in the Address Space header.

On a first start, the pane is hidden. It opens automatically once you save a second server. See
[Organize your servers](Organize-your-servers.md).

## 3. The Address Space

Shows the selected server's address space as a tree. See [Browse the address space](Browse-the-address-space.md).

When the server is not connected, the pane explains why and offers the next action: "Not connected" with **Connect**;
"Connection failed" with the reason; "Password needed"; or "Disabled" ("Nova does not connect to a disabled server.")
with **Enable**.

## 4. The work area

Three tabs:

- **Attributes & References** (Ctrl+1 · ⌘1): inspects the node selected in the Address Space. See
  [Inspect a node](Inspect-a-node.md).
- **Subscriptions & Monitored Items** (Ctrl+2 · ⌘2): shows the selected server's subscriptions. See
  [Watch values](Watch-values.md).
- **MCP Log** (Ctrl+3 · ⌘3): logs calls made by coding agents. See [Connect a coding agent](Connect-a-coding-agent.md).

The first two tabs stay open. MCP Log opens and closes; Window › Close Tab (Ctrl+W · ⌘W) closes it.

## 5. The status bar

From left to right:

- Connection summary: the selected server, its security policy, and its user identity. The lock icon beside the policy
  is closed for a secured policy and open for None.
- Selection: the selected node's name and NodeId, or a count such as "3 nodes selected".
- Latest status message, plus a busy indicator while Nova is working.
- While connected, the server's subscription and monitored item counts.
- While Nova's MCP server is enabled, "MCP enabled" and the last agent that called it.

Hover the connection summary for the endpoint URL, security policy and mode, Nova's certificate and SHA-1 thumbprint,
and session name and timeout (or "No session" when disconnected).

Connection warnings appear directly in the status bar when Nova connects with saved endpoints ("Saved endpoints: no
discovery at …"), falls back to the address you typed ("At …, not the server's …"), sends a password unencrypted
("Password sent unencrypted"), or sees the server refuse its certificate ("Server may not trust Nova's certificate").
Hover any warning, or the toolbar's connection status, for details.

Update notices also appear in the status bar. See [Updates and the update check](Updates-and-the-update-check.md).

## 6. The menus

- **File** (Windows and Linux only): Settings…, Restart Nova, Exit.
- **Edit**: Undo, Search…, Copy, Copy Value, Copy Value as JSON, Copy NodeId, Delete, Rename….
- **View**: Servers, Group Servers By, Sort Servers By, Status Counts, Refresh, Collapse All, Reference Direction.
- **Server**: Add Server…, Edit Server…, Connect as Another…, Remove Server; Connect, Connect All, Disconnect,
  Disconnect All, Reconnect, Disable Server, Enable Server; New Folder…, Move to Folder…, Manage Servers…, Go to
  Server….
- **Node**: Read, Write…, Call Method…, Add to Subscription.
- **Subscription**: New Subscription, Subscription Settings…, Delete Subscription; Monitored Item Settings…, Delete
  Monitored Items.
- **Tools**: Certificates…, MCP Server.
- **Window**: Attributes & References, Subscriptions & Monitored Items, MCP Log, Close Tab; Next Pane, Previous Pane,
  Next Tab, Previous Tab.
- **Help**: Keyboard Shortcuts, Get Help…, Report a Bug…, Request a Feature…, Open Data Folder, Open Log Folder,
  Check for Updates… (shown only on installed builds with an update feed), About Nova.

Unavailable menu items are dimmed; hover one to see why.

On Windows and Linux, press Alt plus a menu's underlined letter to open it. See
[Search and keyboard shortcuts](Search-and-keyboard-shortcuts.md).

## On macOS

- Menus appear in the macOS menu bar at the top of the screen. The Nova menu holds About Nova, Settings… (⌘,), and Quit
  Nova (⌘Q), so there is no File menu and Help omits About Nova.
- Edit adds Cut, Paste, and Select All. Window starts with Minimize (⌘M) and Zoom.
- Settings › Appearance › Window offers three layouts: "Toolbar in the title bar" (default), "Title bar above the
  toolbar", and "Menus in the window". Changes take effect on the next start.

## Restart and exit

- **Restart Nova** exits and restarts Nova. It closes and reopens connections and prompts again for any unsaved
  passwords. On Windows and Linux it is in the File menu. On all platforms it is available in Edit › Search… and in
  Settings › Appearance when a change waits for a restart.
- **Exit**: File › Exit (Ctrl+Q) on Windows and Linux, or Nova › Quit Nova (⌘Q) on macOS.

Nova reopens where you left it, restoring its window position and size, pane layout, and last selected server.
