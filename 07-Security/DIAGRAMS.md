# 07: Security & Encryption - Diagrams

> Architecture visuals for Module **07**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    Data --> DK[Data Key]
    DK -->|encrypts| Ciphertext
    KMS[KMS CMK] -->|encrypts| DK
    Logs --> GD[GuardDuty]
    S3 --> Macie
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
