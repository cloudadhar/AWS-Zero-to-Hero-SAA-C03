# 05: Databases (RDS, Aurora, DynamoDB) - Diagrams

## Architecture map
```mermaid
graph TD
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef database fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef cache fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    App[App Tier] --> Primary[(RDS Primary - AZ-A)]
    Primary -->|sync replication| Standby[(RDS Standby - AZ-B)]
    Primary -->|async replication| RR[(Read Replica)]
    App2[Serverless App] --> DDB[(DynamoDB Global Table)]
    DDB --> DAX[DAX In-Memory Cache]
    App3[Data Warehouse] --> RS[(Amazon Redshift)]
    class App,App2,App3 compute
    class Primary,Standby,RR,DDB,RS database
    class DAX cache
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef fast fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Database trigger?]) --> Relational{Relational SQL?}
    Q --> NoSQL{Key-value / NoSQL?}
    Q --> OLAP{Analytics warehouse?}
    Q --> ReadH{Read-heavy?}
    Q --> Micro{Microsecond latency?}
    Relational -->|MySQL or Postgres compat| Aurora2[Aurora - sub-second failover]
    Relational -->|standard managed| RDS2[RDS Multi-AZ]
    NoSQL --> DDB2[DynamoDB - single-digit ms]
    OLAP --> RS2[Redshift]
    ReadH --> RR2[RDS Read Replica]
    Micro -->|Sessions / rich data types| EC[ElastiCache Valkey or Redis OSS]
    Micro -->|DynamoDB speed| DAX2[DAX]
    class Relational,NoSQL,OLAP,ReadH,Micro q
    class Aurora2,RDS2,DDB2,RS2,RR2 ans
    class EC,DAX2 fast
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
