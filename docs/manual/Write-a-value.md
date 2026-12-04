# Write a value

Write a Variable's value, including scalars, structures, unions, option sets, arrays, and matrices.

## Open Write Value

1. Select a Variable in the Address Space or a monitored item in Subscriptions & Monitored Items.
2. Choose Node › Write… (Ctrl+Shift+W · ⇧⌘W), click **Write…** in the toolbar, or right-click and choose **Write…**.

Nova reads the current value first ("Reading the value…") and populates the editor.

Nova always writes the entire Value attribute, even when you change a single structure field. As the footer notes:
"Writes send the entire Value attribute and can overwrite concurrent server changes."

![Write Value on a structure, showing its fields and types](images/write-structure.png)

## Edit the value

- **Number or text**: type the value. Nova validates it against the data type (for example, "Enter a number."). Hover
  the **Type** column for the type description and numeric range, such as "SByte: signed 8-bit integer (-128 to 127)".
- **Structure**: each field appears as a row. Optional fields provide **Include Field**.
- **Union**: select the active field, or choose **Set Union to None**.
- **Array**: use **Add Element**, **Insert Before**, **Insert After**, **Move Up**, **Move Down**, **Remove Element**,
  **Shrink Array…**, **Clear Array…**, **Set to Empty**, and **Set to Null**.
- **Matrix**: use **Resize Matrix…**.
- **Variant**: use **Choose Type…** to pick a type, and **Change Type** or **Change Shape** to change it.
- **Enumeration**: choose a value by name.
- **Option set**: check or uncheck named bits.

**Reset Field** restores one field to the value Nova read; **Reset All** restores the entire value.

In the editor, Enter edits a row's value, F2 edits a cell, Space checks or clears a checkbox, and Right and Left expand
and collapse rows. Alt+T (⌥T) opens **Choose Type…**, Alt+R (⌥R) opens **Resize Matrix…**, and Ctrl+C (⌘C) copies the
selected row.

## Write

Click **Write** or press Ctrl+Enter (Control+Enter on macOS too). With **Close on success** checked, the dialog closes
when the write succeeds.

Otherwise, the outcome appears in the dialog:

- "Write succeeded: …"
- "Write uncertain: …"
- "Write refused: …" with the server's status code, such as `Bad_NotWritable` or `Bad_TypeMismatch`.
- "Write failed: …"
- "Nothing was sent: …"

If Nova cannot determine whether the write reached the server, it warns: "The write may have been applied. Check the
current value before writing again."

Once you edit the value again, the last outcome stays visible as "Previous write: …".

## When Nova cannot read the current value

- "The value cannot be read: …": click **Start Replacement** to compose a full replacement value ("Writing sends a whole
  value and replaces content Nova could not read.").
- "Current value is null": choose a concrete type if prompted and enter a replacement value.
- "Nova could not tell whether the value is writable. The server decides."
- "The connection changed": click **Read Again** to reload the value from the new connection before writing.

## Problems

See [Troubleshooting](Troubleshooting.md) for refused writes.
