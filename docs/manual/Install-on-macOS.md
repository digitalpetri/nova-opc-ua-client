# Install on macOS

Install, update, and uninstall Nova on macOS.

## System requirements

- A Mac with Apple silicon.
- About 135 MB of disk space once installed.

## Download

Download the macOS installer (`.pkg`) from the [Releases](https://github.com/digitalpetri/nova-opc-ua-client/releases)
page.

## Install

1. Open the `.pkg`. It is signed and notarized, so macOS opens it without a Gatekeeper warning.
2. Choose where to install Nova:
   - For all users, in `/Applications` (macOS prompts for an administrator password).
   - For your user account only, in `~/Applications`.
3. When installation finishes, the installer starts Nova.

## First start

macOS asks whether Nova may find and connect to devices on your local network, showing Nova's reason: "Nova connects to
the OPC UA servers on your local network." Click **Allow**. Without this permission, Nova cannot reach servers on your
local network. To change it later, open System Settings › Privacy & Security › Local Network.

- Nova creates its data folder (`~/Library/Application Support/Nova`) and its own certificates, then opens an empty
  window.
- Nova's menus appear in the macOS menu bar at the top of the screen. The Nova menu holds About Nova, Settings… (⌘,),
  and Quit Nova (⌘Q). See [The main window](The-main-window.md).

Next: [Your first connection](Your-first-connection.md).

## Update

- Nova checks for updates automatically and notifies you in the status bar. Choose Help › Check for Updates… to check
  at any time.
- Updating a copy of Nova installed in `/Applications` prompts for an administrator password.

See [Updates and the update check](Updates-and-the-update-check.md).

## Uninstall

1. Quit Nova (⌘Q).
2. Move `Nova.app` from `/Applications` or `~/Applications` to the Trash.

Your servers, certificates, and logs stay in `~/Library/Application Support/Nova`, and downloaded updates stay in
`~/Library/Caches/velopack/com.digitalpetri.nova/`. Delete both folders if you want a clean slate.

## Problems

- Nova cannot reach a server on your local network that other computers reach: allow Local Network access as described
  in [First start](#first-start).
- The top of the window looks different from the screenshots: Settings › Appearance › Window offers three macOS window
  styles. See [Settings](Settings.md).
