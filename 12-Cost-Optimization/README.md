# Module 12: Cost Optimization & FinOps

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Operate and optimize** | Exam area: **Domain 4 - Cost (20%)** | Difficulty: ** | Study time: 3-4 hrs

## Overview
Pricing models, right-sizing, S3 lifecycle, Savings Plans, Cost Explorer, Budgets and the Well-Architected cost pillar.

**Exam weight signal:** High

## Key Services
- **Cost Explorer** - Visualise + forecast spend.
- **AWS Budgets** - Alerts on cost/usage thresholds.
- **Savings Plans / RIs** - Commit for up to 72% off compute.
- **Compute Optimizer** - Right-sizing recommendations.
- **S3 lifecycle / Intelligent-Tiering** - Tier cold data automatically.
- **Trusted Advisor** - Cost/security/perf best-practice checks.

### Cost levers
| Lever | Saving |
|---|---|
| Spot | up to 90% |
| Savings Plans/RIs | up to 72% |
| S3 lifecycle/Glacier | Large for cold data |
| Right-size (Compute Optimizer) | 10-40% |

## Exam Decision Tree
```
Reduce cost?
+- Interruptible workload        -> Spot
+- Steady 24x7 compute            -> Savings Plans / Reserved
+- Cold/archival data             -> S3 lifecycle -> Glacier
+- Unknown access pattern         -> S3 Intelligent-Tiering
+- Over-provisioned instances     -> Compute Optimizer right-sizing
+- Need alerts on spend           -> AWS Budgets
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Steady 3-year compute | Savings Plans / Reserved Instances |
| Archive cold logs | S3 lifecycle -> Glacier Deep Archive |
| Right-size over-provisioned EC2 | Compute Optimizer |
| Alert at 80% of budget | AWS Budgets |
| Cut dev costs nights/weekends | Instance Scheduler / stop idle |
| Unknown S3 access pattern | Intelligent-Tiering |

## Key Points to Remember
- Match commitment to steadiness: Spot/On-Demand/Savings Plans/RIs.
- Lifecycle + Intelligent-Tiering are the S3 cost answers.
- Cost Explorer (analyse) vs Budgets (alert) vs Trusted Advisor (checks).
- Right-size + delete idle resources first - quick wins.

## Learning Outcomes
- Read a workload's usage pattern before choosing pricing or commitment options.
- Use allocation tags, Cost Explorer, budgets, and forecasts to make spend visible.
- Optimize architecture through elasticity, managed services, lifecycle policies, and right-sizing.
- Treat cost as an ongoing engineering metric without weakening reliability or security requirements.

## Real-World Architecture Walkthrough
A team tags workloads by owner, environment, and product, then uses Cost Explorer to establish a baseline. Budgets provide early warnings, Compute Optimizer supports right-sizing reviews, and schedules remove idle non-production capacity. Commitments are considered only after usage is stable and understood; storage lifecycle policies handle predictable data aging.

## Official AWS Resources
- [Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html)
- [AWS Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html)
- [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-12---cost-optimization)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Monitoring & Observability](../11-Monitoring/README.md)  |  [Main](../README.md)  |  [Next: Architecture Patterns ->](../13-Architecture-Patterns/README.md)
