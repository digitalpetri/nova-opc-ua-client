# Inspect a node

Read a node's attributes, value, and references.

Select a node in the Address Space to inspect it in **Attributes & References** (Ctrl+1 · ⌘1). With no node selected,
the tab shows "Select a node in the address space to inspect it."

![Attributes & References showing a Double Variable](images/connected-attributes.png)

## Attributes

**Attributes** lists every attribute present on the node by name, with a count in the header.

The **Value** row shows the current value. Expand it to see **Value**, **StatusCode**, **SourceTimestamp**, and
**ServerTimestamp**. When the status is not Good, a colored dot appears before the value.

Status codes display by name and hexadecimal code, such as `Bad_NodeIdUnknown (0x80340000)`.

## Value formats

- **Structure**: shows its type name and field count (such as `Device · 6 fields`) and expands recursively into its
  fields.
- **Array and matrix**: arrays show `Device[] · 3 elements` and matrices show `Int32[][] · 2 × 3`. Both expand to show
  up to 64 elements.
- **Enumeration**: shows its name and integer value, such as `Automatic (2)`.
- **Option set**: shows its mask and active bit names, such as `0x3 (Browse, ReadRolePermissions)`.
- **ByteString**: shows hexadecimal bytes, such as `0x0A1B`.

## References

**References** groups the node's references into bands by reference type, with columns for **Target**, **Type
Definition** (hidden automatically in narrow panes, but still shown in row tooltips), and **NodeId**. If the node has
no references, the pane displays "No references".

Choose **Forward**, **Inverse**, or **Both** from the direction selector in the References header or from View ›
Reference Direction.

## Read again

Nova reads a node's attributes and references once when you select it and does not poll automatically. To read again,
choose Node › Read (Ctrl+R · ⌘R), click **Read** in the toolbar, or press F5 in the inspector.

- **Read Attributes** and **Read References** (in the section headers or context menus) refresh one pane at a time.
- To watch values update automatically, add the node to a subscription. See [Watch values](Watch-values.md).

## Copy

- **Copy Row** (Ctrl+C · ⌘C in Attributes): copies the selected attribute's name and value.
- **Copy Value** (Ctrl+Shift+C · ⇧⌘C): copies the value as text.
- **Copy Value as JSON**: copies the value in verbose OPC UA JSON with all fields named, including defaults. See
  [Part 6 §5.4](https://reference.opcfoundation.org/Core/Part6/v105/docs/5.4).
- **Copy NodeId** (Ctrl+C · ⌘C in References): copies the node's NodeId.

On a reference row, the context menu offers **Copy NodeId**, **Copy Target Name**, **Copy Browse Name**, and **Copy
Reference Type NodeId**.

## Problems

- "Read failed: …" or "Browse failed: …" appears with the failure reason.
- A bad StatusCode on the Value row is the server's response for that attribute, not an error in Nova.
