# 10: Migration, Transfer & Hybrid - Diagrams

> Architecture visuals for CloudAdhar session **S9**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    OnPrem[On-Prem] -->|DataSync| S3[(S3)]
    OnPrem -->|Snowball offline| S3
    OnPrem -->|Direct Connect| VPC[VPC]
    DB[(Source DB)] -->|DMS+SCT| Aurora[(Aurora)]
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
