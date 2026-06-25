# 13: Cost Optimization & FinOps - Diagrams

## Architecture map
```mermaid
graph TD
    classDef monitoring fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef storage fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef savings fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    CostData[AWS Spend] --> CE[Cost Explorer]
    CE --> Budget[AWS Budgets]
    Budget --> SNSa[SNS alert at threshold]
    EC2fleet[EC2 Fleet] --> CO[Compute Optimizer]
    CO -->|right-size recommendation| RI2[Reserved or Savings Plans]
    S3all[(S3 All Objects)] --> LCpol[Lifecycle Policy]
    LCpol -->|30d| IA2[S3 Standard-IA]
    IA2 -->|90d| GDA3[Glacier Deep Archive]
    Lambda4[Lambda] --> Bill[Zero idle cost - pay per invoke]
    class CostData,CE,Budget,CO monitoring
    class EC2fleet,Lambda4 compute
    class S3all,IA2,GDA3 storage
    class RI2,Bill,SNSa,LCpol savings
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef spot fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Cost trigger?]) --> Steady{Steady predictable EC2?}
    Q --> Batch{Fault-tolerant batch?}
    Q --> LowAcc{Infrequently accessed data?}
    Q --> Idle{Long-running idle resource?}
    Q --> Analyse{Understand current spend?}
    Steady -->|1yr commit| RI3[Reserved Instances - up to 72%]
    Steady -->|flexible family| SP[Savings Plans - up to 66%]
    Batch --> Spotb[Spot Instances - up to 90%]
    LowAcc --> IA3[S3 IA + Lifecycle to Glacier]
    Idle --> Srvless[Replace with Lambda or Fargate]
    Analyse --> CEb[Cost Explorer + Compute Optimizer]
    class Steady,Batch,LowAcc,Idle,Analyse q
    class RI3,SP,IA3,Srvless,CEb ans
    class Spotb spot
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
