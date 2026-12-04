# Where Nova keeps its data

Where Nova stores your servers, certificates, settings, and logs, and how to move, share, back up, or reset them.

## The data folder

Help › Open Data Folder opens the data folder. If Nova cannot open a file manager, it shows the folder's path to copy.

- **Windows**: `%LOCALAPPDATA%\Nova`
- **macOS**: `~/Library/Application Support/Nova`
- **Linux**: `$XDG_DATA_HOME/nova`, or `~/.local/share/nova`

To use a different folder, set `NOVA_DATA_DIR` before starting Nova.

## What is in it

- `workspace.json`: your servers, folders, tags, subscriptions, monitored items, and encrypted saved passwords.
  `workspace.json.bak` holds the previous saved copy without passwords.
- `passwords.key`: the key that decrypts saved passwords. Nova creates it the first time you save a password.
- `settings.json`: Settings › Connections and Settings › Updates.
- `ui-state.json`: window position and size, panes, recent servers, theme, backdrop, macOS window style, Status Counts,
  Manage Servers size, MCP Log open state, and last Settings page.
- `agent.json`: Settings › MCP.
- `.update-check.json`: state kept between update checks (including the random install ID). See
  [Updates and the update check](Updates-and-the-update-check.md).
- `application-id`: the ID in Nova's Application URI (`urn:digitalpetri:nova:<id>`), generated on first start.
- `instance.lock`: a lock file Nova holds while running.
- `pki/default/`: Nova's own certificates and keys in `own/`, trusted certificates in `trusted/`, CA issuer certificates
  in `issuer/`, rejected certificates in `rejected/`, and accepted certificate problems in `accepted/`.
- `logs/nova.log`: Nova's application log. Rotates at 10 MB to `nova.1.log`, keeping up to five files.
- `logs/agent.log`: the MCP Log's tool calls. Rotates the same way.

Nova writes changes immediately.

## One Nova per folder

Only one instance of Nova can use a data folder at a time. A second instance shows "Nova Is Already Running" ("Another
Nova is using the data directory:") and exits. To run multiple instances at once, give each its own folder with
`NOVA_DATA_DIR`.

## Share a workspace

Copy `workspace.json` to another computer's data folder. It does not expose saved passwords: passwords decrypt only with
`passwords.key`, which stays behind. Nova prompts for each password once on the other computer.

- `workspace.json` can be a symbolic link, such as to a shared folder. Nova preserves the link when saving.
- Certificates do not travel with the workspace. Each Nova installation has its own, and each server must trust each
  Nova.

## Back up and start fresh

- **Back up**: quit Nova and copy the entire data folder.
- **Start fresh**: quit Nova, move the data folder aside, and start Nova. Nova generates new certificates, so each
  server must trust them again.

## When the workspace file is a problem

Nova checks `workspace.json` on startup:

- **Damaged Workspace File**: "The workspace file could not be loaded". The file is damaged or invalid. Nova moves it
  aside, tells you where, and starts with an empty workspace.
- **Workspace File Could Not Be Loaded**: Nova could not read the file or could not move it aside. It leaves the file
  untouched, starts with an empty workspace, and disables saving.
- **Newer Workspace File**: "The workspace file was written by a newer version of Nova". Nova leaves the file untouched,
  starts with an empty workspace, and disables saving. Update Nova to use the file.
- **Workspace Link Could Not Be Resolved**: `workspace.json` is a symbolic link whose target Nova cannot find. Nova
  leaves the link in place, starts with an empty workspace, and disables saving.

For the last three notices, Nova warns: "Nothing you change before Nova quits will be kept."

When Nova cannot start at all, it shows "Nova Could Not Start": "Set NOVA_DATA_DIR to use another directory, or fix this
one and start Nova again."

## The installer's files

The installer stores its packages and log separately from the data folder. See
[Install on Linux](Install-on-Linux.md), [Install on macOS](Install-on-macOS.md), and
[Install on Windows](Install-on-Windows.md).
