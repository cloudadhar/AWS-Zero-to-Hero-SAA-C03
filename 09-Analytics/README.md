# Module 09: Analytics & AI/ML

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Operate and optimize** | Exam area: **Domain 3 - High-Performing (24%)** | Difficulty: ** | Study time: 3-4 hrs

## Overview
Athena, Glue, EMR, Redshift, Kinesis, OpenSearch, QuickSight, Lake Formation - plus where SageMaker and AI APIs fit for SAA-C03.

**Exam weight signal:** Medium

## Key Services
- **Athena** - Serverless SQL over S3 (pay per scan).
- **Glue** - Serverless ETL + Data Catalog.
- **EMR** - Managed Hadoop/Spark big-data clusters.
- **Redshift** - Petabyte data warehouse (columnar).
- **OpenSearch** - Search + log analytics.
- **QuickSight** - Serverless BI dashboards.
- **Lake Formation** - Build + secure a data lake.
- **SageMaker / AI APIs** - Build ML / use Rekognition, Comprehend, Polly, etc.

### Analytics pick
| Need | Service |
|---|---|
| Ad-hoc SQL on S3 | Athena |
| ETL + catalog | Glue |
| Data warehouse | Redshift |
| Hadoop/Spark | EMR |
| Search/logs | OpenSearch |
| Dashboards | QuickSight |

## Exam Decision Tree
```
Analytics need?
+- Query S3 with SQL, no servers   -> Athena
+- ETL + schema catalog            -> Glue
+- Complex BI at PB scale          -> Redshift
+- Spark/Hadoop frameworks         -> EMR
+- Real-time ingest                -> Kinesis
+- Search + log analytics          -> OpenSearch
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Ad-hoc SQL over S3 logs | Athena (+ Parquet) |
| Nightly ETL into a warehouse | Glue -> Redshift |
| Managed streaming delivery to S3/Redshift | Amazon Data Firehose |
| Full-text + log dashboards | OpenSearch |
| Self-serve BI dashboards | QuickSight |
| Detect labels in images | Rekognition (AI API) |

## Key Points to Remember
- Athena = serverless SQL on S3; partition + Parquet to cut cost.
- Redshift = warehouse; EMR = Hadoop/Spark; Glue = ETL/catalog.
- Firehose loads near-real-time to S3/Redshift; Streams = replayable.
- Know AI APIs by name (Rekognition/Comprehend/Polly/Transcribe).

## Learning Outcomes
- Match batch, interactive SQL, streaming, search, and warehouse workloads to AWS services.
- Design an S3 data lake with cataloging, partitioning, columnar formats, and access controls.
- Separate ingestion, transformation, storage, query, and visualization responsibilities.
- Decide when a managed AI API is sufficient and when a custom ML workflow is needed.

## Real-World Architecture Walkthrough
Application events enter through Kinesis and land in an S3 data lake. AWS Glue discovers schemas and transforms raw data into partitioned columnar datasets. Analysts query recent or ad-hoc data with Athena, curated warehouse workloads use Redshift, and dashboards present governed business metrics without exposing raw buckets directly.

## Official AWS Resources
- [Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/what-is.html)
- [AWS Glue](https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html)
- [Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-09---analytics)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Application Integration & Serverless](../08-Application-Integration/README.md)  |  [Main](../README.md)  |  [Next: Security & Encryption ->](../10-Security/README.md)
