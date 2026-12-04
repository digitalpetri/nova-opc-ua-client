# Organize your servers

Organize servers with folders and tags, search them quickly, and manage multiple servers at once.

## The servers pane

Choose View › Servers (Ctrl+B · ⌘B) to show or hide the pane. It opens automatically once your workspace has two
servers.

Each server row shows a state-colored server icon (or a muted ban icon when disabled) and the server name. Folders can
hold both servers and nested folders.

Type in **Filter servers** to narrow the list. The filter matches servers that contain every word you type across names,
addresses, tags, security settings, identities, and server BuildInfo. A match count appears underneath, such as "6 of
101 servers match".

Shortcuts while the servers pane has focus:

| Key | Action |
| --- | --- |
| Enter | Focuses the server's address space |
| F2 | Renames a folder, or opens Edit Server for the focused server |
| Delete | Deletes selected folders, or removes selected servers |
| Alt+↑, Alt+↓ · ⌥↑, ⌥↓ | Moves a server or folder up or down |

Double-click a server to connect and jump to its address space. Right-click for commands on the selection. When two or
more servers are selected, a selection bar above the list shows the count with **Connect**, **Disconnect**, and
**More…**.

![The servers pane with folders and one server selected](images/servers-pane.png)

## Folders

- **Create**: choose Server › New Folder… (Ctrl+Shift+N · ⇧⌘N), or click New Folder… in the pane header or context menu.
- **Rename**: select the folder and press F2 or choose Rename….
- **Move**: drag servers or folders onto a folder, or choose Move to Folder….
- **Delete**: choose Delete Folder. Nova asks "Delete the folder “X”?". Deleting removes the folder and any subfolders
  inside it, moving their servers up rather than removing them.

## Tags

A tag is a single word with no spaces, such as `day-2` ("A tag has no spaces.").

- Add tags to a single server in the server dialog's **Tags** field, separated by commas.
- Add a tag to multiple servers in Manage Servers by selecting them and clicking **Add Tag…**.

Type `tag:<prefix>` (such as `tag:day`) in **Filter servers** or **Go to Server…** to match servers whose tags start
with that prefix.

## Group and sort

View › Group Servers By toggles four groupings: **Folders**, **Manufacturer**, **Product**, and **Application**. They
nest in that order. **Folders** and **Application** are enabled by default. The **Group** switches in the servers pane
control the same setting.

- **Manufacturer** and **Product** come from each server's BuildInfo once connected. Servers that have never connected
  appear under "Never connected".
- **Application** groups multiple entries for the same server, such as entries created with Connect as Another….

View › Sort Servers By switches between **Manual** (your own order, the default) and **Name**. Manual reordering
requires **Manual** sort, **Folders** enabled, and **Manufacturer** and **Product** turned off. If a move is not
allowed, Nova states why, such as "Group the servers by Folders first."

View › Status Counts displays connected, in-progress, and failed counts on each folder and group row.

## Go to a server

Choose Server › Go to Server… (Ctrl+P · ⌘P), or click the server selector in the toolbar, and type in **Search
servers**. "Recent" lists recently viewed servers first, followed by "Other Servers", each with its folder path.
"Search looks through names, addresses, tags, manufacturers and products."

## Manage Servers

Choose Server › Manage Servers… to view and act on all servers in a single table.

- **Search**: "Search names, addresses, tags, manufacturers…".
- **Filters**: filter by Status, Security, Identity, Tag, and Manufacturer. Click **Clear Filters** to reset them.
- **Grouping and tree controls**: the same **Group** switches as the servers pane, plus **Expand All** and **Collapse
  All**.
- **Columns**: Name, Status, Address, Security, Identity, Tags, Manufacturer, Product, and Version. Name, Status,
  Address, Security, and Tags show by default; use **Columns** or right-click the table header to toggle columns. Name
  always shows. Disconnected servers show "Not connected" in Status.
- **Bulk actions**: Edit…, Connect, Disconnect, Disable, Enable, Move to Folder…, Add Tag…, and Remove. **Add Server…**
  and **New Folder…** sit at the bottom left.

The summary above the table counts visible servers ("N servers · A connected · F failed · D disabled"), or when
filtered, "Showing N of M servers · K hidden by the search and filters".

| Key | Action |
| --- | --- |
| Enter | Opens Edit Server, or expands or collapses a folder |
| Right, Left | Expands or collapses a folder |
| Space | Selects the row |
| Ctrl+Space | Toggles the row in the selection |
| Shift+Space | Extends selection to the row |
| Shift+↑, Shift+↓ | Extends selection up or down |
| Ctrl+↑, Ctrl+↓ | Moves focus without changing selection |
| Home, End | Jumps to first or last row |
| Page Up, Page Down | Moves up or down one page |
| Ctrl+A · ⌘A | Selects all |
| Ctrl+K · ⌘K | Focuses the search field |
| Delete | Deletes selected folders, or removes selected servers |

Ctrl in Ctrl+Space and Ctrl+↑/↓ is the Control key on macOS as well.

![Manage Servers showing servers grouped in folders](images/manage-servers.png)

## Undo

Edit › Undo (Ctrl+Z · ⌘Z) reverts the last server-organization change and labels itself accordingly: "Undo Move", "Undo
New Folder", "Undo Rename", "Undo Delete Folder", "Undo Disable", "Undo Enable", or "Undo Tag".

- Undo keeps up to 50 steps for the current run.
- Adding a server is not an Undo step, nor is removing a server yourself (Remove Server asks for confirmation first).
- Organization changes and server removals made by a coding agent are Undo steps ("Undo Remove"). See
  [What an agent can do](What-an-agent-can-do.md).

## Workspace file

Nova saves every workspace change immediately to `workspace.json`. See
[Where Nova keeps its data](Where-Nova-keeps-its-data.md).
