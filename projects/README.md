# Portfolio Projects

> CloudAdhar's edge: you finish the batch with real architecture on your GitHub.

| Project | When | Outcome |
|---|---|---|
| [Project 1 - Secure 2-Tier VPC](./project-1-secure-vpc/README.md) | S3-S6 | A production-style network: public ALB -> private EC2 (ASG) -> private RDS Multi-AZ. |
| [Project 2 - Highly Available Web App](./project-2-ha-web-app/README.md) | S6-S10 | S3 + CloudFront frontend with an ALB + ASG + RDS backend, fully encrypted. |
| [Project 3 - Multi-Region DR](./project-3-multi-region-dr/README.md) | S9-S11 | Aurora Global Database + Route 53 failover with an RTO under 5 minutes. |
| [Project 4 - Cost-Optimized Serverless Refactor](./project-4-cost-optimized/README.md) | S12-S13 | Re-engineer Project 2 to serverless and cut cost by >= 40%. |
| [Capstone - Event-Driven Data + AI Pipeline](./capstone-event-driven-ai/README.md) | S12-S13 | S3 -> EventBridge/SNS/SQS -> Lambda -> DynamoDB + an AI API (Rekognition/Comprehend), with Athena/QuickSight analytics. |

Each project ships with a diagram, a README (steps + IaC), screenshots and a 6-Pillar trade-off note - exactly what interviewers want to see.
