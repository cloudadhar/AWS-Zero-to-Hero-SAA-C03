# 11: Analytics & AI/ML - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S12**.

## Goal
Query a data lake with Athena and visualise it.

## Steps
1. Upload sample CSV/JSON to an S3 'data lake' bucket.
2. Crawl it with Glue to build a Data Catalog table.
3. Query it in Athena; convert to Parquet and compare scan cost.
4. Build a QuickSight dashboard on the Athena table.
5. (Optional) Run Rekognition on a sample image.

## Cleanup (avoid charges)
Delete Glue crawler/tables, QuickSight dataset, and the bucket.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
