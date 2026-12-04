# Install on Windows

Install, update, and uninstall Nova on Windows.

## System requirements

- Windows on x64.
- About 200 MB of disk space.

## Download

Download the Windows installer from the [Releases](https://github.com/digitalpetri/nova-opc-ua-client/releases) page.

## Install

1. Run the installer. It does not require administrator rights.
2. It installs Nova for your user account in `%LOCALAPPDATA%\com.digitalpetri.nova\`, adds Start menu and desktop
   shortcuts, and starts Nova.

### If Windows SmartScreen blocks the installer

The installer is signed through Azure Artifact Signing by Kevin Herron. A new release can still trigger "Windows
protected your PC" until it builds reputation.

1. Click **More info**.
2. Verify that the publisher is Kevin Herron.
3. Click **Run anyway**.

Once installed, Nova starts without further warnings.

## First start

Nova creates its data folder (`%LOCALAPPDATA%\Nova`) and its own certificates, then opens an empty window. See
[Where Nova keeps its data](Where-Nova-keeps-its-data.md).

Next: [Your first connection](Your-first-connection.md).

## Update

- Nova checks for updates automatically. When an update is available, the status bar shows "Nova X is available." with
  **Update…**.
- Choose Help › Check for Updates… to check at any time.
- While Nova runs, Task Manager shows two `nova.exe` processes: a launcher and Nova itself. Ending the launcher also
  ends Nova.

See [Updates and the update check](Updates-and-the-update-check.md).

## Uninstall

1. Open Windows Settings › Apps.
2. Find Nova and choose **Uninstall**.

Uninstalling removes Nova, its shortcuts, and its install folder. Your servers, certificates, and logs stay in
`%LOCALAPPDATA%\Nova`, and the installer's logs stay in `%LOCALAPPDATA%\velopack\`. Delete both folders if you want a
clean slate.

## Problems

- Windows blocks the installer: see
  [If Windows SmartScreen blocks the installer](#if-windows-smartscreen-blocks-the-installer).
- Nova will not start: check the message in "Nova Could Not Start" or "Nova Is Already Running", and inspect
  `%LOCALAPPDATA%\Nova\logs\nova.log`. See [Troubleshooting](Troubleshooting.md).
