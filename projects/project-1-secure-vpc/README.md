# Project 1 - Secure 2-Tier VPC

> CloudAdhar portfolio build - target window: **S3-S6**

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
- [ ] Terraform or console steps in README
- [ ] Screenshots of working app
- [ ] 6-Pillar trade-off notes

## How to submit
1. Push code + README + diagram to your GitHub repo.
2. Add the repo link here and in `mock-tests/score-log.md`.
3. Demo it in the next live session.

## 6-Pillar self-review
Operational Excellence | Security | Reliability | Performance | Cost | Sustainability
