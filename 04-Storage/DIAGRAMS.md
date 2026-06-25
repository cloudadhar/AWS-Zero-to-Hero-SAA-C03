# 04: Storage (S3, EBS, EFS, FSx) - Diagrams

> CloudAdhar visual study aids - rendered natively by GitHub (Mermaid). Colours follow the official AWS service-category palette.

## Architecture map
```mermaid
graph TD
    classDef compute fill:transparent,stroke:#232F3E,color:#232F3E
    classDef storage fill:transparent,stroke:#fff,color:#fff
    classDef archive fill:transparent,stroke:#fff,color:#fff
    App[Application] --> S3std[(S3 Standard)]
    S3std -->|Lifecycle 30d| S3ia[(S3 Standard-IA)]
    S3ia -->|Lifecycle 90d| GDA[(Glacier Deep Archive)]
    EC2[EC2 Instance] --> EBS[(EBS gp3 - AZ locked)]
    Fleet[Linux Fleet] --> EFS[(EFS - Multi-AZ shared)]
    Win[Windows Fleet] --> FSx[(FSx for Windows)]
    class App,EC2,Fleet,Win compute
    class S3std,S3ia,EBS,EFS,FSx storage
    class GDA archive
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#fff,color:#fff,font-weight:bold
    classDef ans fill:transparent,stroke:#232F3E,color:#232F3E
    classDef cold fill:transparent,stroke:#fff,color:#fff
    Q([Storage trigger?]) --> Shared{Shared filesystem?}
    Q --> Block{Block storage?}
    Q --> Object{Object store / unlimited?}
    Q --> Archive{Cheapest archive?}
    Shared -->|Linux NFS| EFS2[EFS]
    Shared -->|Windows SMB| FSx2[FSx for Windows]
    Block -->|primary EC2 volume| EBS2[EBS gp3]
    Block -->|ephemeral temp data| IS[Instance Store]
    Object --> S3b[S3 - 11 nines durability]
    Archive --> GDA2[Glacier Deep Archive - lowest cost]
    class Shared,Block,Object,Archive q
    class EFS2,FSx2,EBS2,S3b ans
    class IS,GDA2 cold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
