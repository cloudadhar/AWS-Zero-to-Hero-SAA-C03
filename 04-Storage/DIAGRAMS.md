# 04: Storage (S3, EBS, EFS, FSx) - Diagrams

> Architecture visuals for CloudAdhar session **S4, S6**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    App --> S3[(S3 Standard)]
    S3 -->|lifecycle 30d| IA[S3 Standard-IA]
    IA -->|lifecycle 90d| GL[Glacier Deep Archive]
    EC2 --> EBS[(EBS gp3)]
    Fleet[Linux fleet] --> EFS[(EFS multi-AZ)]
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
