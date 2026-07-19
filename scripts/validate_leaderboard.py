#!/usr/bin/env python3
"""Validate leaderboard data and reviewed score totals."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "leaderboard" / "data.json"
MAXIMUMS = {
    "documentation": 25,
    "architecture": 20,
    "validationEvidence": 20,
    "securitySanitization": 15,
    "cleanup": 10,
    "reflection": 10,
}


def fail(message: str) -> None:
    print(f"Leaderboard validation failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    learners = data.get("learners")
    contributors = data.get("contributors")
    if not isinstance(learners, list) or not isinstance(contributors, list):
        fail("learners and contributors must be arrays")

    seen_github = set()
    seen_evidence = set()
    for learner in learners:
        github = learner.get("github", "").strip()
        if not github or github in seen_github:
            fail(f"missing or duplicate learner GitHub username: {github!r}")
        seen_github.add(github)
        submissions = learner.get("submissions", [])
        if not isinstance(submissions, list):
            fail(f"submissions for {github} must be an array")

        seen_challenges = set()
        for submission in submissions:
            challenge = submission.get("challenge", "").strip()
            evidence = submission.get("evidenceUrl", "").strip()
            reviewer = submission.get("reviewedBy", "").strip()
            if not challenge or challenge in seen_challenges:
                fail(f"missing or duplicate challenge for {github}: {challenge!r}")
            seen_challenges.add(challenge)
            if not evidence.startswith("https://github.com/") or evidence in seen_evidence:
                fail(f"evidence URL for {github}/{challenge} must be a unique GitHub URL")
            seen_evidence.add(evidence)
            if not reviewer:
                fail(f"reviewedBy is required for {github}/{challenge}")

            scores = submission.get("scores", {})
            if set(scores) != set(MAXIMUMS):
                fail(f"score categories are incomplete for {github}/{challenge}")
            for category, maximum in MAXIMUMS.items():
                value = scores[category]
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= maximum:
                    fail(f"{category} for {github}/{challenge} must be between 0 and {maximum}")

    seen_contributors = set()
    for contributor in contributors:
        github = contributor.get("github", "").strip()
        if not github or github in seen_contributors:
            fail(f"missing or duplicate contributor GitHub username: {github!r}")
        seen_contributors.add(github)
        if not isinstance(contributor.get("contributions"), int) or contributor["contributions"] < 1:
            fail(f"contributions for {github} must be a positive integer")
        if not isinstance(contributor.get("areas", []), list):
            fail(f"areas for {github} must be an array")

    print(f"Leaderboard data is valid: {len(learners)} learners, {len(contributors)} contributors.")


if __name__ == "__main__":
    main()
