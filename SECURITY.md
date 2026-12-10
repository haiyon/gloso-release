# Security Policy

## Reporting a Vulnerability

If you discover a security issue in **Gloso**, please do **not** open a public GitHub Issue before coordination.

Instead, report it privately via GitHub's **Private Vulnerability Reporting** (**Security → Advisories → Report a vulnerability**) on this repository, including:

- Gloso version and build number (for example, `1.0.0`)
- macOS version and Mac chip type (Apple Silicon or Intel)
- Steps to reproduce and expected vs. actual impact

## Distribution Integrity

All direct-download installers are:

- Signed with an Apple Developer ID certificate and notarized by Apple
- Published alongside `.sha256` checksum files for download verification
- Delivered through signed in-app update feeds
