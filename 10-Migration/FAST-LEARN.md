# 10: Migration, Transfer & Hybrid - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
DR strategies (RTO/RPO), AWS Backup, Snow family, DataSync, DMS, Storage Gateway and hybrid connectivity.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Cheapest DR, hours RTO OK | Backup & Restore |
| Near-zero downtime DR | Multi-Site active-active |
| Ship 80 TB with poor bandwidth | Snowball |
| Migrate Oracle -> Aurora | DMS + Schema Conversion Tool |
| On-prem NFS to S3 nightly | DataSync |
| Consistent 10 Gbps to AWS | Direct Connect |

## Remember
- Know the 4 DR strategies and their RTO/RPO/cost order.
- RTO vs RPO - time-to-recover vs data-loss window.
- Snowball offline vs DataSync online vs DMS for databases.
- Direct Connect for consistent private bandwidth; VPN as backup.
