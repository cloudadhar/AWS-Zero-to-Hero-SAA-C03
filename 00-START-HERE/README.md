# Start Here — AWS Zero to Hero SAA-C03

**Gangadhar Ure (CloudAdhar) x TrainWithShubham**

## Before you begin

1. Create or choose a sandbox AWS account.
2. Protect the root user with MFA and do not use it for daily work.
3. Create an AWS Budget alert and review the Billing dashboard.
4. Install AWS CLI v2, Git, and a code editor.
5. Create a GitHub account and fork this repository.
6. Read the [submission and sanitization guide](../SUBMISSION_GUIDE.md).

## Learning loop

1. **Understand:** Read the module notes and connect the topic to an SAA-C03 domain.
2. **Build:** Complete the hands-on lab in your own account.
3. **Validate:** Test the expected success and failure paths.
4. **Clean up:** Delete billable resources as soon as the lab is complete.
5. **Document:** Save a diagram, sanitized evidence, decisions, and lessons learned.
6. **Share:** Post your work using `#CloudAdhar`, `#TrainWithShubham`, and `#AWSSAAC03`, then open a pull request if you want review.

## Safety checklist

- Run `aws sts get-caller-identity` before CLI work.
- Never share credentials, tokens, private keys, account IDs, Organization IDs, Identity Center portal URLs, billing data, or MFA details.
- Mask resource identifiers in screenshots when they can identify your account or organization.
- Use IAM roles and temporary credentials instead of long-term access keys.
- Check the cleanup section before you create any resource that has an hourly charge.

## Readiness rule

Book the certification exam only when you score at least **80% on two consecutive timed mocks** and can explain every incorrect answer.

Next: [AWS Fundamentals](../01-AWS-Fundamentals/README.md)
