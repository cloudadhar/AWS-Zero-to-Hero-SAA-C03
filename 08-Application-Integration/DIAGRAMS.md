# 08: Application Integration & Serverless - Diagrams

## Architecture map
```mermaid
graph LR
    classDef integration fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef compute fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef storage fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef stream fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    WebApp[Web App] --> SQS[(SQS Queue)]
    SQS --> Worker[Lambda Worker]
    Worker --> DDB[(DynamoDB)]
    Event[Event source] --> SNS[SNS Topic]
    SNS --> Email[Email subscriber]
    SNS --> SQS2[(SQS fan-out)]
    SQS2 --> Lambda2[Lambda processor]
    Sensor[IoT Sensors] --> KDS[Kinesis Data Streams]
    KDS --> KDF[Amazon Data Firehose]
    KDF --> S3[(S3 Data Lake)]
    class SQS,SQS2,SNS integration
    class KDS,KDF stream
    class Worker,Lambda2 compute
    class DDB,S3 storage
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## CloudAdhar exam lens - pick the right answer fast
```mermaid
flowchart TD
    classDef q fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef ans fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    classDef stream fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
    Q([Integration trigger?]) --> Decouple{Decouple and buffer?}
    Q --> Fanout{One-to-many push?}
    Q --> RealTime{Real-time ordered stream?}
    Q --> Workflow{Multi-step workflow?}
    Q --> EventD{Event-driven bus?}
    Decouple --> SQSb[SQS - at-least-once decoupled]
    Fanout --> SNSb[SNS - pub/sub fan-out]
    Fanout -->|SNS plus SQS pattern| Both[SNS topic to multiple SQS queues]
    RealTime --> KDSb[Kinesis Data Streams - ordered replay 7d]
    Workflow --> SF[Step Functions - orchestrate Lambda]
    EventD --> EB[EventBridge - serverless event bus]
    class Decouple,Fanout,RealTime,Workflow,EventD q
    class SQSb,SNSb,Both,SF,EB ans
    class KDSb stream
    linkStyle default stroke:#ffffff
    classDef default fill:transparent,stroke:#ffffff,color:#ffffff,font-weight:bold
```

## Study tips
- Re-draw this diagram on paper - writing beats reading for retention.
- Map every coloured node to one of the 4 SAA-C03 exam domains.
- Point at a node and ask: *what fails if this disappears?*
- Spot the trigger words in the lens - they match real exam language.
