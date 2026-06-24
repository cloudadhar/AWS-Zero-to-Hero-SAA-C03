# 10: Migration, Transfer & Hybrid - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S9**.

## Goal
Design a Pilot Light DR and centralise backups.

## Steps
1. Create an AWS Backup plan covering EBS + RDS daily.
2. Replicate an AMI + RDS snapshot to a second Region.
3. Document RTO/RPO for Backup&Restore vs Pilot Light.
4. Set up Route 53 failover records to the DR Region.
5. Run a tabletop failover and record recovery steps.

## Cleanup (avoid charges)
Delete cross-Region snapshots/AMIs and the backup plan.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
