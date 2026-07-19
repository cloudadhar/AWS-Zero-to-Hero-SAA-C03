# Challenge 11: Serverless Analytics Pipeline

## Objective

Create a queryable data lake and demonstrate how file format and partitioning affect scan efficiency and cost.

## Use

- Amazon S3
- AWS Glue Data Catalog
- Amazon Athena
- Parquet or another columnar format
- Amazon QuickSight or a documented visualization alternative
- Optional Amazon Rekognition or Comprehend enrichment

## Constraints

- Source and query-result locations must be separated.
- The dataset must not contain sensitive data.
- Partitioning and file-format choices must match the query pattern.
- Cost comparison must use observable scan data.

## Proof of completion

- Data-flow architecture
- Cataloged dataset and successful queries
- Before-and-after scan comparison
- Visualization of at least one useful insight
- Format, partitioning, and cost trade-off explanation

## Cleanup targets

Remove challenge-only crawlers, catalog objects, query results, datasets, dashboards, and storage objects.
