# 06: Networking (VPC, Route 53, CloudFront) - Diagrams

## Architecture map
```mermaid
graph TD
    classDef user fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef network fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef storage fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Internet([Internet]) --> IGW[Internet Gateway]
    IGW --> PubSubnet[Public Subnet]
    PubSubnet --> NAT[NAT Gateway]
    PubSubnet --> ALB2[Application Load Balancer]
    NAT --> PrivSubnet[Private Subnet]
    PrivSubnet --> EC2p[EC2 Private]
    PrivSubnet --> GWE[S3 Gateway Endpoint]
    GWE --> S3[(S3 Bucket)]
    R53[Route 53] --> CF2[CloudFront]
    CF2 --> ALB2
    class Internet user
    class IGW,NAT,ALB2,PubSubnet,PrivSubnet,GWE,R53,CF2 network
    class EC2p compute
    class S3 storage
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef wrong fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Networking trigger?]) --> Outbound{Private EC2 needs outbound?}
    Q --> VPCcon{VPC to VPC connect?}
    Q --> Hub{Many VPCs plus on-prem?}
    Q --> DNS{Custom DNS resolution?}
    Outbound --> NAT2[NAT Gateway in public subnet]
    NAT2 --> Wrong[NOT IGW on private subnet]
    VPCcon -->|simple non-transitive| Peer[VPC Peering]
    Hub --> TGW[Transit Gateway - hub-and-spoke]
    DNS --> R53b[Route 53 Private Hosted Zone]
    class Outbound,VPCcon,Hub,DNS q
    class NAT2,Peer,TGW,R53b ans
    class Wrong wrong
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
