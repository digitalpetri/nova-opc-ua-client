# Watch values

Subscribe to Variables and watch their values update live.

**Subscriptions & Monitored Items** (Ctrl+2 · ⌘2) shows the selected server's subscriptions while connected.

Subscriptions belong to a server and are saved in your workspace. Nova creates them on the server each time it connects
and recreates them after a reconnect.

## Add Variables

1. Select one or more Variables in the Address Space.
2. Choose Node › Add to Subscription (Ctrl+Shift+A · ⇧⌘A), click **Add to Subscription** in the toolbar, or right-click
   and choose **Add to Subscription**. You can also drag nodes onto the table, the subscription bar, or the subscription
   selector.

Nova adds the Variables to the active subscription and confirms in the status bar (such as "Added 3 items to
Subscription 1"). If the server has no subscription yet, Nova creates "Subscription 1". Drop nodes onto **New
Subscription** (+) to add them to a new subscription.

### Add from an Object

Select an Object and choose **Add to Subscription**. Nova opens a dialog listing Variables under that Object, checked by
default as they are discovered.

- Choose **Direct children** or **All descendants**.
- **Leave out properties** is checked by default.
- **Filter by name or path** filters visible rows without changing what is checked.
- **Stop** halts a long browse while keeping Variables already found; **Resume** continues.
- Above 1,000 selected Variables, Nova warns: "Large addition", "Adding N Variables may slow the subscription."

Check the Variables you want and click **Add N Items**.

![Add to Subscription from an Object, listing its Variables](images/add-to-subscription.png)

## The subscription bar

From left to right:

- **Subscription selector**: a green dot indicates an active subscription on the server, red indicates a refused or lost
  subscription, and gray indicates one Nova has not created yet.
- **New Subscription** (+).
- **More** (⋯): opens Subscription Settings… and Delete Subscription. Right-clicking the selector opens the same menu.
- **Summary**: item count, revised publishing interval, and change count (such as "25 items · 1,000 ms · 846 changes"),
  plus "Paused" when publishing is disabled. Hover for keep-alive and lifetime counts.
- **Add to Subscription**, **Delete**, **Monitored Item Settings…**, and **Columns**.

## The monitored items table

Available columns are **Name**, **Value**, **Status**, **Source Time**, **Server Time**, **Sampling**, **Queue Size**,
and **NodeId**.

Click **Columns** or right-click the table header to configure:

- Which columns are visible (**Name** always shows).
- **Two Lines** (default) or **One Line**. In Two Lines mode, secondary values appear beneath primary ones ("Two lines
  show the NodeId under the name." and "Two lines show the server's time under the source's." under the header
  **Source / Server**). Status appears under Value, and Queue Size appears under Sampling.
- **Highlight Changes**: briefly highlights values that change after a quiet period.

![Live values updating in a subscription](images/subscription-live.png)

## Work with monitored items

- Press Space or choose **Show Value** to open a live value popover beneath the cell, including its status, source
  timestamp, and expandable structure fields or array elements. Press Space or Escape to close it.
- Double-click a value to open Write Value. See [Write a value](Write-a-value.md).
- Right-click for **Show Value**, **Write…**, **Monitored Item Settings…**, **Copy NodeId**, **Copy Value**, **Copy
  Value as JSON**, and **Delete Monitored Items** (or **Delete Monitored Item** for a single item).

## Failed items and revised settings

- If the server refuses an item, its status code (such as `Bad_NodeIdUnknown`) appears in red under the value in Two
  Lines mode, or in the Status column in One Line mode.
- If the server revises a sampling interval or queue size, the table shows the revised value; hover it to see what Nova
  requested ("Requested: …"). See
  [Subscription and monitored item settings](Subscription-and-monitored-item-settings.md).
- If the server refuses or loses a subscription, its selector dot turns red and a notice under the subscription bar
  explains why.

## Delete items and subscriptions

- Press Delete or Backspace on selected items to confirm removal ("Delete 3 monitored items?" / "Nova stops monitoring
  them.").
- Choose Subscription › Delete Subscription to confirm deleting the subscription ("Delete the subscription “X”?" / "Its
  N monitored items are deleted with it.").

## Problems

When the server is disconnected, the tab hides subscriptions and displays "Connect to browse X.". Subscriptions return
when Nova connects. See [Troubleshooting](Troubleshooting.md).
