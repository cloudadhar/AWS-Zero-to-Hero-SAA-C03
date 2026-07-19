# Repository Governance

This public learning repository uses owner-controlled pull request review.

## Merge policy

- Changes to the default branch must arrive through a pull request.
- Every pull request requires at least one approval.
- Every changed file requires approval from the code owner, `@cloudadhar`.
- New commits dismiss earlier approvals.
- The latest reviewable push must be approved by someone other than its author.
- All review conversations must be resolved.
- Force pushes and deletion of the default branch are blocked.
- Squash merge is the allowed merge method.
- Automated learner scores remain proposals until maintainer approval.

The ownership policy is defined in [`.github/CODEOWNERS`](.github/CODEOWNERS). The importable GitHub ruleset is stored in [`.github/rulesets/protect-main.json`](.github/rulesets/protect-main.json).

## Important limitation

A `CODEOWNERS` file requests the owner review, but enforcement comes from the active GitHub ruleset. Both must remain enabled on the default branch.
