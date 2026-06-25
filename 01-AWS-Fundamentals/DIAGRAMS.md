# 01: AWS Fundamentals - Diagrams

## Architecture map
```mermaid
graph TD
    classDef user fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef network fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef storage fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    User([Browser / Mobile]) --> R53[Route 53 DNS]
    R53 --> CF[CloudFront Edge PoP]
    CF --> ALB[Application Load Balancer]
    ALB --> EC2a[EC2 - AZ-A]
    ALB --> EC2b[EC2 - AZ-B]
    EC2a & EC2b --> S3[(S3 Bucket)]
    class User user
    class R53,CF,ALB network
    class EC2a,EC2b compute
    class S3 storage
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Spot the keyword]) --> HA{HA / availability?}
    Q --> SRM{Who is responsible?}
    Q --> Cost{Lowest cost?}
    Q --> Globe{Global latency?}
    HA --> AZ[Design for >=2 AZs]
    SRM -->|guest OS / data| You[Customer owns it]
    SRM -->|hardware / hypervisor| AWSr[AWS owns it]
    Cost --> FT[Free Tier or Spot]
    Globe --> CDN[CloudFront + R53 Latency]
    class HA,SRM,Cost,Globe q
    class AZ,You,AWSr,FT,CDN ans
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
