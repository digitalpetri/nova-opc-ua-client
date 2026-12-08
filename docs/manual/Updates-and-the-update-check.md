# Updates and the update check

How Nova updates itself, how to choose between Release and Dev updates, what its update check sends, and how to turn off
automatic checks.

Nova updates itself only when running from an installed build configured with an update feed. A Linux AppImage in a
read-only folder cannot update itself. See [Install on Linux](Install-on-Linux.md).

## Check for updates

Choose Help › Check for Updates…. Nova displays "Checking for updates…", followed by one of:

- "Nova is up to date", "Version X is the newest."
- "Nova X is available", "You have Y. The download is N MB.", with **Download**. Nova then displays "Downloading Nova
  X…". Closing the dialog keeps the download running in the background.
- When moving to a train whose newest build is older than your current build: "\<Train\>'s newest is an earlier version",
  "\<Train\> has X, and you have Y. Nova moves to \<Train\> by installing it. Nova keeps your workspace and settings. The
  download is N MB.", with **Download**.
- "Nova X is ready to install", "Restart Nova to install it now. Otherwise it installs the next time Nova starts.",
  with **Restart Nova**. For an earlier version, Nova displays "Restart Nova to install it." instead: an earlier version
  installs only when you click **Restart Nova**, not on the next start.
- "Could not check for updates", "Could not download Nova X", or "Could not restart into Nova X", with **Try Again**.
- "The update feed lists no releases", with **Try Again**.

## Status bar notices

- "Nova X is available." (or "Nova X, an earlier version, is available."), with **Update…**, which opens Check for
  Updates. Its × button dismisses the notice.
- When a background download finishes with the dialog closed: "Downloaded Nova X, which installs when Nova next starts",
  or "Downloaded Nova X. Restart Nova to install it." for an earlier version.
- After eight weeks of failed automatic checks: "Nova has not been able to check for updates since \<date\>. Get the
  newest Nova at nova.digitalpetri.com." Clicking it opens `https://nova.digitalpetri.com` in your browser, and its ×
  button dismisses it.
- After an update, the status bar displays "Updated Nova to X", "Nova follows \<Train\> now, at X" after switching trains,
  or "Could not update Nova to X: Nova Y is still installed".

## How an update installs

- Nova downloads the full release from its signed update feed and verifies the download against the feed.
- The update installs when you click **Restart Nova**, or on the next start (an earlier version installs only when you
  click **Restart Nova**). Your data folder, with your workspace and settings, is preserved.
- On Linux, Nova replaces the AppImage file in place, so the file keeps its existing name even after switching between
  Release and Dev.
- On macOS, if Nova is installed in `/Applications`, macOS prompts for an administrator password.

## Release and Dev updates

In Settings › Updates, under **Updates From**, choose which updates Nova follows:

- **Release**: "Published releases of Nova."
- **Dev**: "A build of what comes next, for testing."

Choosing the other option takes effect while Nova runs and opens Check for Updates on that train immediately. Nothing
downloads until you click **Download**. Both options are disabled while a switch ("Switching updates to \<Train\>…"), a
download or update restart ("Finish the update under way first."), or File › Restart Nova ("Nova is restarting.") is
under way.

Moving to **Release** from a Dev build may install an earlier version. Check for Updates warns you before you download,
and Nova keeps your workspace and settings. Click **Restart Nova** once the download finishes; an earlier version does
not install on the next start.

## Settings › Updates

- **Updates From**: **Release** ("Published releases of Nova.") or **Dev** ("A build of what comes next, for testing.").
- **Check for updates automatically**: on by default.
- **Weeks between checks**: 1 to 52 (default 1). When following **Dev**, Nova omits this setting and displays "Dev
  builds check daily."
- **Check Now**, and "Last checked: …".

See [Settings](Settings.md).

## When Nova checks

Two minutes after startup, and every six hours while running, Nova checks whether an update check is due. A check is due
once the configured number of weeks has passed since the last successful check, or one day after a failed check. When
following **Dev**, Nova checks daily.

Nova also checks whenever you click **Check Now**, choose Help › Check for Updates…, or switch **Updates From**, whether
automatic checks are on or off.

## What the update check sends

Each check sends the update service:

- the install ID: a random UUID that Nova generates on its first update check and stores in `.update-check.json`, which
  identifies this data directory and nothing else;
- Nova's version, the operating system and its version, and the locale Nova runs in;
- whether this Nova ever opened the Certificates window, Manage Servers, Settings, Keyboard Shortcuts, the Subscriptions
  & Monitored Items tab, the MCP Log, Write Value, Call Method, Add to Subscription from an Object, or Connect as
  Another;
- whether it ever enabled the MCP server, chose a result from Search…, or used the Dark theme;
- which security policies and modes, and which kinds of identity, it ever connected with.

Each of the last three items is sent as yes or no, never as a count. Nothing else is sent: no server addresses or names,
no nodes, values, or certificates, and no usernames, passwords, or file paths.

## Turn automatic checks off

In Settings › Updates, uncheck **Check for updates automatically**. Nova then checks only when you trigger a check
manually.
