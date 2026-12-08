# Choose a secure endpoint

Choose which endpoint Nova connects to and see which certificate Nova presents to the server.

An endpoint defines a server URL, a security policy, a message security mode, and the user identities it accepts. See
[OPC UA in Nova](OPC-UA-in-Nova.md) and
[Part 4 §7.14](https://reference.opcfoundation.org/Core/Part4/v105/docs/7.14) for EndpointDescription.

## The endpoint list

On the server dialog's **Endpoint** tab, click **Get Endpoints**. **Endpoints** lists what the server offers with
columns for **Policy**, **Mode**, and **Identities**, plus **URL** if the server returns multiple endpoint URLs.
Endpoints that differ only by host and port appear once.

Endpoints are grouped into bands by the certificate Nova presents on them:

- **No Security**: "Nova shows the server no certificate, and nothing is signed or encrypted."
- One band per Nova certificate type, such as **RSA SHA-256**: "Nova shows the server its RSA SHA-256 certificate on
  these endpoints."
- **Unknown Policies**: "Nova does not know these security policies, nor which certificate they need." A summary line
  under the list counts them.

Within each band, endpoints keep the server's order. When you select a secured endpoint, a line under the list names the
certificate Nova will present: "Nova shows this server its RSA SHA-256 certificate."

![The endpoint list grouped by certificate: None selected, Recommended endpoint badged](images/add-server-endpoints.png)

## Choosing an endpoint

For a new server, Nova initially selects an endpoint with policy **None** and **Anonymous** identity if the server
offers one. That connection requires no certificate trust on either side, and messages are neither signed nor encrypted.

**Recommended** marks the endpoint the server rates most secure among the secured endpoints Nova supports. Choose it, or
the endpoint required by the server's administrator, for secured connections.

- Servers rank endpoints by SecurityLevel. An endpoint with SecurityLevel 0 is never recommended.
- When two endpoints tie on SecurityLevel, Nova prefers RSA policies over elliptic-curve policies, then the stronger
  policy, then SignAndEncrypt over Sign.
- Nova never recommends deprecated policies (Basic128Rsa15 or Basic256) if the server offers another secured policy.

In Edit Server, Get Endpoints selects the saved endpoint if the server still offers it.

## Security modes and policies

The message security modes are **None**, **Sign**, and **SignAndEncrypt**. "Security policy None requires mode None."

Nova supports every security policy Eclipse Milo supports:

- **None**.
- **RSA**: Basic128Rsa15 and Basic256 (deprecated by OPC UA), Aes128_Sha256_RsaOaep, Basic256Sha256, and
  Aes256_Sha256_RsaPss.
- **RSA with Diffie-Hellman**: RSA_DH_AesGcm and RSA_DH_ChaChaPoly.
- **Elliptic curve** (each with AesGcm and ChaChaPoly): ECC_nistP256, ECC_nistP384, ECC_brainpoolP256r1,
  ECC_brainpoolP384r1, ECC_curve25519, and ECC_curve448.

See [Part 7](https://reference.opcfoundation.org/Core/Part7/v105/docs/) for policy definitions.

## Nova's certificates

Nova creates seven application instance certificates on its first start:

- **RSA SHA-256** for all RSA policies, including RSA-DH.
- Six curve-specific certificates: **ECC NIST P-256**, **ECC NIST P-384**, **ECC brainpoolP256r1**,
  **ECC brainpoolP384r1**, **ECC Curve25519**, and **ECC Curve448**.

The server must trust whichever certificate matches the endpoint's security policy. See
[Get a server to trust Nova](Get-a-server-to-trust-Nova.md).

## Checking whether a connection is secured

The status bar shows a lock icon beside the security policy: closed for a secured policy and open for None. Hover the
connection summary for the endpoint URL, security mode, and Nova's certificate and SHA-1 thumbprint.

## When the server stops offering the endpoint

If a server no longer offers the saved endpoint's policy and mode, Nova stops connecting and shows **Security Not
Offered**: "X no longer offers \<policy\>", the policies and modes the server currently offers, and "Choose another
endpoint in Edit Server." Click **Edit Server…** to pick a new endpoint. Nova never switches security settings
automatically.

## Problems

See [Troubleshooting](Troubleshooting.md) for Connection Refused, Certificate Not Trusted, and Security Not Offered.
