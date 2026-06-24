# 08: Application Integration & Serverless - Diagrams

> Architecture visuals for CloudAdhar session **S10**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    Web --> SQS[(SQS Queue)] --> Worker[Lambda/EC2]
    Event --> SNS[SNS Topic]
    SNS --> Email
    SNS --> Q2[(SQS)]
    Stream --> KDS[Kinesis] --> Analytics
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
