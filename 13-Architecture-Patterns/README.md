# Module 13: Architecture Patterns

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Operate and optimize** | Exam area: **All Domains** | Difficulty: *** | Study time: 4-6 hrs

## Overview
Reference architectures: 3-tier, serverless, microservices, event-driven and multi-Region - how the services combine on the exam.

**Exam weight signal:** High

## Key Services
- **3-Tier Web** - ALB + ASG EC2 + RDS Multi-AZ across AZs.
- **Serverless Web** - CloudFront + S3 + API Gateway + Lambda + DynamoDB.
- **Event-Driven** - S3/EventBridge + SNS/SQS + Lambda.
- **Microservices** - ECS/EKS + ALB + service discovery.
- **Multi-Region** - Route 53 + replication + Aurora Global / DynamoDB Global.

### Pattern -> services
| Pattern | Core services |
|---|---|
| HA web app | ALB, ASG, RDS Multi-AZ |
| Serverless API | API GW, Lambda, DynamoDB |
| Event pipeline | S3, SNS/SQS, Lambda |
| Global app | Route 53, CloudFront, Aurora Global |

## Exam Decision Tree
```
Designing for...?
+- Lowest ops, variable traffic   -> Serverless (API GW + Lambda + DynamoDB)
+- Lift-and-shift web app          -> 3-tier ALB + ASG + RDS
+- Loose coupling + bursts          -> Event-driven (SQS/SNS/EventBridge)
+- Global low latency + DR          -> Multi-Region + Route 53
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Unpredictable traffic, min ops | Serverless API stack |
| Classic HA web app | ALB + ASG + RDS Multi-AZ |
| Spiky async processing | SQS + Lambda workers |
| Global users + regional DR | Route 53 + Aurora Global |
| Static SPA + API | S3/CloudFront + API GW/Lambda |

## Key Points to Remember
- Memorise the 3-tier and serverless reference stacks - they map to most scenarios.
- Decouple to scale + survive failure (SQS/SNS).
- Stateless tiers scale horizontally; externalise session state.
- Multi-Region = Route 53 + replicated data.

## Learning Outcomes
- Derive an architecture from business requirements, constraints, RTO, RPO, and traffic patterns.
- Explain service choices and trade-offs across all six Well-Architected pillars.
- Identify single points of failure, synchronous coupling, scaling limits, and costly data paths.
- Evolve a design from one Region to multi-AZ or multi-Region only when requirements justify it.

## Real-World Architecture Walkthrough
Start with a multi-AZ web architecture: Route 53, CloudFront, an Application Load Balancer, stateless compute, and a managed database. Add queues where spikes or downstream failure require buffering, caches where repeated reads dominate, and observability at every boundary. Multi-Region failover is the final step, after data replication behavior and recovery operations are understood and tested.

## Official AWS Resources
- [AWS Architecture Center](https://aws.amazon.com/architecture/)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
- [AWS Prescriptive Guidance](https://aws.amazon.com/prescriptive-guidance/)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-13---architecture-patterns)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Cost Optimization & FinOps](../12-Cost-Optimization/README.md)  |  [Main](../README.md)  |  [Next: Practice & Exam Prep ->](../14-Practice/README.md)
