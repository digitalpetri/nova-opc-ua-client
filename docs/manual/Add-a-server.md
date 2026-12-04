# Add a server

Add a server to your workspace, and edit or remove it later.

## Open Add Server

Choose Server › Add Server… (Ctrl+N · ⌘N) or click **Add Server…** in the toolbar. Add Server is also in the servers
pane's context menu and on the first-start empty window.

The dialog has three tabs: **Endpoint**, **Identity**, and **Advanced**. Most servers need only **Endpoint**.

## Endpoint

1. In **Server URL**, enter the server's `opc.tcp://host:port` URL. Invalid URLs show "Enter an opc.tcp URL, such as
   opc.tcp://host:4840."
2. Click **Get Endpoints** or press Enter in the URL field. Nova calls FindServers on the URL, then calls GetEndpoints
   on the server.
   - If the URL returns multiple servers (such as a discovery server), **Choose Server** lists them with Name,
     Discovery URL, Server URI, and Product URI. Select one.
   - If discovery fails, Nova displays "Could not get endpoints" and the reason.
3. Select an endpoint under **Endpoints**. For a new server, Nova selects an endpoint with security policy None and
   Anonymous identity when available. **Recommended** marks the strongest secured endpoint the server offers that Nova
   supports. See [Choose a secure endpoint](Choose-a-secure-endpoint.md).
4. **Display name** is the name Nova shows for the server. It defaults to the URL's host until Get Endpoints fills in
   the server's own name. Edit it as needed.
5. **Folder** sets where the server is filed, or "Top level". **Tags** are comma-separated words for searching and
   filtering ("A tag has no spaces.").
6. Leave **Connect after adding** checked to connect as soon as you click **Add**.

![Add Server after Get Endpoints: None selected, Recommended endpoint badged](images/add-server-endpoints.png)

### When the server returns a different address

A server can advertise a different host in its endpoints, such as an internal hostname that your computer cannot reach.
Nova warns under the list: "The endpoint is at X, not at the address you typed. Nova tries it first, then Y."

Check **Connect only at Y, the address you typed** to skip the advertised host. This is common behind NAT, a VPN, or
Docker.

## Identity

Choose how Nova authenticates: Anonymous, Username, or Certificate. See [Sign in to a server](Sign-in-to-a-server.md).

## Advanced

Get Endpoints fills these fields when you select an endpoint. Set them manually for a server you cannot reach yet. Any
blank field uses the default shown in its placeholder.

| Field | Purpose | When blank |
| --- | --- | --- |
| Endpoint URL | Endpoint address Nova connects to | "Default (the server URL)" |
| Security policy | Endpoint security policy | — |
| Message security mode | None, Sign, or SignAndEncrypt ("Security policy None requires mode None.") | — |
| Server URI | Expected server ApplicationUri | "Any server" |
| Token policy ID | Endpoint user token policy ID | "Default (Nova chooses)" |
| Saved endpoints | Cached endpoints from the last discovery, used if discovery fails; **Forget** clears them | — |
| Session name | Session name reported to the server | "Default (Nova: X)", where X is the display name |
| Session timeout (ms) | Requested session timeout | "Default (120000)" |
| Request timeout (ms) | How long Nova waits for a response | "Default (60000)" |

If the saved endpoints do not match the settings above them, Nova notes: "None of these fits the settings above. Add
does not keep them." (or "Save does not keep them." in Edit Server).

## Add an unreachable server

1. Enter its **Server URL**. A URL alone is enough to add a server.
2. If it requires security, set **Security policy** and **Message security mode** on **Advanced** (and **Endpoint URL**
   if it differs from the Server URL).
3. Uncheck **Connect after adding** and click **Add**.

Connect later when the server is reachable. See [Connect and stay connected](Connect-and-stay-connected.md).

## Edit a server

Select the server and choose Server › Edit Server… (Ctrl+E · ⌘E), or click **Edit Server…** in the toolbar. The same
dialog opens as **Edit Server**, with **Save** and a **Disabled** checkbox.

- If Get Endpoints reaches a server with a different ApplicationUri than the saved one, Nova warns "This is not the
  server saved" and shows the URI that answered.
- When a password is saved for the server, the **Identity** tab shows a **Password** row reading "Saved" with
  **Forget** (clicking **Forget** changes it to "Not saved", and **Save** deletes the saved password).

## Remove a server

Choose Server › Remove Server, right-click the server and choose Remove Server, or press Delete in the servers pane.
Nova asks "Remove the server “X”?". Confirming disconnects the server, removes its settings, and deletes its
subscriptions. Edit › Undo cannot restore a server you remove yourself.

## Connect as another user

Choose Server › Connect as Another… to add a second entry for the same server, prefilled from the existing one and
opened on the **Identity** tab.

## Problems

See [Troubleshooting](Troubleshooting.md) for "Could not get endpoints", unreachable endpoint addresses, and related
errors.
