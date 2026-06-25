# 02: Identity & Access Management - Diagrams

## Architecture map
```mermaid
graph LR
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef security fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef storage fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef org fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    EC2[EC2 Instance] -->|1 AssumeRole| Role[IAM Role]
    Role -->|2 trust policy| STS[AWS STS]
    STS -->|3 temp creds| S3[(S3 Bucket)]
    OrgRoot[Org Root] -->|SCP ceiling| OU[OU]
    OU --> Acct1[Account A]
    OU --> Acct2[Account B]
    class EC2 compute
    class Role,STS security
    class S3 storage
    class OrgRoot,OU,Acct1,Acct2 org
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart TD
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef deny fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Who needs AWS access?]) --> App{App on EC2 or Lambda?}
    Q --> Deny{Need to block all accounts?}
    Q --> CrossAcct{Cross-account access?}
    Q --> Corp{Corporate / AD users?}
    App --> Role2[IAM Role - no hard-coded keys!]
    Deny -->|all accounts in OU| SCP[Service Control Policy]
    CrossAcct --> AsR[Trust policy + AssumeRole]
    Corp --> IdC[IAM Identity Center / SAML]
    SCP --> Ceiling[Sets ceiling only - never grants]
    class App,Deny,CrossAcct,Corp q
    class Role2,AsR,IdC ans
    class SCP,Ceiling deny
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
