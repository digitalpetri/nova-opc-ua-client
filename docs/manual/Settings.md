# Settings

Every setting, where Nova stores it, and when it takes effect.

Open Settings with File › Settings… (Ctrl+,), or Nova › Settings… (⌘,) on macOS. It reopens to the page you viewed
last.

Each page is a tab: **Appearance**, **Connections**, **MCP**, and (on installed builds with an update feed) **Updates**.
Use Ctrl+1 through Ctrl+4 · ⌘1 through ⌘4 to switch pages.

Changes take effect and save automatically; there is no Save button. Close the window with **Close** or Escape on Linux
and Windows, or with its close button, ⌘W, or Escape on macOS.

Edit › Search… finds Settings pages by keyword, such as "dark mode", "publishing interval", "check for updates", or
"port".

## Appearance

| Setting | Choices | Takes effect |
| --- | --- | --- |
| Theme | **Light** (default), **Dark** | On next start |
| Window (macOS only) | "Toolbar in the title bar" (default), "Title bar above the toolbar", "Menus in the window" | On next start |
| Backdrop | "Show a backdrop in empty space" (on by default) | Immediately |

When a change requires a restart, the page notes it—for example, "Nova uses Dark from its next start."—alongside
**Restart Nova**. "A restart closes your connections and opens them again, and asks again for any password you did not
save."

Stored in `ui-state.json`.

## Connections

| Setting | Default | Range |
| --- | --- | --- |
| Connecting › Servers connecting at once | 8 | 1 to 100 |
| New Subscriptions › Publishing interval (ms) | 1000 | 0 or more |
| New Monitored Items › Sampling interval (ms) | 250 | 0 or more |

- "When Nova connects several servers, as at start, the rest wait their turn. Connecting a single server never waits."
- "A subscription or monitored item keeps the interval it was made with. Subscription Settings… and Monitored Item
  Settings… change it."

Stored in `settings.json`.

## MCP

| Setting | Default | Range |
| --- | --- | --- |
| Enable Nova's MCP server | Off | — |
| Port | 7840 | 1 to 65535 |

The page also shows the server's URL with **Copy URL**, and **Connect an Agent** with the setup command for each
supported agent. See [Connect a coding agent](Connect-a-coding-agent.md).

Stored in `agent.json`.

## Updates

This page appears only on installed builds configured with an update feed.

| Setting | Default | Choices / Range |
| --- | --- | --- |
| Updates From | The build's own train | **Release** ("Published releases of Nova."), **Dev** ("A build of what comes next, for testing.") |
| Automatic Checks › Check for updates automatically | On | — |
| Automatic Checks › Weeks between checks | 1 | 1 to 52 (omitted when following **Dev**, which checks daily) |

Changing **Updates From** takes effect while Nova runs and opens Check for Updates on the new train. Under **Status**,
**Check Now** checks immediately, and "Last checked: …" shows when Nova last checked. See
[Updates and the update check](Updates-and-the-update-check.md).

Stored in `settings.json`.

## When a setting can't be saved

If saving fails, Nova displays "These settings could not be saved" with the reason: "Changes here hold until Nova ends.
Retry once the file can be written." Click **Retry** once the file is writable.
