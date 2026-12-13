# Contribution workflow

Ravenscroft Industries is an independent research initiative with incorporation
planned for 2027. Describe demonstrated results separately from proposed work.
Do not claim a legal entity, location, customer, partnership, certification, or
performance result without an appropriate source.

## A bounded change

1. State the problem and the observable result that would resolve it.
2. Branch from the current `main`: use `feature/`, `fix/`, or `research/` followed
   by a short lowercase name with hyphens.
3. Make one coherent change. Suggested commit types are `docs`, `feat`, `fix`,
   `test`, `chore`, and `research`; explain the purpose in plain language.
4. Review the complete diff for credentials, personal information, restricted
   material, and third-party rights. Use authorized or synthetic inputs.
5. Run checks proportionate to the change, then open a pull request.
6. Record checks actually run, their outcomes, and limitations. Verify that CI
   results correspond to the current source revision. Missing CI is not passing CI.
7. Resolve discussions and merge through the permitted provider workflow. Preserve
   enforced controls and document the recovery plan where applicable.

For a documentation change, lint and a diff review are usually sufficient. Test
security gates and substantive behavior changes against meaningful failure cases.

## Review and authority

`CODEOWNERS` identifies intended responsibility; the file alone does not enforce
approval. The currently identified human maintainer is `@ravenscroftzero`. AI or
bot actions under that account are not independent review. Record self-review
accurately in the single-maintainer phase. Require a second person's approval
when an eligible independent reviewer and effective provider rule are available.

Signed commits, branch restrictions, and required checks are account settings to
verify separately. A signature proves a relationship to a signing key subject to
its trust assumptions; it does not prove that the content is correct or safe.

## Information and rights

Keep observations, calculations, model estimates, and interpretations distinct.
Preserve input provenance, units, assumptions, versions, and limitations. Label
synthetic data and planning targets accurately.

Use private repositories by default. A public release requires review of the
current tree, history, artifacts, rights, and intended audience. Visibility
changes do not revoke prior grants or retrieve existing copies. Restricted
technical data needs a suitable classification and hosting decision before upload.

Preserve existing third-party notices. Contributing does not itself transfer
copyright to a future company. Review contributor authority and applicable terms
before accepting external material or assigning rights.

## Local checks

From the repository root:

```sh
python3 scripts/check_repo_policy.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

The first command checks tracked-file names and document hygiene. The second runs
synthetic gate tests. Neither command scans secrets, validates cloud account
settings, or proves that CI is operational.

Install a reviewed Gitleaks CLI for local scanning, then run `gitleaks git --staged
--redact --ignore-gitleaks-allow` before committing. For history review, use
`gitleaks git --redact --ignore-gitleaks-allow --log-opts="--all"` in a private
terminal. These scans do not revoke credentials and do not cover material absent
from the local clone. Optional hooks are a developer aid and can be bypassed;
server checks and review remain necessary.

After reviewing `.githooks/pre-commit` and installing the scanner, enable the
optional local hook with `git config --local core.hooksPath .githooks`. This is a
per-clone setting and is not enabled merely by committing the hook file. The hook
checks the current tracked worktree policy and scans staged changes for secrets.
