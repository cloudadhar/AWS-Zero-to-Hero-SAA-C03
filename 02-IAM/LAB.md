# Challenge 02: Temporary Access and Organization Guardrails

## Objective

Prove that an EC2 workload can read from Amazon S3 without long-term access keys, and demonstrate a multi-account guardrail.

## Use

- IAM role, trust policy, and permission policy
- AWS STS temporary credentials
- EC2 instance profile
- Private Amazon S3 bucket
- AWS Organizations, an OU, and an SCP
- IAM Access Analyzer

## Constraints

- The workload must not contain stored AWS credentials.
- S3 access must follow least privilege and must not allow uploads.
- The SCP must demonstrate an explicit deny without affecting a production account.
- All organization and account identifiers must be masked.

## Proof of completion

- Sanitized assumed-role identity evidence
- Successful S3 read and denied write evidence
- Trust-policy versus permission-policy explanation
- Before-and-after SCP result
- Access Analyzer findings summary

## Cleanup targets

Remove temporary compute and test data. Retain reusable roles or organization controls only when they are intentionally required.
