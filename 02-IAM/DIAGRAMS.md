# 02: Identity & Access Management - Diagrams

> Architecture visuals for Module **02**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    EC2[EC2 Instance] -->|assumes| Role[IAM Role]
    Role -->|trust policy| STS[STS]
    STS -->|temp creds| S3[(S3 Bucket)]
    Org[Organizations] -->|SCP ceiling| Acct[Member Account]
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
