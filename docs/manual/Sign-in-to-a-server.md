# Sign in to a server

Authenticate as Anonymous, with a username and password, or with an X.509 certificate, and manage saved passwords.

## Choose an identity

1. Open Add Server, or choose Server › Edit Server… (Ctrl+E · ⌘E).
2. Open the **Identity** tab and choose **Anonymous**, **Username**, or **Certificate**.
3. Fill in the fields below and click **Add** or **Save**.

The endpoint determines which identities it accepts, shown in the **Identities** column of the endpoint list. Nova does
not support signing in with "Issued token".

### Username

Enter the **Username**. Nova prompts for the password when connecting. Leaving the field blank shows "Enter a username."

### Certificate

In **Certificate file**, enter the path to a PKCS#12 file (`.pfx` or `.p12`) containing the user certificate and private
key, or click **Browse…** to select it. Nova prompts for the file's password when connecting.

## Switch identity from the toolbar

The **Identity** button in the toolbar shows the selected server's current identity. Its menu lists Anonymous,
Username…, and Certificate… according to what the endpoint offers (plus the current identity, checked).

- Choosing **Anonymous** switches immediately and reconnects if the server is connected.
- Choosing **Username…** or **Certificate…** opens Edit Server on the **Identity** tab so you can enter the username or
  select the certificate file. Clicking **Save** applies the change and reconnects if the server is connected.

If the endpoint offers no identity Nova supports, the menu displays "No identity Nova can use".

## Passwords

When Nova connects and needs a password, it prompts for it with **Save password** checked by default and a **Connect**
button.

- **Saved**: Nova stores the password in `workspace.json`, sealed with a separate key file (`passwords.key`) in the data
  folder. Copying `workspace.json` without `passwords.key` does not expose saved passwords. See
  [Where Nova keeps its data](Where-Nova-keeps-its-data.md).
- **Not saved**: Nova holds the password in memory only until Nova exits, and prompts again on the next start or after
  Restart Nova.

In Edit Server, when a password is saved for that server, the **Identity** tab shows a **Password** row reading "Saved"
with **Forget**. Clicking **Forget** changes it to "Not saved", and **Save** removes the saved password.

### Refused or missing passwords

- **Wrong username or password**: Nova stops the connection with status "Connection failed" and drops the password. The
  prompt quotes the server's message ("The server says: “…”") if it returned one, or shows "The server refused the
  username or password."
- **Wrong certificate file password**: Nova stops with status "Connection failed", drops the password, and shows "The
  password does not open the certificate file."
- **No password held** (such as on startup for an unsaved password, or after cancelling the prompt): the status reads
  "Password needed", and Connect prompts for it again.

## Unencrypted passwords

Some endpoints accept passwords only without encryption. Nova warns in the server dialog: "This endpoint takes the
password unencrypted. Choose a secured endpoint to protect it." While connected on such an endpoint, the status bar
displays "Password sent unencrypted".

## Problems

See [Troubleshooting](Troubleshooting.md).
