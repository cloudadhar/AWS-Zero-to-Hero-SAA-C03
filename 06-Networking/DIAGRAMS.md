# 06: Networking (VPC, Route 53, CloudFront) - Diagrams

> Architecture visuals for CloudAdhar session **S3, S8, S9**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    IGW[Internet Gateway] --> Pub[Public Subnet]
    Pub --> NAT[NAT Gateway]
    NAT --> Priv[Private Subnet]
    Priv --> GWE[S3 Gateway Endpoint] --> S3[(S3)]
    R53[Route 53] --> CF[CloudFront] --> Pub
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
