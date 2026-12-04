# Trust a server's certificate

Verify and trust a server's certificate when Nova prompts, and see what each button does.

## When Nova prompts

When you connect to a secured endpoint whose server certificate Nova does not trust, Nova opens **Untrusted
Certificate**: "Nova does not trust the certificate of X". Nova never trusts a certificate automatically.

Nova prompts only for user-initiated connections: Connect, Reconnect, saving a server edit that connects, or restoring
connections at startup. Automatic retries do not open prompts; they report the failure in the connection status instead.

![The Untrusted Certificate prompt showing the server certificate details and thumbprints](images/trust-prompt.png)

## Verify the thumbprint

"Trust it only if its thumbprint is the one the server shows."

1. Obtain the server certificate's thumbprint from the server's configuration UI, certificate folder, or administrator.
2. Compare it against the prompt's **SHA-1 thumbprint** or **SHA-256 thumbprint**.
3. Trust the certificate only if the thumbprints match.

The prompt also displays Subject, Issuer, Valid from, Valid until, Application URI, DNS names, IP addresses, Key,
Signature, and a **Copy Thumbprint** button.

## Prompt buttons

- **Cancel** (default): trusts nothing and cancels the connection. Both Enter and Escape cancel.
- **Trust for This Session**: "Trust for This Session trusts it until Nova quits." The Certificates window labels it
  "This session".
- **Trust**: trusts the certificate permanently and connects. It appears on the Trusted tab in Tools › Certificates….

Refused certificates are saved on the Rejected tab of the Certificates window, where you can inspect or trust them
later. See [The Certificates window](The-Certificates-window.md).

## Certificate warnings

Above the details, the prompt lists any issues found with the certificate:

- "The certificate expired on …", or "The certificate is not valid until …".
- "The certificate does not name the host Nova connects to, …".
- "The server did not send its issuer's certificate, …".
- "The certificate can sign other certificates: trusting it trusts every one it signs."
- "Revocation status unknown: no current revocation list from …". Nova still connects without a CRL.

Trusting the certificate accepts the listed warnings so Nova does not prompt about them again.

A server can have a separate certificate for each key type it supports. If Nova already trusts another certificate from
the same server, a note says so and names the certificate type used by this endpoint.

## CA-issued certificates

When a certificate authority (CA) issued the server's certificate, the prompt displays the certificate chain with one
row per certificate: **Server**, **Intermediate CA**, **Root CA**, or **Missing issuer**. Each row shows its status:
"Trusted", "Not trusted", "Held as an issuer", "Sent by the server", or "Not sent, not held".

Under "Choose the certificate to trust", select either the server's certificate or a CA in the chain. The details update
to match your selection so you can verify a CA's thumbprint before trusting it. A note below the chain explains the
scope of **Trust**:

- **Server certificate**: "Nova still asks about every other server" issued by that CA.
- **CA certificate**: "Nova then connects without asking to every server whose certificate" that CA or a subordinate CA
  issued. "A CA is trusted for good: choose Trust." **Trust for This Session** is disabled for CAs.

Trusting saves intermediate and root CAs along the chain as issuers. Issuer certificates only complete chains; Nova
never trusts a server solely because its CA is held as an issuer.

See [Part 6 §6.2](https://reference.opcfoundation.org/Core/Part6/v105/docs/6.2) for certificate chains.

### Missing issuer

If the chain requires a CA certificate that the server did not send and Nova does not hold, Nova displays "Nova cannot
trust this server yet" and disables the trust buttons.

1. Obtain the missing CA certificate from the server's administrator.
2. Click **Open Certificates…** to open the Certificates window on the **Trusted** tab.
3. Click **Import…**, select the CA file, and choose **Add as Issuer**. Repeat for any higher CAs in the chain.
4. Connect again.

## Certificate Problem

When a trusted server certificate has expired, is not yet valid, or does not name the host—or when the trusted CA its
chain rests on is expired or not yet valid—Nova opens **Certificate Problem**: "Nova trusts the certificate of X, but it
has a problem" (or "but it has problems"). Each issue appears on its own line.

- **Accept** connects and suppresses future prompts for that problem on this certificate (or, for a CA date problem, for
  all servers under that CA).
- **Cancel** (default) does not connect.

If a CA-issued server certificate is expired or not yet valid, trusting cannot override its validity dates. Nova shows
**Certificate Out of Date**: "Trusting the certificate cannot override its dates". Renew the server's certificate or
check this computer's clock.

## Revocation lists

When Nova holds a CA's revocation list, it checks certificates issued by that CA against it. Import `.crl` files using
**Import…** on the Certificates window's **Trusted** tab. Without a current CRL, Nova notes that revocation status is
unknown and still connects.

## Problems

- "Nova could not judge this certificate": Nova could not evaluate the chain yet. Click **Try Again**.
- See [Troubleshooting](Troubleshooting.md) and [The Certificates window](The-Certificates-window.md).
