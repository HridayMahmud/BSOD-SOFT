# Download & Update Security Design — Phase 0 Technical Review

**Status:** Proposal for CTO review; no updater implemented.

## 1. Release pipeline
1. Build from a protected, reviewed source revision.
2. Run tests and dependency/security checks.
3. Produce immutable versioned artifacts.
4. Sign installer/package using a trusted code-signing identity appropriate for chosen distribution channel.
5. Generate a release manifest containing product, version, channel, platform, file size, SHA-256 digest, signing identity/fingerprint, minimum updater version and publication timestamp.
6. Sign the manifest with a separate release-manifest signing key.
7. Upload artifacts to private or access-controlled storage.
8. Publish metadata only after validation and approval.

## 2. Download authorization
- Customer must be authenticated and entitled to the product/version.
- API issues short-lived, narrowly scoped download grant.
- Grant must be random, expire quickly, be bound to asset/user where practical, and be stored hashed server-side.
- Avoid predictable public installer URLs.
- Rate-limit grants and log abuse signals.
- Do not expose payment evidence or private support files through public storage paths.

## 3. Client verification
Before launching installer or applying update:
- Verify manifest signature using a trusted embedded public key.
- Verify expected product, channel, version and platform.
- Verify downloaded file size and SHA-256 digest against signed manifest.
- Verify Windows Authenticode signature and publisher identity where used.
- Reject expired/invalid manifest, untrusted signer, hash mismatch, unexpected downgrade or unsupported package.
- Show clear failure; never silently bypass verification.

A checksum alone only detects accidental corruption if the expected checksum is trusted. A signed manifest protects the integrity/authenticity of the metadata, while Authenticode verifies the Windows publisher signature.

## 4. Key separation
- Lease-signing key and release-manifest signing key should be separate.
- Code-signing certificate private key must be protected and access-limited.
- Do not store private signing material in source control, public web root or desktop app.
- Document rotation, backup, access approval and compromise response.

## 5. Update behavior
- Check updates over HTTPS.
- User-visible release notes and version information.
- Stage update, verify signature, then install using a trusted installer/update mechanism.
- Preserve user data and provide rollback/recovery strategy.
- Do not force update in a way that strands a user with an otherwise valid offline lease; define minimum-version security exceptions explicitly.
- Never execute downloaded content before verification.

## 6. Open decisions
MSIX vs signed EXE/MSI; update framework; signing certificate procurement/cost; timestamping; manifest format; release approval workflow; rollback and downgrade policy; offline update behavior.
