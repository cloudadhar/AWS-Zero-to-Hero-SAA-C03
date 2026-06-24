# 09: Monitoring & Observability - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S13**.

## Goal
Wire metrics, an alarm, an audit trail and a config rule.

## Steps
1. Create a CloudWatch alarm on EC2 CPU > 70% -> SNS email.
2. Open CloudTrail Event history and find a recent API call.
3. Enable an AWS Config rule: s3-bucket-public-read-prohibited.
4. Install the CloudWatch agent and ship an app log.
5. Build a simple dashboard with CPU + request count.

## Cleanup (avoid charges)
Delete the alarm, dashboard, and Config rule.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
