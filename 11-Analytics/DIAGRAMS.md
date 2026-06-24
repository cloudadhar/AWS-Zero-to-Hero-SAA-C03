# 11: Analytics & AI/ML - Diagrams

> Architecture visuals for CloudAdhar session **S12**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    S3[(S3 Data Lake)] --> Athena
    S3 --> Glue --> Redshift[(Redshift)]
    Stream --> Firehose --> S3
    S3 --> QS[QuickSight]
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
