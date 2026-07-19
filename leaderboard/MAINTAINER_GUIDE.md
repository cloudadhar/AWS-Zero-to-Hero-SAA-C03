# Leaderboard Review Guide

Only maintainers or approved mentors add reviewed scores. GitHub Copilot may propose a score through the repository `learner-reviewer` custom agent, but the proposal is not official until a human reviewer confirms it.

## Review process

1. Confirm the learner submission follows [SUBMISSION_GUIDE.md](../SUBMISSION_GUIDE.md) and contains no sensitive data.
2. Score each rubric category against the submitted documentation and evidence.
   You may use the [Copilot-assisted review](COPILOT_REVIEW.md) as a first pass.
3. Explain deductions in the pull request review so the learner can improve.
4. Add the reviewed submission to `leaderboard/data.json` using `SCORECARD_TEMPLATE.json` as the field reference.
5. Run `python3 scripts/validate_leaderboard.py` before merging.

## Data shape

Each learner appears once and can contain multiple reviewed submissions:

```json
{
  "github": "learner-username",
  "displayName": "Learner Name",
  "submissions": [
    {
      "challenge": "week-01-cloud-foundations",
      "evidenceUrl": "https://github.com/learner/repository/pull/1",
      "reviewedBy": "mentor-username",
      "scores": {
        "documentation": 0,
        "architecture": 0,
        "validationEvidence": 0,
        "securitySanitization": 0,
        "cleanup": 0,
        "reflection": 0
      }
    }
  ]
}
```

Do not score popularity, follower count, speed, resource cost, or the amount of infrastructure created.

## Contributor recognition

The `contributors` list is for meaningful repository work such as merged documentation fixes, learner reviews, diagrams, accessibility improvements, or maintenance. It must not affect learner rankings.
