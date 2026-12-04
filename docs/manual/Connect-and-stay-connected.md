# Connect and stay connected

Connect and disconnect servers, read connection statuses, and see how Nova handles retries and reconnects.

## Connect and disconnect

| Command | Shortcut | Where |
| --- | --- | --- |
| Connect | Ctrl+L · ⌘L | Server menu, toolbar, servers pane, Manage Servers |
| Disconnect | Ctrl+Shift+L · ⇧⌘L | Server menu, toolbar, servers pane, Manage Servers |
| Reconnect | Ctrl+Shift+R · ⇧⌘R | Server menu |
| Connect All, Disconnect All | — | Server menu |

Select multiple servers in the servers pane or Manage Servers to connect or disconnect them together.

Nova remembers which servers you left connected. On the next start, it reconnects every server you did not disconnect,
except disabled servers.

When Nova connects multiple servers at once (such as at startup), it connects at most 8 concurrently by default; the
rest show "Waiting to connect". Change this limit in Settings › Connections › "Servers connecting at once". Connecting a
single server never waits in the queue.

## Connection statuses

The toolbar shows the selected server's status, and the servers pane shows each server's state icon.

- "Disconnected", "Disabled", "No server" (gray): Nova is not connecting.
- "Connecting…", "Reconnecting…", "Retrying in N seconds", "Retrying…" (amber, pulsing): Nova is connecting or retrying.
- "Waiting to connect" (amber): queued behind other connections in progress.
- "Password needed" (amber): Nova needs a password; Connect prompts for it. See
  [Sign in to a server](Sign-in-to-a-server.md).
- "Connected" (green).
- "Connection failed" (red): Nova stopped and will not retry until you act.

**Hover the status to see why.** Its tooltip explains why a connection failed and what Nova is doing next.

![The retrying status tooltip showing why the connection failed](images/connection-retrying.png)

## Automatic recovery

- **Retries**: Nova retries a failed initial connection with a countdown ("Retrying in N seconds").
- **Reconnects**: Nova reconnects a lost session ("Reconnecting…") and recreates its subscriptions on the server.
- **Saved endpoints**: if discovery fails, Nova connects using the last saved endpoints.
- **Address fallback**: if the server's advertised endpoint host is unreachable, Nova tries the address you typed unless
  you checked "Connect only at …". See [Add a server](Add-a-server.md).

Saved-endpoint and address-fallback connections show warnings directly in the status bar ("Saved endpoints: no discovery
at …" and "At …, not the server's …") and in the toolbar's connection status tooltip. Hover a warning for details.

## When the server has changed

Nova identifies a server by its ApplicationUri. If a server with a different ApplicationUri answers at the address, Nova
prompts with **Different Server**: "The server at X is not the one saved", showing what it calls itself now instead of
the saved URI ("It may have been reinstalled, or another server may answer at this address.").

- **Use This Server** saves the new server URI and endpoints and connects. Nova still verifies the server's certificate.
- **Edit Server…** opens the server's settings instead.

If multiple servers answer at the address, the prompt states "Other servers answer at this address too. Choose one in
Edit Server."

## Disable a server

Choose Server › Disable Server to prevent Nova from connecting to a server at startup or during Connect All. Disabled
servers appear muted in server lists, and the Address Space shows "Nova does not connect to a disabled server." with an
**Enable** button.

To re-enable a server, choose Server › Enable Server or uncheck **Disabled** in Edit Server.

## Status bar connection summary

The status bar shows the selected server, its security policy, and its user identity whether connected or not. Hover it
for the endpoint URL, security policy and mode, Nova's certificate and SHA-1 thumbprint, and session name and timeout.
Active connection warnings appear directly in the status bar beside it, with details in their tooltips.

## Problems

See [Troubleshooting](Troubleshooting.md) for refused connections, retries, passwords, and certificate errors.
