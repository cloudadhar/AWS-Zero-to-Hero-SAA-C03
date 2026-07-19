# Project 1 - Secure 2-Tier VPC

> AWS Zero to Hero portfolio challenge by Gangadhar Ure (CloudAdhar) x TrainWithShubham

## Brief
A production-style network: public ALB -> private EC2 (ASG) -> private RDS Multi-AZ.

## Requirements
- [ ] VPC with public + private subnets across 2 AZs
- [ ] ALB in public subnets, EC2 ASG in private
- [ ] RDS MySQL Multi-AZ in private DB subnets
- [ ] SGs least-privilege; NAT for outbound patching
- [ ] S3 Gateway Endpoint for private artifact access

## Deliverables
- [ ] Architecture diagram (draw.io / Mermaid)
- [ ] Infrastructure code or a design-decision record; no console walkthrough required
- [ ] Screenshots of working app
- [ ] 6-Pillar trade-off notes

## Submission

Follow the repository [submission guide](../../SUBMISSION_GUIDE.md). Share the outcome, evidence, decisions, and cleanup confirmation rather than a click-by-click tutorial.

## 6-Pillar self-review
Operational Excellence | Security | Reliability | Performance | Cost | Sustainability
