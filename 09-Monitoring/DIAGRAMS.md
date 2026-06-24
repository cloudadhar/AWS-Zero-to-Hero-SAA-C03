# 09: Monitoring & Observability - Diagrams

> Architecture visuals for CloudAdhar session **S13**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    EC2 --> CW[CloudWatch Metrics]
    CW --> Alarm[Alarm] --> SNS
    API --> CT[CloudTrail] --> S3
    Micro[Microservices] --> XR[X-Ray]
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
