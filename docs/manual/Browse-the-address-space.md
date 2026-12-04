# Browse the address space

Navigate a server's address space and read what each tree row means.

## The tree

The Address Space displays the selected server's address space starting at **Root**. Nova browses a node's children
when you expand it.

- The first time you open a server in a run, Nova expands Root and Objects and selects Server.
- Nova preserves the expanded tree state while running, including when switching servers or reconnecting. It resets the
  tree when you change the server's endpoint or security settings, or when Nova exits.
- When the server is not connected, the Address Space says so and offers a **Connect** button. See
  [Connect and stay connected](Connect-and-stay-connected.md).

Select any node to view its attributes and references in Attributes & References. See
[Inspect a node](Inspect-a-node.md).

## Status rows

- **Loading…**: Nova is browsing the node's children.
- **Failed: …** (with the reason): browsing failed. Press F5 to try again.
- **Incomplete: …**: the list may be incomplete. Either the server returned partial results, or Nova omitted targets it
  cannot display ("N remote targets omitted" for references to another server, or "N targets with unknown namespace
  omitted").

## Event Notifiers and Event Sources

When a node has HasNotifier or HasEventSource references alongside other children, the tree groups their targets under
**Event Notifiers** and **Event Sources** rows with a count. See [OPC UA in Nova](OPC-UA-in-Nova.md).

## Commands

| Command | Shortcut | Where |
| --- | --- | --- |
| Refresh | F5 | View menu, context menu |
| Collapse All | Ctrl+Shift+− · ⇧⌘− | View menu |
| Copy NodeId | Ctrl+C · ⌘C | Edit menu, context menu |

- **Refresh** browses the selected node again and collapses its children.
- **Copy NodeId** copies the selected nodes' NodeIds, one per line, in `ns=` format (such as `ns=2;s=Pump`). The status
  bar confirms what was copied, such as "Copied 3 NodeIds".

Right-click a node for **Read**, **Write…**, **Call Method…** (on a single Method), **Add to Subscription**, **Copy
NodeId**, and **Refresh**. Press Shift+F10 or the context-menu key to open the menu from the keyboard.

In the tree, Up and Down move between rows, Right expands a node, and Left collapses it.

## Search scope

Edit › Search… (Ctrl+K · ⌘K) searches commands, servers, subscriptions, and monitored items, not address space nodes.
See [Search and keyboard shortcuts](Search-and-keyboard-shortcuts.md).

## Subscribe from the tree

Drag Variables or an Object onto the Subscriptions & Monitored Items tab, or select them and choose Node › Add to
Subscription. See [Watch values](Watch-values.md).

Dropping dragged nodes onto a text field or another application pastes their NodeIds as text.
