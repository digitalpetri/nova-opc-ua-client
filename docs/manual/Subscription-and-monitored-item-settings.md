# Subscription and monitored item settings

Reference for subscription and monitored item settings, defaults, and server-revised values.

Settings can be edited only while connected. Nova sends your requested values to the server, which may revise them. See
[Part 4 §5.13](https://reference.opcfoundation.org/Core/Part4/v105/docs/5.13) and
[§5.14](https://reference.opcfoundation.org/Core/Part4/v105/docs/5.14).

## Subscription Settings

Open Subscription Settings from Subscription › Subscription Settings…, the subscription bar's **More** (⋯) button, or by
right-clicking the subscription selector.

A blank field displays "Default" and uses Eclipse Milo's default, shown below for a 1000 ms publishing interval.

| Field | Description | Default for new subscriptions |
| --- | --- | --- |
| Display name | Nova's label for the subscription | "Subscription N" |
| Publishing interval (ms) | Requested interval between publish notifications | 1000 (from Settings › Connections) |
| Publishing enabled | When off, the server holds changes and the subscription bar shows "Paused" | On |
| Requested lifetime count | Publishing intervals without a publish request before the server deletes the subscription | Default: 5 × keep-alive count (50) |
| Requested max keep-alive count | Empty publishing intervals before the server sends a keep-alive | Default: ceil(10,000 ms ÷ publishing interval), minimum 1 (10) |
| Max notifications per publish | Maximum notifications returned in a single publish response | Default: 65535 |
| Priority | 0 to 255; relative priority among this session's subscriptions | Default: 0 |

The server may revise the publishing interval and counts. The subscription bar summary shows the revised publishing
interval, and its tooltip shows the revised counts ("Keep-alive count: … · Lifetime count: …").

## Monitored Item Settings

Open Monitored Item Settings from Subscription › Monitored Item Settings…, the subscription bar's **Monitored Item
Settings…** button, or an item's context menu.

| Field | Description | Default for new items |
| --- | --- | --- |
| Sampling interval (ms) | Requested interval at which the server samples the Variable | 250 (from Settings › Connections) |
| Queue size | Maximum queued values kept between publish responses | 1 |
| Monitoring mode | **Reporting** (sample and report), **Sampling** (sample without reporting), or **Disabled** | Reporting |
| Discard oldest | When the queue is full: checked discards the oldest value; unchecked discards the newest | Checked |
| Deadband | **None**, **Absolute**, or **Percent** of the Variable's EURange | None |
| Deadband value | Minimum change required to report; Percent accepts 0 to 100 | — |

The **Sampling** and **Queue Size** columns display the server's revised values. Hover a cell to see what Nova requested
("Requested: …").

### Edit multiple items

Select multiple monitored items and open Monitored Item Settings…. The dialog prompts: "Check the settings to apply to
all N items."

- Settings shared by every selected item start checked with their common value.
- Settings that differ across items start unchecked and show "Varies".
- Only checked settings are changed ("Check at least one setting.").

## Default intervals for new subscriptions and items

Settings › Connections configures the default intervals for newly created subscriptions and items: **New Subscriptions**
› Publishing interval (ms), and **New Monitored Items** › Sampling interval (ms). "A subscription or monitored item
keeps the interval it was made with. Subscription Settings… and Monitored Item Settings… change it." See
[Settings](Settings.md).
