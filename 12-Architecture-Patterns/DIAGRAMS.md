# 12: Architecture Patterns - Diagrams

> CloudAdhar visual study aids - rendered natively by GitHub (Mermaid). Single-color orange theme for black backgrounds.

## Architecture map
```mermaid
graph TD
    classDef user fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef network fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef compute fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef database fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef storage fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    User([Users]) --> R53c[Route 53]
    R53c --> CF3[CloudFront CDN]
    CF3 --> S3web[(S3 Static Site)]
    CF3 --> APIGW[API Gateway]
    APIGW --> Lambda3[Lambda]
    Lambda3 --> DDB3[(DynamoDB)]
    Lambda3 --> Aur[(Aurora Serverless)]
    class User user
    class R53c,CF3,APIGW network
    class Lambda3 compute
    class S3web storage
    class DDB3,Aur database
    linkStyle default stroke:#FF9900
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef ans fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef dr fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    Q([Architecture trigger?]) --> Spike{Handle traffic spikes?}
    Q --> DR{Disaster recovery?}
    Q --> Edge{Serve global static content?}
    Q --> Micro{Microservices decouple?}
    Spike -->|queue burst traffic| SQSc[SQS decouples producers]
    Spike -->|auto scale compute| ASGc[ASG + ALB]
    DR -->|cheapest - RTO minutes| PS[Pilot Light - minimal live]
    DR -->|scaled-down live copy| WS[Warm Standby]
    DR -->|instant failover - highest cost| MM[Multi-Site Active-Active]
    Edge --> Static[CloudFront + S3 - global under 10ms]
    Micro --> SQSd[SQS or SNS or EventBridge]
    class Spike,DR,Edge,Micro q
    class SQSc,ASGc,Static,SQSd ans
    class PS,WS,MM dr
    linkStyle default stroke:#FF9900
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
