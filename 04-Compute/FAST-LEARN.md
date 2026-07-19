# 03: Compute (EC2, Lambda, Containers) - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
EC2 families & pricing, EBS/instance store, Auto Scaling, ELB, Lambda & serverless, and containers (ECS/EKS/Fargate). The compute core.

## Services at a glance
- **Amazon EC2** - Resizable virtual servers; families C/R/M/T/I/G/P/D.
- **EBS** - Persistent, AZ-locked block storage; snapshots to S3.
- **Auto Scaling Group** - Maintain min/desired/max; self-heal & scale.
- **Elastic Load Balancing** - ALB (L7), NLB (L4), GWLB (L3) traffic distribution.
- **AWS Lambda** - Serverless functions; max 15 min, 128MB-10GB.
- **ECS / EKS / Fargate** - Containers: AWS-native / Kubernetes / serverless.
- **Elastic Beanstalk** - PaaS - deploy code, AWS runs the infra.

### EC2 pricing models
| Model | Discount | Use case |
|---|---|---|
| On-Demand | 0% | Short, unpredictable |
| Reserved (1-3 yr) | up to 72% | Steady state |
| Savings Plans | up to 66% | Flexible commit ($/hr) |
| Spot | up to 90% | Fault-tolerant, flexible |
| Dedicated Host | 0% | Compliance / BYOL |

### Load balancers
| LB | Layer | Pick when |
|---|---|---|
| ALB | 7 (HTTP) | Path/host routing, microservices, Lambda targets |
| NLB | 4 (TCP/UDP) | Static IP, ultra-low latency, millions req/s |
| GWLB | 3 | Third-party virtual appliances (firewalls/IDS) |

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Fault-tolerant batch, minimise cost | Spot Instances (+ ASG mixed instances) |
| Predictable Monday 9am spike | Scheduled scaling |
| Content-based HTTP routing | ALB with path/host rules |
| Millions req/s + static IP | NLB |
| Steady 24x7 for 3 years | Reserved Instances / Savings Plans |
| Run code only on S3 upload | Lambda (async invoke) |

## Remember
- Spot for interruptible; Reserved/Savings for steady; On-Demand for spiky-short.
- Instance store is ephemeral - never the answer for durable data.
- ALB = L7 routing; NLB = L4 performance + static IP.
- Lambda hard limit is 15 minutes - long jobs need Fargate/Batch/Step Functions.
