# 13: Cost Optimization & FinOps - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S13**.

## Must-Know Bullets
- Cheapest reflexes: Spot (interruptible), Savings Plans/RIs (steady), right-size, lifecycle.
- S3 lifecycle to IA/Glacier + Intelligent-Tiering for unknown patterns.
- Single NAT (vs per-AZ) saves cost but reduces HA - know the trade-off.
- Serverless (Lambda/Fargate/DynamoDB on-demand) = pay-per-use, no idle.
- Cost Explorer = analyse/forecast; Budgets = alert; Trusted Advisor = checks.
- Savings Plans (compute) more flexible than standard RIs.
- Delete idle: unattached EBS, old snapshots, idle load balancers, unused EIPs.
- Tagging + cost allocation tags = chargeback/showback.

## Cost levers
| Lever | Saving |
|---|---|
| Spot | up to 90% |
| Savings Plans/RIs | up to 72% |
| S3 lifecycle/Glacier | Large for cold data |
| Right-size (Compute Optimizer) | 10-40% |

## One-Line Decision Guide
```
Reduce cost?
+- Interruptible workload        -> Spot
+- Steady 24x7 compute            -> Savings Plans / Reserved
+- Cold/archival data             -> S3 lifecycle -> Glacier
+- Unknown access pattern         -> S3 Intelligent-Tiering
+- Over-provisioned instances     -> Compute Optimizer right-sizing
+- Need alerts on spend           -> AWS Budgets
```
