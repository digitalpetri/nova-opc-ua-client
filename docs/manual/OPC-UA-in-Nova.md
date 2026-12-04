# OPC UA in Nova

How Nova maps OPC UA concepts to its interface, with links to the specification.

This page is a mapping, not an OPC UA tutorial. All links point to the OPC UA specification, version 1.05, at
[reference.opcfoundation.org](https://reference.opcfoundation.org/).

## Discovery and endpoints

**Get Endpoints** calls FindServers on the URL to list available servers, then calls GetEndpoints on the server. If a
URL lists more than one server—such as a discovery server—**Choose Server** lets you pick one. Nova shows endpoints that
differ only by host and port as a single entry.

See [Part 4 §5.5](https://reference.opcfoundation.org/Core/Part4/v105/docs/5.5) for discovery, and
[§7.14](https://reference.opcfoundation.org/Core/Part4/v105/docs/7.14) for EndpointDescription. In Nova:
[Choose a secure endpoint](Choose-a-secure-endpoint.md).

## Security policies and modes

Nova groups endpoints by the certificate it presents to the server. **Recommended** follows the server's SecurityLevel
among the secure endpoints Nova supports. With policy None, Nova presents no certificate, and nothing is signed or
encrypted.

See [Part 2](https://reference.opcfoundation.org/Core/Part2/v105/docs/) for the security model,
[Part 7](https://reference.opcfoundation.org/Core/Part7/v105/docs/) for security policies, and
[Part 6 §6.1](https://reference.opcfoundation.org/Core/Part6/v105/docs/6.1) for the security handshake.

## Certificates and trust

Nova generates seven application instance certificates, one for each key type. It maintains lists of trusted
certificates, CA issuer certificates, and rejected certificates. Trusting a CA trusts every certificate it issues. Nova
checks CA-issued certificates against the CA's revocation list when one is present.

See [Part 6 §6.2](https://reference.opcfoundation.org/Core/Part6/v105/docs/6.2). In Nova:
[Trust a server's certificate](Trust-a-server's-certificate.md) and
[The Certificates window](The-Certificates-window.md).

## Application URI and Server URI

Nova identifies a server by its ApplicationUri, labeled **Server URI** in the server dialog. If a server with a
different ApplicationUri answers at the saved address, Nova prompts with **Different Server**. Nova's own ApplicationUri
is `urn:digitalpetri:nova:<id>`.

See [Part 4 §7.2](https://reference.opcfoundation.org/Core/Part4/v105/docs/7.2) for ApplicationDescription.

## Identity tokens

Nova signs in as Anonymous, with a UserName, or with an X509 certificate (**Certificate**). It does not support issued
tokens. When an endpoint sends a password unencrypted, Nova warns you.

See [Part 4 §7.40](https://reference.opcfoundation.org/Core/Part4/v105/docs/7.40) for identity tokens, and
[§7.41](https://reference.opcfoundation.org/Core/Part4/v105/docs/7.41) for UserTokenPolicy. In Nova:
[Sign in to a server](Sign-in-to-a-server.md).

## NodeIds

Nova displays and copies NodeIds in text form using the namespace index: `i=2253`, `ns=2;s=Demo.Int32`, `ns=3;g=…`,
`ns=4;b=…`. For a monitored item not yet bound on the server, Nova copies its saved namespace-URI form: `nsu=…;s=…`.

See [Part 3 §8.2](https://reference.opcfoundation.org/Core/Part3/v105/docs/8.2) for NodeId, and
[Part 6 §5.1.12](https://reference.opcfoundation.org/Core/Part6/v105/docs/5.1.12) for its text encoding.

## Attributes and references

Attributes & References displays every attribute a node has and groups its references by reference type.

See [Part 3 §5](https://reference.opcfoundation.org/Core/Part3/v105/docs/5) for node classes and attributes, and
[§7](https://reference.opcfoundation.org/Core/Part3/v105/docs/7) for reference types. In Nova:
[Inspect a node](Inspect-a-node.md).

## Data types

Nova displays structures by field, unions by active field, optional fields with **Include Field**, option sets by bit
name, enumerations by name and number, and arrays or matrices by dimensions.

See [Part 3 §8](https://reference.opcfoundation.org/Core/Part3/v105/docs/8) for data types, and
[Part 5](https://reference.opcfoundation.org/Core/Part5/v105/docs/) for the information model. **Copy Value as JSON**
produces OPC UA JSON; see [Part 6 §5.4](https://reference.opcfoundation.org/Core/Part6/v105/docs/5.4).

## Subscriptions and monitored items

Nova displays the server's revised intervals and counts, showing the requested values in tooltips. It supports
Reporting, Sampling, and Disabled monitoring modes, and Absolute and Percent deadbands.

See [Part 4 §5.13](https://reference.opcfoundation.org/Core/Part4/v105/docs/5.13) and
[§5.14](https://reference.opcfoundation.org/Core/Part4/v105/docs/5.14). In Nova:
[Subscription and monitored item settings](Subscription-and-monitored-item-settings.md).

## Status codes

Nova displays status codes by name and numeric code, such as `Bad_NodeIdUnknown (0x80340000)`.

See [Part 4 §7.38](https://reference.opcfoundation.org/Core/Part4/v105/docs/7.38).

## Events

The Address Space groups targets of HasNotifier and HasEventSource references under **Event Notifiers** and
**Event Sources** rows.

See [Part 3 §7.18](https://reference.opcfoundation.org/Core/Part3/v105/docs/7.18) for HasNotifier, and
[§7.17](https://reference.opcfoundation.org/Core/Part3/v105/docs/7.17) for HasEventSource.

## MCP

MCP (Model Context Protocol) is not part of OPC UA. It lets a coding agent use Nova's tools. See
[Connect a coding agent](Connect-a-coding-agent.md).
