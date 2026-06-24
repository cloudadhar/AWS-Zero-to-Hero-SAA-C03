# 01: AWS Fundamentals - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
Cloud computing models, the AWS global infrastructure, the Well-Architected 6 Pillars, the Free Tier, billing and the SAA-C03 exam blueprint. The mental model the whole exam sits on.

## Services at a glance
- **Region** - Geographic area with multiple isolated data centres (AZs).
- **Availability Zone (AZ)** - One or more discrete data centres; design across >=2 AZs.
- **Edge Location** - CloudFront PoP for low-latency content delivery.
- **Well-Architected Framework** - 6 Pillars: OpEx, Security, Reliability, Performance, Cost, Sustainability.
- **Free Tier** - 12-month, always-free and trial offers to learn at near-zero cost.
- **AWS Health / Service Quotas** - Account-level limits and service status.

### Cloud models
| Model | You manage | AWS example |
|---|---|---|
| IaaS | OS, app, data | EC2, VPC, EBS |
| PaaS | App, data | Elastic Beanstalk, RDS |
| SaaS | Just use it | WorkMail, Chime |

### Well-Architected 6 Pillars
| Pillar | Core idea |
|---|---|
| Operational Excellence | Run & monitor, automate, improve |
| Security | Least privilege, encryption, MFA |
| Reliability | Recover from failure, Multi-AZ, backups |
| Performance Efficiency | Right-size, scale, cache, edge |
| Cost Optimization | Pay only for what you use |
| Sustainability | Minimise environmental impact |

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Need 99.99% availability | Spread across >=2 (often 3) Availability Zones |
| Lowest latency to global users | CloudFront edge locations + Route 53 |
| Cheapest place to learn | Free Tier in your own account |
| Who patches the EC2 OS? | You do (security IN the cloud) |
| Who patches RDS engine? | AWS does (managed service) |

## Remember
- Always design across multiple AZs - single-AZ is the wrong answer for HA.
- Memorise the 6 Pillars; every scenario maps to one or more.
- Know the Shared Responsibility split cold - it shows up everywhere.
- Free Tier is your lab - build everything you learn.
