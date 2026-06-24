# 12: Architecture Patterns - Diagrams

> Architecture visuals for Module **12**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    CF[CloudFront] --> S3[(S3 static)]
    CF --> APIGW[API Gateway]
    APIGW --> L[Lambda] --> DDB[(DynamoDB)]
    R53[Route 53] --> CF
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
