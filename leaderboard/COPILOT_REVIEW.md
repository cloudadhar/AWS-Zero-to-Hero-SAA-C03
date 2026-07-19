# Copilot-Assisted Learner Review

The repository includes a GitHub Copilot custom agent at `.github/agents/learner-reviewer.agent.md`.

## Review model

```text
Learner pull request
        |
        v
Copilot learner-reviewer
  - checks evidence
  - checks sanitization
  - proposes six rubric scores
        |
        v
Maintainer or mentor approval
        |
        v
leaderboard/data.json
        |
        v
Top-five dashboard and full standings
```

The separation between proposal and approval protects learners from inconsistent or unsupported automated scoring.

## Reviewer prompt

Select the `learner-reviewer` agent for the repository and provide the learner pull request as context:

> Review this learner challenge submission against the repository rubric. Propose an evidence-based scorecard for maintainer approval. Do not modify leaderboard data.

The agent must return a category table, evidence-based feedback, required improvements, and a JSON scorecard. A maintainer confirms or adjusts the proposal before adding it to `leaderboard/data.json`.

## Publication rule

The interactive dashboard recalculates rankings from `leaderboard/data.json`. It displays the top five first and retains a searchable full standings table. The validation workflow rejects unsupported score shapes and missing reviewer metadata.
