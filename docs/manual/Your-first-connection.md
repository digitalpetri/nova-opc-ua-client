# Your first connection

Go from a new install to a live value in six steps using a public demo server.

You need Nova installed on [Linux](Install-on-Linux.md), [macOS](Install-on-macOS.md), or
[Windows](Install-on-Windows.md), and internet access. You can also use your own server in step 2.

## 1. Start Nova

The empty window shows "Add an OPC UA server to browse its address space, inspect its nodes and watch their values.",
with **Add Server…** and **Try the Milo Demo Server** below.

![Nova on its first start](images/first-start.png)

## 2. Add the demo server

Click **Try the Milo Demo Server**. Add Server opens prefilled with Display name "Milo Demo Server" and Server URL
`opc.tcp://milo.digitalpetri.com:62541/milo`.

To use your own server instead, click **Add Server…** (Ctrl+N · ⌘N) and enter its URL, such as `opc.tcp://host:4840`.

## 3. Get its endpoints

Click **Get Endpoints**. Nova lists the endpoints the server offers and selects the endpoint with security policy None
and Anonymous identity for the quickest first connection.

Keep that selection and click **Add**. **Connect after adding** is checked by default, so Nova connects immediately.

## 4. Browse the address space

The toolbar's connection status changes to "Connected". The Address Space pane opens Root and Objects, with Server
selected.

## 5. Read a value

In the Address Space, expand Objects and a folder beneath it, then select a Variable. Attributes & References shows its
attributes. The Value row shows its current value; expand it for its StatusCode, SourceTimestamp, and ServerTimestamp.
(For a value that changes on its own in the next step, open Objects › Demo › Dynamic on the demo server, or Objects ›
Server › ServerStatus › CurrentTime on any server.)

![A Double Variable selected, showing its attributes and references](images/connected-attributes.png)

## 6. Watch it change

With the Variable selected, press Ctrl+Shift+A · ⇧⌘A, or choose Node › Add to Subscription. Nova switches to the
Subscriptions & Monitored Items tab, adds the Variable to "Subscription 1", and updates its value as it changes.

## Next

- Connect with security: [Choose a secure endpoint](Choose-a-secure-endpoint.md).
- Manage multiple servers: [Organize your servers](Organize-your-servers.md).
- Learn the window layout: [The main window](The-main-window.md).
