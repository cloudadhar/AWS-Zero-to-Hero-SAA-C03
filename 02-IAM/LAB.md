# 02: Identity & Access Management - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S1-S2**.

## Goal
Give EC2 access to S3 with a role (no keys) and set an Org SCP guardrail.

## Steps
1. Create an IAM role with AmazonS3ReadOnlyAccess and EC2 as trusted entity.
2. Launch a t2.micro, attach the role, SSH in, run `aws s3 ls` (works, no keys).
3. In Organizations, create an OU and move a sandbox account in.
4. Attach an SCP that denies all actions in an unused Region; verify the deny.
5. Run IAM Access Analyzer and review any external findings.

## Cleanup (avoid charges)
Terminate the EC2 instance; keep the role for later modules.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
