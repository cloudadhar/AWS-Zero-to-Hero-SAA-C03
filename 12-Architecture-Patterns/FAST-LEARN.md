# 12: Architecture Patterns - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
Reference architectures: 3-tier, serverless, microservices, event-driven and multi-Region - how the services combine on the exam.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Unpredictable traffic, min ops | Serverless API stack |
| Classic HA web app | ALB + ASG + RDS Multi-AZ |
| Spiky async processing | SQS + Lambda workers |
| Global users + regional DR | Route 53 + Aurora Global |
| Static SPA + API | S3/CloudFront + API GW/Lambda |

## Remember
- Memorise the 3-tier and serverless reference stacks - they map to most scenarios.
- Decouple to scale + survive failure (SQS/SNS).
- Stateless tiers scale horizontally; externalise session state.
- Multi-Region = Route 53 + replicated data.
