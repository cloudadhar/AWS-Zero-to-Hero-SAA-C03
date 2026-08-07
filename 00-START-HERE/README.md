# Start Here — AWS Zero to Hero SAA-C03

**Created and maintained by Gangadhar Ure (CloudAdhar)**

## Before you begin

1. Create or choose a sandbox AWS account. New customers should compare the AWS **Free plan** and **Paid plan** before signing up; the Free plan has limited service access.
2. Protect the root user with MFA and do not use it for daily work.
3. Create an AWS Budget alert and review the Billing dashboard.
4. Install AWS CLI v2, Git, and a code editor.
5. Create a GitHub account and fork this repository.
6. Read the [submission and sanitization guide](../SUBMISSION_GUIDE.md).
7. Bookmark the [module-by-module official AWS resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md).

## Learning loop

1. **Understand:** Read the module notes and connect the topic to an SAA-C03 domain.
2. **Build:** Complete the hands-on lab in your own account.
3. **Validate:** Test the expected success and failure paths.
4. **Clean up:** Delete billable resources as soon as the lab is complete.
5. **Document:** Save a diagram, sanitized evidence, decisions, and lessons learned.
6. **Share:** Post your work using `#CloudAdhar` and `#AWSSAAC03`, then open a pull request if you want review.

For live video sessions and detailed learning with real-world scenarios and architecture discussions, contact [@cloudadhar on Instagram](https://www.instagram.com/cloudadhar/) and follow [CloudAdhar on YouTube](https://youtube.com/@cloudadhar).

## Safety checklist

- Run `aws sts get-caller-identity` before CLI work.
- Never share credentials, tokens, private keys, account IDs, Organization IDs, Identity Center portal URLs, billing data, or MFA details.
- Mask resource identifiers in screenshots when they can identify your account or organization.
- Use IAM roles and temporary credentials instead of long-term access keys.
- Check the cleanup section before you create any resource that has an hourly charge.
- Treat credits and free usage as limits, not as a guarantee that every lab is free. Check the [current AWS Free Tier](https://aws.amazon.com/free/) and service pricing first.

## Readiness rule

Book the certification exam only when you score at least **80% on two consecutive timed mocks** and can explain every incorrect answer.

Next: [AWS Fundamentals](../01-AWS-Fundamentals/README.md)
