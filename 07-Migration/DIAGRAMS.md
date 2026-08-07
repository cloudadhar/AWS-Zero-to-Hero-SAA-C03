# 10: Migration, Transfer & Hybrid - Diagrams

## Architecture map
```mermaid
graph LR
    classDef onprem fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef network fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef storage fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef database fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef migration fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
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
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart TD
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef offline fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Migration trigger?]) --> DataM{Move data to S3?}
    Q --> DBM{Migrate database?}
    Q --> Hybrid{Permanent hybrid link?}
    Q --> Lift{Lift-and-shift VMs?}
    DataM -->|good bandwidth - managed online transfer| DS[AWS DataSync]
    DataM -->|poor bandwidth - TB to PB offline| Snow[Snowball Edge]
    DBM -->|same engine| DMS2[DMS only]
    DBM -->|different engine| SCT2[DMS + Schema Conversion Tool]
    Hybrid -->|dedicated 1 or 10 Gbps| DX[Direct Connect]
    Hybrid -->|encrypted over internet| VPN2[Site-to-Site VPN]
    Lift --> MGN[AWS Application Migration Service]
    class DataM,DBM,Hybrid,Lift q
    class DS,DMS2,SCT2,DX,VPN2,MGN ans
    class Snow offline
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
