# 13: Cost Optimization & FinOps - Diagrams

> Architecture visuals for CloudAdhar session **S13**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    Spend --> CE[Cost Explorer]
    CE --> Budget[AWS Budgets alert]
    EC2 --> CO[Compute Optimizer] --> Rightsize
    S3 --> LC[Lifecycle] --> Glacier
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
