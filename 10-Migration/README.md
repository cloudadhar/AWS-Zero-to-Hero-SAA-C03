# Module 10: Migration, Transfer & Hybrid

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S9** | Exam area: **Domain 2/4** | Difficulty: ** | Study time: 3-4 hrs

## Overview
DR strategies (RTO/RPO), AWS Backup, Snow family, DataSync, DMS, Storage Gateway and hybrid connectivity.

**Exam weight signal:** Medium

## Key Services
- **AWS Backup** - Centralised backup across services.
- **Snow Family** - Snowcone/Snowball/Snowmobile for offline bulk transfer.
- **DataSync** - Online data transfer to AWS at scale.
- **DMS** - Database Migration Service (homogeneous/heterogeneous).
- **Storage Gateway** - Hybrid file/volume/tape gateway.
- **Direct Connect / VPN** - Private / encrypted hybrid links.

### DR strategies
| Strategy | RTO/RPO | Cost |
|---|---|---|
| Backup & Restore | Hours | $ |
| Pilot Light | 10s of min | $$ |
| Warm Standby | Minutes | $$$ |
| Multi-Site Active-Active | Near-zero | $$$$ |

### Transfer choice
| Need | Service |
|---|---|
| Offline PB | Snowball |
| Online ongoing | DataSync |
| Database | DMS (+ SCT) |

## Exam Decision Tree
```
Move/protect data?
+- Cheapest DR, slow recovery        -> Backup & Restore
+- Fast DR, low cost                  -> Pilot Light
+- Very fast DR                       -> Warm Standby / Multi-Site
+- Huge one-time offline transfer     -> Snow Family
+- Continuous online transfer         -> DataSync
+- Migrate a database                 -> DMS (+ SCT if engine differs)
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Cheapest DR, hours RTO OK | Backup & Restore |
| Near-zero downtime DR | Multi-Site active-active |
| Ship 80 TB with poor bandwidth | Snowball |
| Migrate Oracle -> Aurora | DMS + Schema Conversion Tool |
| On-prem NFS to S3 nightly | DataSync |
| Consistent 10 Gbps to AWS | Direct Connect |

## Key Points to Remember
- Know the 4 DR strategies and their RTO/RPO/cost order.
- RTO vs RPO - time-to-recover vs data-loss window.
- Snowball offline vs DataSync online vs DMS for databases.
- Direct Connect for consistent private bandwidth; VPN as backup.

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
[<- Previous: Monitoring & Observability](../09-Monitoring/README.md)  |  [Main](../README.md)  |  [Next: Analytics & AI/ML ->](../11-Analytics/README.md)
