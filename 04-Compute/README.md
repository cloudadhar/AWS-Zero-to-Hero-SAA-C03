# Module 04: Compute (EC2, Lambda, Containers)

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Network and compute** | Exam area: **Domain 3 - High-Performing (24%)** | Difficulty: *** | Study time: 8-10 hrs

## Overview
EC2 families & pricing, EBS/instance store, Auto Scaling, ELB, Lambda & serverless, and containers (ECS/EKS/Fargate). The compute core.

**Exam weight signal:** High

## Key Services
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

## Exam Decision Tree
```
Need compute?
+- Run code on events, no servers     -> Lambda
+- Containers, no servers to manage    -> Fargate
+- Containers with Kubernetes API       -> EKS
+- Containers, AWS-native orchestration -> ECS
+- Just deploy my code                  -> Elastic Beanstalk
+- Full OS control / licensing          -> EC2
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Fault-tolerant batch, minimise cost | Spot Instances (+ ASG mixed instances) |
| Predictable Monday 9am spike | Scheduled scaling |
| Content-based HTTP routing | ALB with path/host rules |
| Millions req/s + static IP | NLB |
| Steady 24x7 for 3 years | Reserved Instances / Savings Plans |
| Run code only on S3 upload | Lambda (async invoke) |

## Key Points to Remember
- Spot for interruptible; Reserved/Savings for steady; On-Demand for spiky-short.
- Instance store is ephemeral - never the answer for durable data.
- ALB = L7 routing; NLB = L4 performance + static IP.
- Lambda hard limit is 15 minutes - long jobs need Fargate/Batch/Step Functions.

## Learning Outcomes
- Match EC2 instance families and purchase options to workload behavior.
- Build a self-healing fleet with launch templates, Auto Scaling, and load balancing.
- Choose between EC2, Lambda, ECS, EKS, Fargate, and Elastic Beanstalk.
- Separate stateless compute from durable storage and external session state.

## Real-World Architecture Walkthrough
A web tier runs in an Auto Scaling group across multiple Availability Zones behind an Application Load Balancer. Health checks replace failed instances, target tracking adjusts capacity, and session state lives outside the instances. Event-driven image processing moves to Lambda, while long-running container jobs use ECS on Fargate.

## Official AWS Resources
- [Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html)
- [Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)
- [Elastic Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/what-is-load-balancing.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-04---compute)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Networking (VPC, Route 53, CloudFront)](../03-Networking/README.md)  |  [Main](../README.md)  |  [Next: Storage (S3, EBS, EFS, FSx) ->](../05-Storage/README.md)
