# 10: Migration, Transfer & Hybrid - Diagrams

> CloudAdhar visual study aids - rendered natively by GitHub (Mermaid). Single-color orange theme for black backgrounds.

## Architecture map
```mermaid
graph LR
    classDef onprem fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef network fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef storage fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef database fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef migration fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    DC[On-Premises DC] -->|DataSync - online| S3[(S3 Data Lake)]
    DC -->|Snowball Edge - offline TB-PB| S3
    DC -->|Direct Connect 1 or 10 Gbps| VPC[AWS VPC]
    DC -->|VPN - encrypted backup link| VPC
    OldDB[(Source DB)] -->|DMS + SCT| AuroraNew[(Aurora - target)]
    VMware[VMware VMs] -->|AWS MGN| EC2fleet[EC2 Fleet]
    class DC,VMware onprem
    class VPC network
    class S3 storage
    class OldDB,AuroraNew database
    class EC2fleet migration
    linkStyle default stroke:#FF9900
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart TD
    classDef q fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef ans fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    classDef offline fill:transparent,stroke:#FF9900,color:#FF9900,font-weight:bold
    Q([Migration trigger?]) --> DataM{Move data to S3?}
    Q --> DBM{Migrate database?}
    Q --> Hybrid{Permanent hybrid link?}
    Q --> Lift{Lift-and-shift VMs?}
    DataM -->|good bandwidth - online| DS[DataSync - up to 10x faster]
    DataM -->|poor bandwidth - TB to PB offline| Snow[Snowball Edge]
    DBM -->|same engine| DMS2[DMS only]
    DBM -->|different engine| SCT2[DMS + Schema Conversion Tool]
    Hybrid -->|dedicated 1 or 10 Gbps| DX[Direct Connect]
    Hybrid -->|encrypted over internet| VPN2[Site-to-Site VPN]
    Lift --> MGN[AWS Application Migration Service]
    class DataM,DBM,Hybrid,Lift q
    class DS,DMS2,SCT2,DX,VPN2,MGN ans
    class Snow offline
    linkStyle default stroke:#FF9900
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
