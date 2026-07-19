# 11: Analytics & AI/ML - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S12**.

## Must-Know Bullets
- Athena = serverless SQL on S3; cheapest for ad-hoc queries (pay per scan).
- Glue = serverless ETL + Data Catalog (schema).
- Redshift = data warehouse for complex analytics at PB scale.
- EMR = Hadoop/Spark when you need the big-data frameworks.
- Kinesis (streams/firehose) = real-time ingest; Firehose -> S3/Redshift.
- OpenSearch = full-text search + log analytics dashboards.
- QuickSight = serverless BI/visualisation.
- Parquet/columnar + partitioning = less scanned data + lower Athena cost.

## Analytics pick
| Need | Service |
|---|---|
| Ad-hoc SQL on S3 | Athena |
| ETL + catalog | Glue |
| Data warehouse | Redshift |
| Hadoop/Spark | EMR |
| Search/logs | OpenSearch |
| Dashboards | QuickSight |

## One-Line Decision Guide
```
Analytics need?
+- Query S3 with SQL, no servers   -> Athena
+- ETL + schema catalog            -> Glue
+- Complex BI at PB scale          -> Redshift
+- Spark/Hadoop frameworks         -> EMR
+- Real-time ingest                -> Kinesis
+- Search + log analytics          -> OpenSearch
```
