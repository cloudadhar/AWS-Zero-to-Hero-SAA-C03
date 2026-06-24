# 12: Architecture Patterns - Diagrams

> Architecture visuals for CloudAdhar session **S5, S8, capstone**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    CF[CloudFront] --> S3[(S3 static)]
    CF --> APIGW[API Gateway]
    APIGW --> L[Lambda] --> DDB[(DynamoDB)]
    R53[Route 53] --> CF
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
