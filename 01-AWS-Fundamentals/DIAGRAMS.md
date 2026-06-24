# 01: AWS Fundamentals - Diagrams

> Architecture visuals for Module **01**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    U[Users] --> R53[Route 53 DNS]
    R53 --> CF[CloudFront Edge]
    CF --> Region[AWS Region]
    Region --> AZ1[Availability Zone A]
    Region --> AZ2[Availability Zone B]
    AZ1 --> S1[Subnet + EC2]
    AZ2 --> S2[Subnet + EC2]
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
