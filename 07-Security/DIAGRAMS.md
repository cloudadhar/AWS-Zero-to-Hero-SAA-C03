# 07: Security & Encryption - Diagrams

> CloudAdhar visual study aids - rendered natively by GitHub (Mermaid). Colours follow the official AWS service-category palette.

## Architecture map
```mermaid
graph TD
    classDef compute fill:#FF9900,stroke:#232F3E,color:#232F3E
    classDef security fill:#DD344C,stroke:#fff,color:#fff
    classDef storage fill:#3F8624,stroke:#fff,color:#fff
    Data[Plaintext Data] -->|encrypted by| DataKey[Data Key]
    DataKey -->|envelope-encrypted by| CMK[KMS CMK]
    CMK --> KMS[AWS KMS]
    EC2[EC2 Workload] --> SM[Secrets Manager]
    SM -->|auto-rotates| RDS[(RDS credentials)]
    CloudTrail[CloudTrail logs] --> GD[GuardDuty - threat detect]
    S3Data[(S3 objects)] --> Macie[Macie - PII detect]
    WAF[AWS WAF] --> CF2[CloudFront / ALB]
    class CMK,KMS,SM,GD,Macie,WAF,CloudTrail security
    class Data,DataKey,EC2,CF2 compute
    class RDS,S3Data storage
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef q fill:#DD344C,stroke:#fff,color:#fff,font-weight:bold
    classDef ans fill:#3F8624,stroke:#fff,color:#fff
    classDef kms fill:#8C4FFF,stroke:#fff,color:#fff
    Q([Security keyword?]) --> Encrypt{Encrypt data at rest?}
    Q --> Creds{Manage secrets / creds?}
    Q --> Threat{Detect threats / anomalies?}
    Q --> PII{Find PII in S3?}
    Q --> WebA{Block web attacks?}
    Encrypt -->|AWS manages keys| SSE[S3 SSE-S3 or SSE-KMS]
    Encrypt -->|you control keys| CMK2[KMS CMK - Customer Managed]
    Creds -->|auto rotation| SecMgr[Secrets Manager]
    Creds -->|no rotation needed| ParamStore[SSM Parameter Store]
    Threat --> GD2[GuardDuty - ML anomaly detection]
    PII --> Mac[Amazon Macie]
    WebA --> WAF2[WAF + Shield]
    class Encrypt,Creds,Threat,PII,WebA q
    class SSE,SecMgr,ParamStore,GD2,Mac,WAF2 ans
    class CMK2 kms
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
