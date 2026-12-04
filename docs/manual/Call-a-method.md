# Call a method

Call a Method with input arguments, and read its outputs.

## Open Call Method

1. Select a single Method in the Address Space.
2. Choose Node › Call Method… (Ctrl+Shift+M · ⇧⌘M), click **Call Method…** in the toolbar, or right-click and choose
   **Call Method…**.

Call Method loads the method's argument definitions first ("Loading method signature…").

![Call Method with inputs filled in and outputs returned](images/call-method.png)

## Inputs and outputs

**Input Arguments** lists one row per argument. Edit values the same way as in Write Value; see
[Write a value](Write-a-value.md). Hover an argument name to read its description. A method without inputs displays
"No input arguments".

**Output Arguments** displays "Call the method to see output arguments." before the first call, or "No output arguments"
if the method returns none.

## Call

Click **Call** or press Ctrl+Enter (Control+Enter on macOS too). Nova displays "Calling X…", then reports the outcome
along with elapsed time and timestamp (such as "12 ms · 14:03:07"):

- "Call succeeded: …"
- "Call uncertain: …"
- "Call failed: …" with the status code. If the server rejected one or more inputs, Nova marks them in the **Result**
  column and notes "Change the input marked in Result and call again." (or "inputs" when multiple failed).
- "Nothing was sent: …"

Output values appear under **Output Arguments**. If Nova cannot determine whether the call reached the server, outputs
show "Outcome unknown: no outputs".

When you edit an input after a call, the prior outcome stays visible as "Previous call: …" and the outputs are marked
"From the previous call. The inputs have changed since."

## When the connection changes

- "The connection changed. Reload Signature before calling.": click **Reload Signature** to reload the method's
  signature on the new connection.
- "Not connected. Call is off until Nova reconnects."
- "Nothing was sent: the connection changed".

## Problems

See [Troubleshooting](Troubleshooting.md).
