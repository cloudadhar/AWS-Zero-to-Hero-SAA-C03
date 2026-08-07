# Module 07: Migration, Transfer & Hybrid

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Delivery and integration** | Exam area: **Domain 2/4** | Difficulty: ** | Study time: 3-4 hrs

## Overview
DR strategies (RTO/RPO), AWS Backup, Snow family, DataSync, DMS, Storage Gateway and hybrid connectivity.

**Exam weight signal:** Medium

## Key Services
- **AWS Backup** - Centralised backup across services.
- **AWS Snowball Edge** - Rugged storage and compute devices for offline bulk transfer and disconnected or edge workloads; verify device configuration and Regional availability before planning.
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

## Learning Outcomes
- Translate business recovery requirements into RTO, RPO, and a DR strategy.
- Choose online, offline, file, object, and database migration services.
- Plan heterogeneous database migrations with schema conversion and validation.
- Combine AWS Backup, replication, and tested runbooks into a recovery plan.

## Real-World Architecture Walkthrough
An organization inventories dependencies before migration, connects its data center with VPN or Direct Connect, transfers file data with DataSync, and moves databases with AWS DMS. Recovery copies are managed centrally with AWS Backup. The target design is exercised through failover and failback tests instead of treating replication alone as a complete DR plan.

## Official AWS Resources
- [AWS DataSync](https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html)
- [AWS Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html)
- [Disaster recovery options on AWS](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-07---migration-transfer-and-hybrid)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Databases (RDS, Aurora, DynamoDB)](../06-Database/README.md)  |  [Main](../README.md)  |  [Next: Application Integration & Serverless ->](../08-Application-Integration/README.md)
