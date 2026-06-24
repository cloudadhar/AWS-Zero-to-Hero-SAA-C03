# 03: Compute (EC2, Lambda, Containers) - Diagrams

> Architecture visuals for Module **03**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph TD
    U[Users] --> ALB[Application Load Balancer]
    ALB --> ASG{Auto Scaling Group}
    ASG --> E1[EC2 AZ-A]
    ASG --> E2[EC2 AZ-B]
    E1 --> RDS[(RDS Multi-AZ)]
    E2 --> RDS
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
