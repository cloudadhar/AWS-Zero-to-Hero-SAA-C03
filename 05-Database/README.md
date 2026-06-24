# Module 05: Databases (RDS, Aurora, DynamoDB)

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S7** | Exam area: **Domain 3 - High-Performing (24%)** | Difficulty: *** | Study time: 6-8 hrs

## Overview
RDS Multi-AZ vs read replicas, Aurora, DynamoDB, ElastiCache and when to pick relational vs NoSQL vs cache.

**Exam weight signal:** High

## Key Services
- **Amazon RDS** - Managed relational (MySQL, PostgreSQL, MariaDB, Oracle, SQL Server).
- **Amazon Aurora** - Cloud-native MySQL/PostgreSQL, 6 copies across 3 AZs.
- **DynamoDB** - Serverless key-value/document NoSQL, single-digit ms.
- **ElastiCache** - Redis/Memcached in-memory caching.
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
[<- Previous: Storage (S3, EBS, EFS, FSx)](../04-Storage/README.md)  |  [Main](../README.md)  |  [Next: Networking (VPC, Route 53, CloudFront) ->](../06-Networking/README.md)
