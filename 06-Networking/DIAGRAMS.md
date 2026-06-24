# 06: Networking (VPC, Route 53, CloudFront) - Diagrams

> Architecture visuals for Module **06**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    IGW[Internet Gateway] --> Pub[Public Subnet]
    Pub --> NAT[NAT Gateway]
    NAT --> Priv[Private Subnet]
    Priv --> GWE[S3 Gateway Endpoint] --> S3[(S3)]
    R53[Route 53] --> CF[CloudFront] --> Pub
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
