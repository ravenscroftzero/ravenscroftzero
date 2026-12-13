# Security policy

## Status

Ravenscroft Industries is an independent research initiative. This repository
contains research or product-definition work. This policy does not establish a
certification, support contract, bug bounty, or response-time commitment.

## Reporting

Use GitHub's **Security → Report a vulnerability** route if the repository has
private vulnerability reporting enabled. If that route is unavailable, use the
maintainer's public profile at https://github.com/ravenscroftzero to request an
authorized private route before sending sensitive details. The profile is not
itself a confidential channel. Authorized members of a private repository may
use an internal issue with redacted details appropriate for all repository members.

The maintainer has proposed `security@ravenscroft.industries`. Mail delivery and
the private intake process have not yet been verified; it is not represented here
as an operational reporting channel. Do not send sensitive material until a
private route is confirmed. Never place credentials, customer records, exploit
material, or restricted technical data in public issues or attachments.

Report affected revisions, observed behavior, impact, and a minimal authorized
reproduction with sensitive values removed. A report does not grant permission
to test third-party or production systems.

## Handling

The maintainer records scope, remediation, validation, and unresolved questions.
Revoke or rotate exposed credentials at their issuer. Deleting a file or changing
repository visibility does not retract existing copies or invalidate a credential.

Scanner findings may be sensitive. The workflow suppresses scanner output and
uploads no findings artifact. Reproduce findings only in an authorized private
environment. Review workflow and scanner changes before relying on their results.

## Controls requiring separate verification

Verify multi-factor authentication, effective branch restrictions, current CI,
review authority, repository visibility, and private reporting readiness in
GitHub. See [CI security checks](docs/CI_SECURITY.md). Documentation and configuration
files alone do not establish that these settings are active.
