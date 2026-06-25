# 09: Monitoring & Observability - Diagrams

> CloudAdhar visual study aids - rendered natively by GitHub (Mermaid). Colours follow the official AWS service-category palette.

## Architecture map
```mermaid
graph TD
    classDef monitoring fill:transparent,stroke:#fff,color:#fff
    classDef compute fill:transparent,stroke:#232F3E,color:#232F3E
    classDef storage fill:transparent,stroke:#fff,color:#fff
    classDef security fill:transparent,stroke:#fff,color:#fff
    EC2[EC2 / App] -->|metrics| CW[CloudWatch Metrics]
    CW --> Alarm[CloudWatch Alarm]
    Alarm -->|notify| SNS2[SNS Alert]
    Alarm -->|auto-heal| ASG[Auto Scaling Group]
    Lambda[Lambda] -->|traces| XRay[AWS X-Ray]
    AllAPIs[All API calls] --> CT[CloudTrail]
    CT --> S3logs[(S3 audit logs)]
    Config[AWS Config] --> Rules[Config Rules]
    class CW,Alarm,XRay monitoring
    class CT,Config,Rules security
    class EC2,Lambda,ASG compute
    class S3logs,SNS2 storage
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#fff,color:#fff,font-weight:bold
    classDef ans fill:transparent,stroke:#fff,color:#fff
    Q([Observability trigger?]) --> Metric{Performance metrics / alerts?}
    Q --> Audit{Who called which API?}
    Q --> Trace{Trace a slow request?}
    Q --> Comply{Resource compliance drift?}
    Q --> CostA{Spending alert?}
    Metric --> CWm[CloudWatch Metrics + Alarms]
    Audit --> CTb[CloudTrail - immutable API log]
    Trace --> XRb[X-Ray - service map + latency]
    Comply --> Cfg[AWS Config + Config Rules]
    CostA --> Bud[AWS Budgets + Cost Explorer]
    class Metric,Audit,Trace,Comply,CostA q
    class CWm,CTb,XRb,Cfg,Bud ans
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
