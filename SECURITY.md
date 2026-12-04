# Security Policy

## Scope

`research-agent-skills` provides prompt specifications, schemas, and local validation/plotting scripts executed in an agent workspace or local Python environment.

## Reporting a Vulnerability or Sensitive Data Leak

If you discover a security vulnerability in any bundled script or an accidental leak of credentials, personal identifiers, or restricted artifacts:

1. **Do not open a public issue** with exploit payloads or leaked secrets.
2. Report the finding privately via email to **phihungktsx@gmail.com** with:
   - Affected file path and line range
   - Minimal reproduction steps or verification output
   - Suggested remediation (if available)

## Automated Safeguards

- `tools/privacy_gate.py` scans both the working tree and `git log -p` for secret token patterns, private keys, personal paths, non-English artifacts, and forbidden binary/office files.
- Scripts under `tools/` use only the Python 3 standard library and avoid shell execution of untrusted strings.
- Do not commit generated artifacts, credentials, or external datasets containing sensitive information.
