# Curriculum Session Map

> **Created and maintained by Gangadhar Ure (CloudAdhar)**
> Topic order for the AWS Zero to Hero SAA-C03 learning path. Calendar dates are intentionally omitted so learners can follow the guided sequence or work self-paced.

## Completed foundation blocks

| Block | Topics | Quiz |
|---|---|---|
| Cloud foundations | Cloud concepts, service models, global infrastructure, Shared Responsibility, account safety, billing, budgets, and Well-Architected pillars | [Foundations quiz](../01-AWS-Fundamentals/PRACTICE-QUESTIONS.md) |
| IAM fundamentals | Users, groups, policies, JSON policy syntax, least privilege, and permission boundaries | [Combined IAM quiz](../02-IAM/PRACTICE-QUESTIONS.md) |
| IAM roles and STS | Trust policies, permission policies, `AssumeRole`, instance profiles, temporary credentials, and least-privilege EC2-to-S3 access | [Combined IAM quiz](../02-IAM/PRACTICE-QUESTIONS.md) |
| Multi-account governance | Organizations, OUs, SCPs, Identity Center, cross-account access, STS sessions, and consolidated billing | [Combined IAM quiz](../02-IAM/PRACTICE-QUESTIONS.md) |
| VPC Parts 1 and 2 - merged | CIDR, subnets, routing, IPv4/IPv6, IGW, NAT, Security Groups, NACLs, endpoints, peering, Transit Gateway, Flow Logs, and a two-AZ lab | No standalone quiz |

## Remaining curriculum sequence

| # | Theme | Key coverage | Milestone |
|---|---|---|---|
| 1 | EC2 fundamentals | Instance families, AMIs, Image Builder, key pairs, User Data, IMDSv2, and pricing options | Launch an IMDSv2-only web instance |
| 2 | EC2 storage | EBS types, snapshots, encryption, Multi-Attach, Fast Snapshot Restore, instance store, and placement groups | Restore and validate an EBS snapshot |
| 3 | Auto Scaling | Launch templates, scaling policies, lifecycle hooks, warm pools, health checks, and mixed instances | ASG with target tracking |
| 4 | Elastic Load Balancing | ALB, NLB, GWLB, routing rules, sticky sessions, cross-zone behaviour, draining, and health checks | Path-based routing and mini-mock |
| 5 | S3 foundations | Buckets, storage classes, lifecycle, Object Lock, Transfer Acceleration, multipart upload, and cost | Lifecycle-enabled versioned bucket |
| 6 | S3 security and shared storage | Bucket policies, Block Public Access, pre-signed URLs, encryption, replication, EFS, and FSx | Highly available encrypted web project |
| 7 | RDS and Aurora | Multi-AZ, read replicas, backups, PITR, snapshots, Aurora architecture, Global Database, and RDS Proxy | Failover and read-scaling lab |
| 8 | DynamoDB and caching | Keys, indexes, capacity, Streams, TTL, Global Tables, transactions, DAX, and ElastiCache engines (Valkey, Redis OSS, Memcached) | E-commerce access-pattern model |
| 9 | Route 53 | Hosted zones, record types, routing policies, health checks, DNSSEC, and private DNS | Weighted and failover routing lab |
| 10 | Edge delivery and protection | CloudFront, OAC, signed URLs/cookies, edge compute, Global Accelerator, and WAF | Private origin and edge-security lab |
| 11 | Hybrid networking | VPN, Direct Connect, VIFs, Direct Connect Gateway, Transit Gateway, peering, and PrivateLink | Hybrid architecture decision guide |
| 12 | Disaster recovery and backup | RTO/RPO, DR strategies, AWS Backup, Vault Lock, Elastic Disaster Recovery, and global data services | Multi-Region DR runbook |
| 13 | Messaging and streaming | SQS, SNS, EventBridge, Kinesis, DLQs, fanout, filtering, Pipes, shards, and enhanced fan-out | Event-driven fanout lab |
| 14 | Serverless applications | Lambda, API Gateway, authorizers, Step Functions, error handling, concurrency, and App Runner | Serverless image pipeline |
| 15 | Containers | ECS, EKS, Fargate, ECR, capacity providers, IRSA, lifecycle policies, and platform selection | Deploy a container from ECR |
| 16 | Security services | KMS, Secrets Manager, Parameter Store, ACM, WAF, Shield, GuardDuty, Macie, and Inspector | Security service decision table and mini-mock |
| 17 | Observability and audit | CloudWatch, Logs Insights, alarms, Synthetics, CloudTrail, Config, X-Ray, ServiceLens, and OpenTelemetry | Monitoring and audit evidence |
| 18 | Cost and architecture review | Cost Explorer, Budgets, CUR, Savings Plans, Spot, Trusted Advisor, Compute Optimizer, Storage Lens, and Well-Architected | Cost-refactor project and full mock |

Return to the [curriculum tracks](../README.md#curriculum-tracks).
