# 05: Databases (RDS, Aurora, DynamoDB) - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S7**.

## Must-Know Bullets
- Multi-AZ = HA/failover (synchronous standby); Read Replica = scale reads (async).
- Aurora = 5x MySQL / 3x PostgreSQL throughput; 6 copies over 3 AZs; auto-heal.
- Aurora Global DB = cross-region DR, <1s replication, RPO seconds.
- DynamoDB = serverless NoSQL; on-demand or provisioned + auto scaling.
- DAX = microsecond reads for DynamoDB; ElastiCache for RDS query caching.
- Read-heavy relational -> read replicas; failover HA -> Multi-AZ.
- DynamoDB Streams + Lambda = event-driven; Global Tables = multi-region active-active.
- RDS Proxy = pooled connections, good for Lambda + RDS.

## Multi-AZ vs Read Replica
|  | Multi-AZ | Read Replica |
|---|---|---|
| Purpose | HA / failover | Scale reads |
| Replication | Synchronous | Asynchronous |
| Failover | Automatic | Manual promote |

## One-Line Decision Guide
```
Database choice?
+- Need SQL + automatic failover         -> RDS Multi-AZ
+- Need SQL + massive scale or global DR  -> Aurora (Global DB)
+- Need to scale reads only               -> Read Replicas
+- Key-value/document, serverless         -> DynamoDB (+ DAX)
+- Cache hot queries/sessions             -> ElastiCache
```
