# Learner Submission Guide

Use this process to share your AWS Zero to Hero challenge work safely.

## What to submit

- A short summary in your own words
- An architecture diagram
- Sanitized console or CLI evidence
- Infrastructure code or selected sanitized commands that prove your solution
- Expected results, troubleshooting notes, and cleanup confirmation
- One design trade-off connected to security, reliability, performance, or cost

Explain what you built and why. Do not turn the submission into a console click-by-click or copy-paste implementation tutorial.

## Recommended folder in your fork

```text
submissions/
  challenge-id/
    README.md
    diagrams/
    code/
    screenshots/
```

## Sanitize before you commit

Do not upload:

- AWS account IDs, Organization IDs, Identity Center portal URLs, or complete assumed-role ARNs
- Access keys, secret keys, session tokens, passwords, private keys, MFA seeds, or QR codes
- Billing details, payment information, personal email addresses, or phone numbers
- `.env`, `credentials`, Terraform state, downloaded key pairs, or unredacted CLI output

Use placeholders such as `<ACCOUNT_ID>`, `<ROLE_ARN>`, `<BUCKET_NAME>`, and `<REGION>` in public examples.

## Pull request process

1. Fork the repository and create a branch for one challenge submission.
2. Add only original notes and sanitized evidence.
3. Confirm every lab cleanup step is complete.
4. Review the [content policy](CONTENT-POLICY.md) and [Code of Conduct](CODE_OF_CONDUCT.md).
5. Open a focused pull request with the week, topic, what you built, and what you learned.

Submissions containing credentials, personal data, copyrighted course material, or real exam content will not be accepted.

## Reviewed learner score

Maintainers or mentors may score an accepted challenge submission using this rubric:

| Category | Points |
|---|---:|
| Documentation | 25 |
| Architecture | 20 |
| Validation evidence | 20 |
| Security and sanitization | 15 |
| Cleanup | 10 |
| Reflection | 10 |
| **Total** | **100** |

Scores are added only after review. Overall rank uses the average reviewed score, with completed challenges and best individual score used as tie-breakers. Repository contributions are recognized separately.

See the [leaderboard rules](leaderboard/README.md).
