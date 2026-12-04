# Get a server to trust Nova

When a server refuses a secure connection from Nova, give the server's administrator Nova's certificate to trust.

A secured OPC UA connection requires mutual trust: Nova must trust the server's certificate, and the server must trust
Nova's certificate. Nova cannot configure trust on the server; only the server's administrator can.

## What a refusal looks like

Nova displays **Connection Refused**: "The server refused the secure connection". The dialog names the Nova certificate
the server may not trust and includes the server's status code, such as "It may not trust Nova's RSA SHA-256
certificate: …".

- If Nova knows the endpoint's security policy, it notes: "The endpoint's policy, X, needs that certificate. Only the
  server's administrator can trust it there."
- If the server returned a message, Nova quotes it: "The server says: “…”".

**Export Nova's Certificate…** and **Copy Thumbprint** act on the named certificate. After you close the dialog, the
Address Space keeps the failure reason along with a **Connect** button.

![Connection Refused showing Export Nova's Certificate… and Copy Thumbprint](images/connection-refused.png)

## Export Nova's certificate for the administrator

1. In Connection Refused, click **Export Nova's Certificate…**. Alternatively, open Tools › Certificates…, select the
   named certificate on **Nova's Certificates**, and click **Export…**.
2. Save the certificate as DER (`.der`) or PEM (`.pem`). Nova suggests a filename such as
   `Nova@desktop RSA SHA-256.der`.
3. Send the file to the server's administrator to mark as trusted on the server.
4. Reconnect with Server › Reconnect (Ctrl+Shift+R · ⇧⌘R).

Many servers store rejected client certificates automatically, so the administrator may be able to trust Nova's
certificate directly on the server without the file. Click **Copy Thumbprint** to copy its SHA-1 thumbprint so the
administrator can identify it.

## Nova's certificates

Nova creates its own certificates on first start. Each is self-signed, valid for five years, and carries:

- Subject `CN=Nova@<host>, O=digitalpetri`, where `<host>` is your computer's hostname;
- Application URI `urn:digitalpetri:nova:<id>`, shared across all of this Nova's certificates;
- your computer's hostname as a DNS Subject Alternative Name.

Nova creates seven certificates: RSA SHA-256 for RSA policies, plus one for each supported elliptic curve. The
endpoint's security policy determines which certificate Nova presents. See
[Choose a secure endpoint](Choose-a-secure-endpoint.md).

## Regenerate a certificate

**Regenerate** creates a new certificate and key pair. Use it when a certificate has expired or its private key may be
compromised.

1. Open Tools › Certificates… and select the certificate on **Nova's Certificates**.
2. Click **Regenerate**. Nova prompts: "Make a new X certificate for Nova, with a new key? Every server that trusts
   Nova's X certificate will have to trust the new one."
3. Provide the new certificate to each server's administrator.

Regeneration cannot be undone.

## Problems

If the server still refuses Nova after trusting a certificate, verify that the administrator trusted the exact
certificate named in the notice: an ECC endpoint requires that curve's certificate, not RSA SHA-256. See
[Troubleshooting](Troubleshooting.md).
