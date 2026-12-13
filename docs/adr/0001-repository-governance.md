# ADR 0001: Repository governance baseline

- Status: Proposed controls; implementation evidence is recorded separately
- Date: 2026-12-13
- Owner: @ravenscroftzero

## Context

Ravenscroft Industries organizes research and product-definition work before
planned incorporation in 2027. Repository content, account permissions, and
publication status need distinct controls and evidence.

## Decision

- Use `Ravenscroft Industries` consistently in prose and keep product identifiers
  distinct. State maturity and planned capabilities accurately.
- Keep development repositories private by default. Publish only reviewed material
  in the approved public introduction or profile area.
- Enroll and verify account recovery before enforcing multi-factor authentication
  at a wider group or organization boundary.
- Protect `main`, deny direct and force pushes where the plan supports those rules,
  and merge through a pull request with the intended current checks.
- Require accurate review records. Self-review is not independent approval.
- Check document hygiene and credential filenames, run a maintained secret scanner,
  and fail closed on an unsuccessful scan or detected findings.
- Preserve existing license grants and contributor rights; incorporation does not
  itself document transfer of pre-existing work.
- Keep credentials, customer data, and restricted technical data out of the
  repository unless a documented handling decision authorizes the material.

## Consequences

CI runs after upload, so it cannot undo an initial disclosure. Local hooks reduce
some mistakes but are optional developer controls. Provider plan, identity,
runner, and organization-policy limitations must be verified separately.

A required independent approval without an eligible second reviewer may block all
changes or provide misleading assurance. An author-controlled workflow can also
be modified by that author; review changes to policy and workflow files.

## Implementation evidence

Record repository URL, visibility, effective branch rules, reviewer coverage,
security-reporting readiness, commit and pull request, current pipeline results,
runner scope, and remaining manual steps. No control is marked implemented merely
because this ADR or a configuration file exists.

## Revisit

Review when a second maintainer joins, a subscription changes, a product is made
available, customer data is introduced, or incorporation and rights assignments
are completed.
