# 10: Migration, Transfer & Hybrid - Diagrams

> Architecture visuals for Module **10**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    OnPrem[On-Prem] -->|DataSync| S3[(S3)]
    OnPrem -->|Snowball offline| S3
    OnPrem -->|Direct Connect| VPC[VPC]
    DB[(Source DB)] -->|DMS+SCT| Aurora[(Aurora)]
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
