# The Certificates window

Reference for each tab and command in Tools › Certificates….

Open the window from Tools › Certificates…, or by clicking **Open Certificates…** in a certificate prompt or notice.

The window has three tabs: **Nova's Certificates**, **Trusted**, and **Rejected**.

- **Nova's Certificates** lists columns **Certificate**, **Valid Until**, and **SHA-1 Thumbprint**.
- **Trusted** and **Rejected** list columns **Subject**, **Key**, **Valid Until**, and **SHA-1 Thumbprint**.

Badges mark temporary session trust ("This session") and certificate authorities ("CA"). A server can have one
certificate per key type, so the same server may appear in multiple rows distinguished by **Key**.

![The Trusted tab with one server certificate and no issuer certificates](images/certificates-trusted.png)

## Nova's Certificates

"Nova shows a server the certificate its endpoint's policy needs: RSA SHA-256 for the RSA policies, and each curve's
own for ECC."

Lists Nova's seven certificates, with the selected certificate's details below the table.

- **Export…**: saves the selected certificate as a DER or PEM file for a server administrator.
- **Regenerate**: generates a new certificate and key pair after confirmation.

See [Get a server to trust Nova](Get-a-server-to-trust-Nova.md).

## Trusted

- **Trusted Certificates**: "Nova accepts these, and every certificate a CA here issued." When empty: "Nova trusts no
  certificates yet."
- **Issuer Certificates**: "Used only to complete a chain; Nova trusts nothing for them alone. Trusting a server adds
  those it sent." When empty: "Nova has no issuer certificates."

Commands on this tab:

- **Details**: opens the selected certificate's details.
- **Remove**: confirms before removing trust: "Nova stops trusting it. A server that presents it is refused, until it is
  trusted again." For a CA: "Nova stops trusting it, and every certificate it issued. A server that presents one is
  refused, until it is trusted again."
- **Trust…** (on an issuer CA): promotes a CA from Issuer Certificates to Trusted Certificates after confirmation.
- **Import…**: imports a certificate or revocation list (`.der`, `.pem`, `.crt`, `.cer`, or `.crl`).
  - For a CA certificate, Nova asks "Trust X, or add it as an issuer?". **Trust**: "Nova accepts every certificate a
    trusted CA issued." **Add as Issuer**: "used only to complete a chain; Nova trusts nothing for an issuer alone."
  - For a revocation list, Nova reports "Added the revocation list of X, which revokes N certificates." and stores it
    with its issuing CA when Nova holds that CA.

## Rejected

"Nova refused these servers' certificates. It keeps the 128 it refused last." When empty: "Nova has refused no
certificates."

- **Details**: opens the selected certificate's details.
- **Trust**: trusts the certificate permanently without connecting (asks for confirmation on a CA).
- **Add as Issuer** (CA certificates only): adds the CA to Issuer Certificates.
- **Delete**: removes the certificate from the Rejected list.

## Details

Shows Subject, Issuer (or "Self-signed"), Valid from, Valid until, Application URI, DNS names, IP addresses, Key,
Signature, SHA-1 thumbprint, SHA-256 thumbprint, and Revocation (when Nova cannot determine revocation status).
**Copy Thumbprint** copies the SHA-1 thumbprint.

## Certificate files

Nova stores certificates under `pki/` in its data folder. See [Where Nova keeps its data](Where-Nova-keeps-its-data.md).
