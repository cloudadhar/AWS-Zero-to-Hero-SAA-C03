# 07: Security & Encryption - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S2, S11**.

## Goal
Encrypt with KMS, store a rotating secret, and enable GuardDuty.

## Steps
1. Create a KMS key; enable SSE-KMS on an S3 bucket; upload an object.
2. Store a DB password in Secrets Manager and enable rotation.
3. Enable GuardDuty and review sample findings.
4. Attach AWS WAF to an ALB with the SQLi managed rule.
5. Turn on Security Hub and view the consolidated score.

## Cleanup (avoid charges)
Disable GuardDuty/Security Hub; schedule KMS key deletion (7-30d).

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
