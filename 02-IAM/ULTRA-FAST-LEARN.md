# 02: Identity & Access Management - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S1-S2**.

## Must-Know Bullets
- Prefer ROLES over access keys - especially for EC2/Lambda (no hard-coded keys).
- Policy evaluation: explicit DENY > explicit ALLOW > implicit deny.
- SCP sets the ceiling; it does NOT grant - you still need an IAM allow.
- STS AssumeRole = temporary creds; cross-account access uses roles + trust policy.
- MFA for privileged users; never use the root user day-to-day.
- Identity policy (on principal) vs Resource policy (on resource, e.g. S3 bucket).
- Permissions boundary = max permissions an identity can have (delegation guardrail).
- Access Analyzer finds resources shared outside your account/Org.

## Users vs Roles
|  | IAM User | IAM Role |
|---|---|---|
| Credentials | Long-term keys/password | Temporary (STS) |
| Best for | Humans | Workloads, cross-account, federation |
| Rotation | Manual | Automatic |

## One-Line Decision Guide
```
Granting access?
+- App on EC2/Lambda needs AWS access -> IAM Role (instance/exec role), NO keys
+- Another AWS account needs access    -> Role + trust policy (cross-account)
+- Corporate users (AD/Okta)           -> Federation via IAM Identity Center / SAML
+- Restrict ALL accounts in an OU      -> Service Control Policy (SCP)
+- Mobile/web app users                -> Cognito identity pools
```
