# Module 13: Cost Optimization & FinOps

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S13** | Exam area: **Domain 4 - Cost (20%)** | Difficulty: ** | Study time: 3-4 hrs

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
[<- Previous: Architecture Patterns](../12-Architecture-Patterns/README.md)  |  [Main](../README.md)  |  [Next: Practice & Exam Prep ->](../14-Practice/README.md)
