# 02: Identity & Access Management - Diagrams

> Architecture visuals for CloudAdhar session **S1-S2**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    EC2[EC2 Instance] -->|assumes| Role[IAM Role]
    Role -->|trust policy| STS[STS]
    STS -->|temp creds| S3[(S3 Bucket)]
    Org[Organizations] -->|SCP ceiling| Acct[Member Account]
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
