# Install on Linux

Run, update, and remove Nova's AppImage on Linux.

## System requirements

- Linux on x64 with a desktop environment.
- FUSE, which the AppImage uses to mount itself. If FUSE is not installed, see [Without FUSE](#without-fuse).
- About 70 MB of disk space for the AppImage.

## Download

Download the AppImage from the [Releases](https://github.com/digitalpetri/nova-opc-ua-client/releases) page. The
AppImage is not signed.

## Install

1. Create a folder you own, such as `~/Applications`, and move the AppImage into it.
2. Make the file executable: run `chmod +x` in a terminal, or enable executing as a program in your file manager's
   Properties dialog.
3. Run the AppImage.

Keep the AppImage in a folder your user account can write to. Nova updates itself by replacing the AppImage file. If
the AppImage or its folder is not writable by your user account, Nova does not update itself, and Help › Check for
Updates… is not shown. Nova never asks for root privileges.

## Without FUSE

If FUSE is missing, the AppImage cannot mount itself and exits. Install FUSE, or run the AppImage without mounting it:

```sh
APPIMAGE_EXTRACT_AND_RUN=1 ./<AppImage filename>
```

Nova runs without FUSE and still updates itself.

## First start

Nova creates its data folder (`~/.local/share/nova`, or `$XDG_DATA_HOME/nova` if `XDG_DATA_HOME` is set) and its own
certificates, then opens an empty window.

Next: [Your first connection](Your-first-connection.md).

## Update

- Nova checks for updates automatically and notifies you in the status bar. Choose Help › Check for Updates… to check
  at any time. See [Updates and the update check](Updates-and-the-update-check.md).
- Multiple Nova instances can run from the same AppImage, each with its own data folder (`NOVA_DATA_DIR`). Updating
  replaces the AppImage file while other running instances continue safely.

## Uninstall

1. Exit Nova.
2. Delete the AppImage file.

Your servers, certificates, and logs stay in `~/.local/share/nova`, and downloaded updates stay in
`~/.cache/nova/velopack/`. Delete both folders if you want a clean slate.

## Problems

- Help has no Check for Updates… item: the AppImage or its folder is not writable by your user account. Move the
  AppImage to a writable folder such as `~/Applications`.
- The AppImage will not start: run it from a terminal to see the error. If FUSE is missing, see
  [Without FUSE](#without-fuse).
