# Get help

Where to ask a question, report a bug, or request a feature, and what information to include.

## Ask in Discussions

Nova's Help menu opens a new discussion in
[nova-opc-ua-client Discussions](https://github.com/digitalpetri/nova-opc-ua-client/discussions) in your browser:

- **Get Help…**: a question, in General.
- **Report a Bug…**: a bug report, in Bug Reports.
- **Request a Feature…**: a feature request, in Feature Requests.

Each opens a template form. Posting requires a GitHub account.

## What a bug report needs

- **Nova's version**: shown in Help › About Nova (Nova › About Nova on macOS), along with Eclipse Milo's version.
- **Operating system** and version.
- **OPC UA server**: product and version (shown in Manage Servers' Product and Version columns), plus the endpoint's
  security policy and mode.
- **What happened**: what you did, what you expected, and what Nova showed. Include exact message text or a screenshot.
- **Logs**: Help › Open Log Folder opens the folder containing `nova.log`. Review the log before posting—it contains
  your server names and addresses.

## The logs

- `logs/nova.log`: Nova's application log. `logs/agent.log`: the MCP Log's tool calls. See
  [Where Nova keeps its data](Where-Nova-keeps-its-data.md).
- For a failed update, the installer writes `velopack_com.digitalpetri.nova.log` in `%LOCALAPPDATA%\velopack\` on
  Windows, or in the system temporary folder on macOS and Linux.

## Security problems

Report a security problem privately, with
[Report a vulnerability](https://github.com/digitalpetri/nova-opc-ua-client/security/advisories/new) on the
repository's Security tab. Do not post it in Discussions.
