# 13: Cost Optimization & FinOps - Diagrams

> Architecture visuals for Module **13**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    Spend --> CE[Cost Explorer]
    CE --> Budget[AWS Budgets alert]
    EC2 --> CO[Compute Optimizer] --> Rightsize
    S3 --> LC[Lifecycle] --> Glacier
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
