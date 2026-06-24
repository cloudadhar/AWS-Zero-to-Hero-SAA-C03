# Module 11: Analytics & AI/ML

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S12** | Exam area: **Domain 3 - High-Performing (24%)** | Difficulty: ** | Study time: 3-4 hrs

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
| Real-time load to S3/Redshift | Kinesis Firehose |
| Full-text + log dashboards | OpenSearch |
| Self-serve BI dashboards | QuickSight |
| Detect labels in images | Rekognition (AI API) |

## Key Points to Remember
- Athena = serverless SQL on S3; partition + Parquet to cut cost.
- Redshift = warehouse; EMR = Hadoop/Spark; Glue = ETL/catalog.
- Firehose loads near-real-time to S3/Redshift; Streams = replayable.
- Know AI APIs by name (Rekognition/Comprehend/Polly/Transcribe).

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
[<- Previous: Migration, Transfer & Hybrid](../10-Migration/README.md)  |  [Main](../README.md)  |  [Next: Architecture Patterns ->](../12-Architecture-Patterns/README.md)
