# 14: Practice & Exam Prep - Diagrams

## Architecture map
```mermaid
graph TD
    classDef center fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef d1 fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef d2 fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef d3 fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef d4 fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Exam([SAA-C03 - 65Q - 130min - pass 720]) --> D1[Domain 1 - Secure - 30%]
    Exam --> D2[Domain 2 - Resilient - 26%]
    Exam --> D3[Domain 3 - High-Performing - 24%]
    Exam --> D4[Domain 4 - Cost-Optimized - 20%]
    D1 --> D1s[IAM - KMS - WAF - GuardDuty - VPC SG]
    D2 --> D2s[Multi-AZ - ASG - SQS buffer - S3 versioning]
    D3 --> D3s[ALB - Caching - Read Replicas - CloudFront]
    D4 --> D4s[Spot - Reserved - Lifecycle - Right-size]
    class Exam center
    class D1 d1
    class D2 d2
    class D3 d3
    class D4 d4
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart LR
    classDef start fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef step fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef gate fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef win fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    S([Start each session]) --> Notes[Review module notes]
    Notes --> MCQ2[10 MCQ per session]
    MCQ2 --> Weekly[Weekly quiz]
    Weekly --> Mini2[Mini-mock 20Q timed]
    Mini2 --> Score{Score 80 percent+?}
    Score -->|No - review each wrong answer| Notes
    Score -->|Yes x2 consecutive| Book[Book SAA-C03 - you are ready!]
    class S start
    class Notes,MCQ2,Weekly,Mini2 step
    class Score gate
    class Book win
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
