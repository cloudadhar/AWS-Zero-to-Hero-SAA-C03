# 08: Application Integration & Serverless - Diagrams

> Architecture visuals for Module **08**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    Web --> SQS[(SQS Queue)] --> Worker[Lambda/EC2]
    Event --> SNS[SNS Topic]
    SNS --> Email
    SNS --> Q2[(SQS)]
    Stream --> KDS[Kinesis] --> Analytics
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
