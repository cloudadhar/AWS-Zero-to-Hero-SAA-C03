# 12: Architecture Patterns - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S5, S8, capstone**.

## Must-Know Bullets
- 3-tier HA: public ALB -> private EC2 (ASG) -> private RDS Multi-AZ.
- Serverless web: CloudFront+S3 (frontend) + API GW + Lambda + DynamoDB.
- Decouple tiers with SQS/SNS for resilience + independent scaling.
- Static + dynamic split: S3/CloudFront for static, API GW/Lambda for dynamic.
- Multi-Region: Route 53 (latency/failover) + data replication.
- Cache layers: CloudFront (edge), ElastiCache/DAX (data).
- Stateless app tier -> easy horizontal scaling (sessions in DynamoDB/Redis).
- Idempotency + retries + DLQ = resilient event processing.

## Pattern -> services
| Pattern | Core services |
|---|---|
| HA web app | ALB, ASG, RDS Multi-AZ |
| Serverless API | API GW, Lambda, DynamoDB |
| Event pipeline | S3, SNS/SQS, Lambda |
| Global app | Route 53, CloudFront, Aurora Global |

## One-Line Decision Guide
```
Designing for...?
+- Lowest ops, variable traffic   -> Serverless (API GW + Lambda + DynamoDB)
+- Lift-and-shift web app          -> 3-tier ALB + ASG + RDS
+- Loose coupling + bursts          -> Event-driven (SQS/SNS/EventBridge)
+- Global low latency + DR          -> Multi-Region + Route 53
```
