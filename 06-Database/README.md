# Module 06: Databases (RDS, Aurora, DynamoDB)

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Storage and data** | Exam area: **Domain 3 - High-Performing (24%)** | Difficulty: *** | Study time: 6-8 hrs

## Overview
RDS Multi-AZ vs read replicas, Aurora, DynamoDB, ElastiCache and when to pick relational vs NoSQL vs cache.

**Exam weight signal:** High

## Key Services
- **Amazon RDS** - Managed relational (MySQL, PostgreSQL, MariaDB, Oracle, SQL Server).
- **Amazon Aurora** - Cloud-native MySQL/PostgreSQL, 6 copies across 3 AZs.
- **DynamoDB** - Serverless key-value/document NoSQL, single-digit ms.
- **Amazon ElastiCache** - Managed Valkey, Memcached, and Redis OSS in-memory caching.
- **DynamoDB Accelerator (DAX)** - Microsecond cache for DynamoDB.

### Multi-AZ vs Read Replica
|  | Multi-AZ | Read Replica |
|---|---|---|
| Purpose | HA / failover | Scale reads |
| Replication | Synchronous | Asynchronous |
| Failover | Automatic | Manual promote |

### Pick a database
| Need | Service |
|---|---|
| Relational + HA | RDS Multi-AZ |
| Relational + huge scale/DR | Aurora (Global) |
| Key-value, serverless | DynamoDB |
| Microsecond cache | DAX / ElastiCache |

## Exam Decision Tree
```
Database choice?
+- Need SQL + automatic failover         -> RDS Multi-AZ
+- Need SQL + massive scale or global DR  -> Aurora (Global DB)
+- Need to scale reads only               -> Read Replicas
+- Key-value/document, serverless         -> DynamoDB (+ DAX)
+- Cache hot queries/sessions             -> ElastiCache
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Automatic DB failover | RDS Multi-AZ |
| Scale read traffic | RDS Read Replicas |
| Cross-region DB DR, RPO seconds | Aurora Global Database |
| Serverless single-digit ms NoSQL | DynamoDB |
| Microsecond reads on DynamoDB | DAX |
| Lambda exhausting DB connections | RDS Proxy |

## Key Points to Remember
- Multi-AZ = HA (sync); Read Replica = read scaling (async) - don't confuse them.
- Aurora Global DB is the cross-region relational DR answer.
- DynamoDB for serverless, predictable low latency at any scale.
- DAX = microseconds; ElastiCache = relational/session caching.

## Learning Outcomes
- Choose relational, key-value, document, and in-memory data services from access patterns.
- Separate high availability, read scaling, backup, and disaster recovery requirements.
- Compare RDS Multi-AZ, read replicas, Aurora, and Aurora Global Database.
- Design DynamoDB keys, capacity, and caching around predictable request patterns.

## Real-World Architecture Walkthrough
A transactional application stores relational data in RDS or Aurora across multiple Availability Zones and sends read-heavy reporting queries to replicas. Session data and hot query results use ElastiCache. A high-scale serverless component uses DynamoDB with carefully selected partition keys, while backups and cross-Region recovery are designed from the required RPO and RTO.

## Official AWS Resources
- [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html)
- [Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html)
- [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-06---databases)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Storage (S3, EBS, EFS, FSx)](../05-Storage/README.md)  |  [Main](../README.md)  |  [Next: Migration, Transfer & Hybrid ->](../07-Migration/README.md)
