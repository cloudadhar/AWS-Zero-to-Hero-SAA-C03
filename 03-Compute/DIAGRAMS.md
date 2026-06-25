# 03: Compute (EC2, Lambda, Containers) - Diagrams

## Architecture map
```mermaid
graph TD
    classDef user fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef network fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef database fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    User([Users]) --> ALB[ALB - Layer 7]
    ALB --> ASG{Auto Scaling Group}
    ASG --> EC2a[EC2 - AZ-A]
    ASG --> EC2b[EC2 - AZ-B]
    EC2a & EC2b --> Aurora[(Aurora Multi-AZ)]
    Event([Event / API]) --> Lambda[Lambda function]
    Lambda --> DDB[(DynamoDB)]
    class User user
    class ALB network
    class ASG,EC2a,EC2b,Lambda compute
    class Aurora,DDB database
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef spot fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Compute trigger?]) --> HA{Need HA?}
    Q --> Cost{Cheapest option?}
    Q --> Server{No server management?}
    Q --> Load{Distribute traffic?}
    HA --> ALBG[ALB + ASG across >=2 AZs]
    Cost -->|fault-tolerant batch| Spot[Spot - up to 90% off]
    Cost -->|steady workload| RI[Reserved or Savings Plans]
    Server -->|event-driven under 15min| Lam[Lambda]
    Server -->|containers| Fargate[ECS Fargate]
    Load -->|HTTP/S path routing| ALBH[ALB - L7]
    Load -->|TCP/UDP static IP| NLB[NLB - L4]
    class HA,Cost,Server,Load q
    class ALBG,RI,Lam,Fargate,ALBH,NLB ans
    class Spot spot
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
