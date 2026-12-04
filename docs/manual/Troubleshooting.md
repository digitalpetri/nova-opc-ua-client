# Troubleshooting

Look up a Nova message by its text to see what it means and what to do.

Most messages explain what to do next. Hover a connection's status for full failure details.

## Connections

| Nova says | What it means | What to do | More |
| --- | --- | --- | --- |
| **Connection Refused**: "The server refused the secure connection" | The server may not trust Nova's certificate | Export Nova's certificate and have the server administrator trust it | [Get a server to trust Nova](Get-a-server-to-trust-Nova.md) |
| **Untrusted Certificate**: "Nova does not trust the certificate of X" | Nova does not trust the server's certificate yet | Compare its thumbprint with the server's, then click Trust | [Trust a server's certificate](Trust-a-server's-certificate.md) |
| **Certificate Not Trusted**: "Nova still does not trust the server's certificate" | The certificate's chain requires more than the server sent | Add the CA certificate as an issuer | [Trust a server's certificate](Trust-a-server's-certificate.md) |
| "Nova cannot trust this server yet" | A CA certificate required by the chain is missing | Import it with Add as Issuer, then connect again | [Trust a server's certificate](Trust-a-server's-certificate.md) |
| **Certificate Problem**: "Nova trusts the certificate of X, but it has a problem" | A trusted certificate is expired, not yet valid, or does not name the host, or its trusted CA is expired or not yet valid | Click Accept if you expect it | [Trust a server's certificate](Trust-a-server's-certificate.md) |
| **Certificate Out of Date**: "Trusting the certificate cannot override its dates" | A CA-issued certificate is expired or not yet valid | Check this computer's clock, or have the server's certificate renewed | [Trust a server's certificate](Trust-a-server's-certificate.md) |
| "The endpoint is at X, not at the address you typed." | The server advertises a host your computer may not be able to reach | If that host never answers, check "Connect only at …, the address you typed" | [Add a server](Add-a-server.md) |
| "Retrying in N seconds", "Connection failed" | The connection attempt failed | Hover the status for the reason: a stopped server, firewall, or wrong port | [Connect and stay connected](Connect-and-stay-connected.md) |
| "Could not get endpoints" | Get Endpoints failed | Check the URL and port, and verify the server is running | [Add a server](Add-a-server.md) |
| "The server refused the username or password." | Wrong username or password | Connect and re-enter them | [Sign in to a server](Sign-in-to-a-server.md) |
| "The password does not open the certificate file." | Wrong password for a user certificate file | Connect and re-enter the password | [Sign in to a server](Sign-in-to-a-server.md) |
| **Different Server**: "The server at X is not the one saved" | Another server answered at the address, or the server was reinstalled | Click Use This Server if expected, or Edit Server… | [Connect and stay connected](Connect-and-stay-connected.md) |
| **Security Not Offered**: "X no longer offers …" | The server dropped the saved endpoint's policy or mode | Choose another endpoint in Edit Server | [Choose a secure endpoint](Choose-a-secure-endpoint.md) |

## Values

| Nova says | What it means | What to do | More |
| --- | --- | --- | --- |
| A value shows `Bad_…` | The server returned a bad status, such as `Bad_NotReadable` or `Bad_UserAccessDenied` | Often a permissions issue; sign in as another user | [Watch values](Watch-values.md) |
| "Write refused: …" | The server refused the write, such as `Bad_NotWritable` or `Bad_TypeMismatch` | Check user permissions and the value's data type | [Write a value](Write-a-value.md) |
| "Call failed: …" | The server refused the call | Update the input marked in Result, or check user permissions | [Call a method](Call-a-method.md) |

## Starting Nova

| Nova says | What it means | What to do | More |
| --- | --- | --- | --- |
| **Nova Is Already Running** | Another Nova instance is using the same data folder | Switch to it, or start this instance with `NOVA_DATA_DIR` | [Where Nova keeps its data](Where-Nova-keeps-its-data.md) |
| **Nova Could Not Start** | Nova cannot use its data folder, or startup failed | Check the error message and log; set `NOVA_DATA_DIR` or fix the folder | [Where Nova keeps its data](Where-Nova-keeps-its-data.md) |
| **Damaged Workspace File**, **Newer Workspace File** | Nova cannot load `workspace.json` | Check where Nova moved or left the file | [Where Nova keeps its data](Where-Nova-keeps-its-data.md) |
| The AppImage won't run (Linux) | FUSE is missing | Install FUSE, or run with `--appimage-extract-and-run` | [Install on Linux](Install-on-Linux.md) |

## Updates and MCP

| Nova says | What it means | What to do | More |
| --- | --- | --- | --- |
| "Could not check for updates" | Nova could not reach the update feed | Check your network connection, then click Try Again | [Updates and the update check](Updates-and-the-update-check.md) |
| "The update feed lists no releases" | The feed currently lists no Nova release | Try again later | [Updates and the update check](Updates-and-the-update-check.md) |
| No Check for Updates… in Help | Nova is not running from an installed build with an update feed, or the Linux AppImage (or its folder) is not writable | Download the newest Nova from Releases, or move the AppImage to a writable folder | [Updates and the update check](Updates-and-the-update-check.md) |
| "Port N is in use. Choose another port." | Another program is using the MCP port | Choose another port and re-run the agent's setup command | [Connect a coding agent](Connect-a-coding-agent.md) |
| Codex lists no Nova tools | Codex does not have MCP's 2026-07-28 revision enabled | Run `codex features enable mcp_2026_07_28` | [Connect a coding agent](Connect-a-coding-agent.md) |

## Still stuck

Help › Open Log Folder opens the folder containing `nova.log`. Ask in Discussions and include the relevant log entries.
See [Get help](Get-help.md).
