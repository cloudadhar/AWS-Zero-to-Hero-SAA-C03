# 11: Analytics & AI/ML - Diagrams

> Architecture visuals for Module **11**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    S3[(S3 Data Lake)] --> Athena
    S3 --> Glue --> Redshift[(Redshift)]
    Stream --> Firehose --> S3
    S3 --> QS[QuickSight]
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
