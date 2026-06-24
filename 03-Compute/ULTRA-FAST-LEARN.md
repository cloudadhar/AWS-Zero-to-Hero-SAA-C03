# 03: Compute (EC2, Lambda, Containers) - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S4, S10, S11**.

## Must-Know Bullets
- EC2 families: C=Compute, R=RAM, M=general, T=burstable, I/D=storage, G/P=GPU.
- Pricing: On-Demand 0% | Reserved up to 72% | Savings Plans up to 66% | Spot up to 90%.
- Spot = up to 90% off, 2-min interruption warning; great for fault-tolerant batch.
- Instance store = ephemeral (lost on stop). EBS = persistent, AZ-locked.
- ALB = L7 path/host routing; NLB = L4 static IP + millions req/s; GWLB = appliances.
- Lambda limits: 15 min max, 10 GB mem, 10 GB /tmp, 1000 default concurrency.
- ASG scaling: Target Tracking, Step, Scheduled, Predictive.
- Fargate = serverless containers (no nodes to manage) for ECS or EKS.

## EC2 pricing models
| Model | Discount | Use case |
|---|---|---|
| On-Demand | 0% | Short, unpredictable |
| Reserved (1-3 yr) | up to 72% | Steady state |
| Savings Plans | up to 66% | Flexible commit ($/hr) |
| Spot | up to 90% | Fault-tolerant, flexible |
| Dedicated Host | 0% | Compliance / BYOL |

## One-Line Decision Guide
```
Need compute?
+- Run code on events, no servers     -> Lambda
+- Containers, no servers to manage    -> Fargate
+- Containers with Kubernetes API       -> EKS
+- Containers, AWS-native orchestration -> ECS
+- Just deploy my code                  -> Elastic Beanstalk
+- Full OS control / licensing          -> EC2
```
