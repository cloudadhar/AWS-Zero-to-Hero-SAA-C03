# 11: Analytics & AI/ML - Diagrams

## Architecture map
```mermaid
graph LR
    classDef analytics fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef storage fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef stream fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    S3Lake[(S3 Data Lake)] --> Athena[Athena - serverless SQL]
    S3Lake --> Glue[AWS Glue ETL]
    Glue --> RS[(Redshift OLAP)]
    Sensors[Real-time sensors] --> KDS2[Kinesis Streams]
    KDS2 --> KDF2[Amazon Data Firehose]
    KDF2 --> S3Lake
    RS --> QS[QuickSight - BI dashboards]
    S3Lake --> EMR[EMR - Spark / Hadoop]
    class Athena,Glue,EMR,QS,RS analytics
    class S3Lake storage
    class KDS2,KDF2 stream
    class Sensors compute
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef stream fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Analytics trigger?]) --> AdHoc{Ad-hoc SQL on S3?}
    Q --> DW{Data warehouse OLAP?}
    Q --> ETL{Transform or catalog data?}
    Q --> Viz{BI dashboards?}
    Q --> RT{Real-time ingest?}
    AdHoc --> Ath[Athena - pay per query no infra]
    DW --> Red[Redshift - petabyte-scale OLAP]
    ETL --> Gl[AWS Glue - serverless ETL + Catalog]
    Viz --> QSb[QuickSight - serverless BI]
    RT --> KFH[Amazon Data Firehose to S3 or Redshift]
    class AdHoc,DW,ETL,Viz,RT q
    class Ath,Red,Gl,QSb ans
    class KFH stream
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
