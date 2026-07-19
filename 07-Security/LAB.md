# Challenge 07: Layered AWS Security Controls

## Objective

Protect data, secrets, and an internet-facing workload with appropriate AWS security services and explain what each control detects or prevents.

## Use

- AWS KMS
- Amazon S3 encryption
- AWS Secrets Manager or Systems Manager Parameter Store
- AWS WAF
- Amazon GuardDuty
- AWS Security Hub, Amazon Inspector, or Amazon Macie

## Constraints

- Secrets must not appear in code, screenshots, or repository history.
- Key and resource policies must follow least privilege.
- WAF protection must address a defined web threat.
- Findings must be interpreted, not merely enabled.

## Proof of completion

- Encrypted-data and secret-access evidence
- Sanitized key-policy or access-decision explanation
- WAF rule and test result
- Security finding classification and recommended response
- Comparison of preventive and detective controls

## Cleanup targets

Disable challenge-only paid security services, remove test secrets and protected resources, and schedule deletion of challenge-only KMS keys when appropriate.
