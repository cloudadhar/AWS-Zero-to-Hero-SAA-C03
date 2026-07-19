# 05: Databases (RDS, Aurora, DynamoDB) - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
RDS Multi-AZ vs read replicas, Aurora, DynamoDB, ElastiCache and when to pick relational vs NoSQL vs cache.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Automatic DB failover | RDS Multi-AZ |
| Scale read traffic | RDS Read Replicas |
| Cross-region DB DR, RPO seconds | Aurora Global Database |
| Serverless single-digit ms NoSQL | DynamoDB |
| Microsecond reads on DynamoDB | DAX |
| Lambda exhausting DB connections | RDS Proxy |

## Remember
- Multi-AZ = HA (sync); Read Replica = read scaling (async) - don't confuse them.
- Aurora Global DB is the cross-region relational DR answer.
- DynamoDB for serverless, predictable low latency at any scale.
- DAX = microseconds; ElastiCache = relational/session caching.
