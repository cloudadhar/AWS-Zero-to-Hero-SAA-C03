# 05: Databases (RDS, Aurora, DynamoDB) - Diagrams

> Architecture visuals for Module **05**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    App --> Primary[(RDS Primary)]
    Primary -->|sync| Standby[(Multi-AZ Standby)]
    Primary -->|async| RR[(Read Replica)]
    App2[Serverless] --> DDB[(DynamoDB)]
    DDB --> DAX[DAX cache]
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
