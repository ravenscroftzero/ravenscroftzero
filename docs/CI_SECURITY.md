# CI security checks

## Intended workflow

`Repository baseline` runs on pull requests, pushes to `main`, and manual dispatch.
It uses a read-only GitHub token and disables credential persistence at checkout.
`repository_checks` validates the required documents, credential-file paths, text
encoding, line endings, and unresolved merge markers. It does not scan secrets.

`secret_scan` runs Gitleaks against the Git history available in the checkout.
Checkout uses full depth. `--log-opts="--all"` covers the locally available refs;
this does not establish coverage of deleted refs, external artifacts, Git LFS
objects, submodules, all forks, or unavailable remote history. A nonzero scanner
or container exit fails the job. The full-redaction option is enabled; scanner
output is still suppressed and no findings artifact is uploaded.

The scanner runs without container network access after image acquisition, with
the repository mounted read-only. No license-key-dependent third-party Action is
used. Local reproduction of findings belongs in an authorized private environment.
A completed scan without findings is not proof that no secret exists.

## Dependency record

- `actions/checkout` v4.2.2: `11bd71901bbe5b1630ceea73d27597364c9af683`, verified
  against the official repository's tag reference on 2026-12-13.
- Gitleaks 8.30.1 container: `sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f`,
  verified against the official GitHub container-package listing on 2026-12-13.
- `ubuntu-22.04` is a provider-managed runner label; its system tools and image can
  change. Record actual versions when investigating reproducibility.

Pins identify reviewed dependency versions, not an assurance that dependencies
are vulnerability-free. Updates require source, version, and behavior review.

## Activation and review

Verify Actions availability, the workflow's current-head run, job completion, and
actual branch/ruleset enforcement before declaring the control operational. Do
not require a check name before an eligible successful run establishes that name.
An author can modify repository-controlled workflows and scripts; review those
changes. This is not an independent organization-wide policy.

Repository scans happen after content is uploaded. Use local scanning before
commit as an additional aid. If a credential is found, revoke or rotate it at its
issuer and record remediation privately. Deleting a file does not revoke it.

## References

- https://docs.github.com/en/actions/reference/security/secure-use
- https://api.github.com/repos/actions/checkout/git/ref/tags/v4.2.2
- https://github.com/gitleaks/gitleaks/pkgs/container/gitleaks/versions?filters%5Bversion_type%5D=tagged
- https://github.com/gitleaks/gitleaks/tree/v8.30.1
