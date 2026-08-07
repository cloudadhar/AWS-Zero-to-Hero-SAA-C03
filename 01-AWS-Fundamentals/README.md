# Module 01: AWS Fundamentals

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Foundation and identity** | Exam area: **Foundational** | Difficulty: * | Study time: 3-4 hrs

## Overview
Cloud computing models, the AWS global infrastructure, the Well-Architected 6 Pillars, the Free Tier, billing and the SAA-C03 exam blueprint. The mental model the whole exam sits on.

**Exam weight signal:** Foundation

## Key Services
- **Region** - Geographic area with multiple isolated data centres (AZs).
- **Availability Zone (AZ)** - One or more discrete data centres; design across >=2 AZs.
- **Edge Location** - CloudFront PoP for low-latency content delivery.
- **Well-Architected Framework** - 6 Pillars: OpEx, Security, Reliability, Performance, Cost, Sustainability.
- **AWS Free Tier** - New customers can choose a Free or Paid plan, receive up to $200 USD in credits, and use eligible free offers. The Free plan lasts up to six months or until credits are exhausted. Pre-15 July 2025 accounts remain under the legacy program.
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

## Exam Decision Tree
```
Where does this exam question live?
+- Mentions IAM/KMS/encryption/least-privilege -> Domain 1 Secure (30%)
+- Mentions Multi-AZ/DR/backup/decouple        -> Domain 2 Resilient (26%)
+- Mentions latency/throughput/scaling/cache   -> Domain 3 Performance (24%)
+- Mentions cheapest/right-size/lifecycle      -> Domain 4 Cost (20%)
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Need 99.99% availability | Spread across >=2 (often 3) Availability Zones |
| Lowest latency to global users | CloudFront edge locations + Route 53 |
| Controlled-cost place to learn | A sandbox account with the appropriate account plan, a budget, and prompt cleanup |
| Who patches the EC2 OS? | You do (security IN the cloud) |
| Who operates RDS infrastructure? | AWS manages the service infrastructure; you choose engine versions, maintenance settings, and when permitted, patch timing |

## Key Points to Remember
- Always design across multiple AZs - single-AZ is the wrong answer for HA.
- Memorise the 6 Pillars; every scenario maps to one or more.
- Know the Shared Responsibility split cold - it shows up everywhere.
- Free Tier is not a blanket promise that labs cost nothing. Confirm plan access, credit eligibility, usage limits, and Regional pricing before building.

## Learning Outcomes
- Explain Regions, Availability Zones, edge locations, and why failure boundaries matter.
- Separate AWS responsibilities from customer responsibilities for EC2 and managed services.
- Review a workload against all six Well-Architected pillars.
- Set a budget, inspect service pricing, and clean up resources after a lab.

## Real-World Architecture Walkthrough
A learner sandbox starts in one Region, uses two Availability Zones for resilient workloads, and keeps public entry points separate from private application resources. IAM controls access, CloudWatch provides visibility, and AWS Budgets warns about unexpected spend. Evaluate every later design against this baseline before selecting services.

## Official AWS Resources
- [AWS global infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/)
- [AWS Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-01---aws-fundamentals)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `PRACTICE-QUESTIONS.md` - exam-style questions + explanations
- `LAB.md` - the hands-on lab for this module

---
[Main](../README.md)  |  [Next: Identity & Access Management ->](../02-IAM/README.md)
