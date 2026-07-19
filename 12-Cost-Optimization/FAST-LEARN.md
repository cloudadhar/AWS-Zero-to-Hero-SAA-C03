# 13: Cost Optimization & FinOps - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
Pricing models, right-sizing, S3 lifecycle, Savings Plans, Cost Explorer, Budgets and the Well-Architected cost pillar.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Steady 3-year compute | Savings Plans / Reserved Instances |
| Archive cold logs | S3 lifecycle -> Glacier Deep Archive |
| Right-size over-provisioned EC2 | Compute Optimizer |
| Alert at 80% of budget | AWS Budgets |
| Cut dev costs nights/weekends | Instance Scheduler / stop idle |
| Unknown S3 access pattern | Intelligent-Tiering |

## Remember
- Match commitment to steadiness: Spot/On-Demand/Savings Plans/RIs.
- Lifecycle + Intelligent-Tiering are the S3 cost answers.
- Cost Explorer (analyse) vs Budgets (alert) vs Trusted Advisor (checks).
- Right-size + delete idle resources first - quick wins.
