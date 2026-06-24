# Module 12: Architecture Patterns

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S5, S8, capstone** | Exam area: **All Domains** | Difficulty: *** | Study time: 4-6 hrs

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

## CloudAdhar 6-Pillar Lens
In class we map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it live (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `ULTRA-FAST-LEARN.md` - 15-minute cram bullets
- `FAST-LEARN.md` - 45-minute condensed essentials
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `PRACTICE-QUESTIONS.md` - exam-style questions + explanations
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Analytics & AI/ML](../11-Analytics/README.md)  |  [Main](../README.md)  |  [Next: Cost Optimization & FinOps ->](../13-Cost-Optimization/README.md)
