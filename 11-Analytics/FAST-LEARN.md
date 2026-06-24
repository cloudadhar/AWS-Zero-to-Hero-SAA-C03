# 11: Analytics & AI/ML - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
Athena, Glue, EMR, Redshift, Kinesis, OpenSearch, QuickSight, Lake Formation - plus where SageMaker and AI APIs fit for SAA-C03.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Ad-hoc SQL over S3 logs | Athena (+ Parquet) |
| Nightly ETL into a warehouse | Glue -> Redshift |
| Real-time load to S3/Redshift | Kinesis Firehose |
| Full-text + log dashboards | OpenSearch |
| Self-serve BI dashboards | QuickSight |
| Detect labels in images | Rekognition (AI API) |

## Remember
- Athena = serverless SQL on S3; partition + Parquet to cut cost.
- Redshift = warehouse; EMR = Hadoop/Spark; Glue = ETL/catalog.
- Firehose loads near-real-time to S3/Redshift; Streams = replayable.
- Know AI APIs by name (Rekognition/Comprehend/Polly/Transcribe).
