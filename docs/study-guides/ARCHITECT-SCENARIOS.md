# CloudAdhar Architect Scenarios - Exam + Real-World

> **CloudAdhar original scenarios** - written for exam prep and real job use.
> Each case gives you: the business problem, the architecture I'd build, why it wins on the exam,
> and what I'd do differently in a real production system.
> Source alignment: SAA-C03 Exam Guide (all 4 domain task areas) +
> Solutions Architect's Handbook (Shrivastava & Srivastav).

---

## Domain 1 - Secure Architectures (30%)

### Scenario 1.1 - The Startup That Hard-Coded AWS Keys
> **Task 1.1:** Design secure access to AWS resources

**Business problem:**
A startup's EC2 app reads from S3 and writes to DynamoDB.
The developer hard-coded IAM access keys inside the app's config file.
Keys leaked in a public GitHub commit - bill jumped $40k overnight from crypto mining.

**CloudAdhar architecture fix:**
- Remove all hard-coded credentials immediately.
- Create an IAM Role with only `s3:GetObject` (specific bucket) and `dynamodb:PutItem` permissions.
- Attach the role to the EC2 instance profile - the SDK picks up credentials automatically.
- Enable AWS CloudTrail + GuardDuty - GuardDuty would have flagged the unusual mining activity.
- Rotate all compromised keys via IAM, enable MFA delete on the S3 bucket.

**Why this wins on the exam:**
Exam always picks `IAM Role on EC2` over access keys. If you see 'application on EC2 needs
access to AWS services' - role is the answer. Keys = wrong answer, always.

**Real-world addition I'd add:**
AWS Organizations SCP to deny `iam:CreateAccessKey` for non-admin accounts.
This prevents developers from creating keys at all in non-root accounts.

---

### Scenario 1.2 - Multi-Account Security for a Growing FinTech
> **Task 1.1:** Multi-account access controls + SCPs

**Business problem:**
A FinTech has 3 teams: Dev, Staging, Prod. They share one AWS account.
A developer accidentally deleted a production RDS instance.
They need hard account separation with centralized billing.

**CloudAdhar architecture:**
- Create an AWS Organization with a Root OU.
- Separate OUs: `Dev-OU`, `Staging-OU`, `Prod-OU`.
- `Prod-OU` SCP: deny `rds:DeleteDBInstance`, `ec2:TerminateInstances`, deny all non-approved Regions.
- IAM Identity Center (SSO): one login, permission sets per OU (DevAccess, ReadOnly, ProdOps).
- AWS Control Tower to enforce guardrails automatically across all accounts.

**Exam trigger words:** 'restrict across all accounts' -> SCP. 'SSO for multiple accounts' -> IAM Identity Center.

**Key exam trap:** SCPs do NOT grant permissions - they only restrict.
You still need an IAM Allow inside the account. SCP = ceiling, IAM = floor.

---

### Scenario 1.3 - E-Commerce Site Under DDoS + SQL Injection
> **Task 1.2:** Secure workloads and applications

**Business problem:**
An e-commerce site on ALB + EC2 is being hit by Layer 7 HTTP floods and SQL injection attempts.
The site goes down for 20 minutes during peak sale events.

**CloudAdhar architecture:**
- Put CloudFront in front of the ALB - CloudFront absorbs floods at the edge.
- Attach AWS WAF to CloudFront: rules for SQL injection, XSS, rate limiting (e.g., 2000 req/5min/IP).
- Enable AWS Shield Standard (free, auto on CloudFront) for Layer 3/4 DDoS protection.
- Shield Advanced (paid) for 24/7 DRT support and cost protection during attacks.
- Move EC2 to private subnets - only ALB has public IP. Remove all direct public access.

**Exam trigger words:** 'DDoS protection' -> Shield. 'Web application firewall / SQL injection / XSS' -> WAF.
'WAF + CloudFront' is the exam's favourite combo for Layer 7 attack protection.

---

### Scenario 1.4 - HIPAA Data Encryption at Rest and in Transit
> **Task 1.3:** Data security controls

**Business problem:**
A healthcare SaaS stores patient records in S3 and RDS.
HIPAA requires encryption everywhere, key audit logs, and key rotation.

**CloudAdhar architecture:**
- S3: SSE-KMS with a Customer Managed Key (CMK). Bucket policy: deny `s3:PutObject` without encryption.
- RDS: enable encryption at creation using KMS CMK. Note: you cannot encrypt an existing unencrypted RDS - you snapshot, copy with encryption, restore.
- Secrets Manager: store DB credentials, enable automatic 30-day rotation.
- ACM: TLS certificate on ALB - all traffic over HTTPS only.
- CloudTrail: data events enabled on the S3 bucket - every GetObject logged.
- KMS key rotation: enable automatic annual rotation on the CMK.

**Exam trap:** SSE-S3 = AWS manages keys (no audit). SSE-KMS = you control + audit the key. HIPAA always wants SSE-KMS.

---

## Domain 2 - Resilient Architectures (26%)

### Scenario 2.1 - Flash Sale: 10x Traffic Spike in 30 Seconds
> **Task 2.1:** Scalable and loosely coupled architectures

**Business problem:**
A fashion retailer runs a flash sale. 50,000 orders hit the checkout API simultaneously.
The checkout service crashes, orders are lost, customers are angry.

**CloudAdhar architecture:**
- Checkout API writes order to SQS queue (Standard) - never drops a message even under load.
- SQS queue feeds a Lambda function (or ASG worker) that processes orders asynchronously.
- Lambda auto-scales to 1000 concurrent executions instantly - no infrastructure to manage.
- Add a DLQ (Dead Letter Queue) on SQS - failed orders go here for review, not lost.
- Frontend ALB + ASG auto-scales on CPU. But the key resilience is the SQS decoupling.
- DynamoDB for order state - on-demand capacity mode handles any write rate.

**Exam trigger words:** 'spiky / burst traffic + don't lose messages' -> SQS decoupling.
'at-least-once processing' -> SQS. 'exactly-once' -> SQS FIFO.

**Solutions Architect insight (from the handbook):**
The handbook calls this the 'Queue-based Load Leveling' pattern.
The producer (checkout) and consumer (order processor) scale independently.
This is exactly the pattern the exam loves for resilience questions.

---

### Scenario 2.2 - RDS Goes Down in Production at 2 AM
> **Task 2.2:** Highly available and fault-tolerant architectures

**Business problem:**
A SaaS product's single RDS MySQL instance crashes. No Multi-AZ. 4-hour recovery.
Customers are down. SLA breach. They ask: how do we never have this again?

**CloudAdhar architecture:**
- Enable RDS Multi-AZ: AWS maintains a synchronous standby in a different AZ.
  Failover is automatic, typically 60-120 seconds, no app code change needed.
- Migrate to Aurora MySQL: sub-10-second failover, 6 copies of data across 3 AZs.
- Add Aurora Read Replicas: offload reporting queries from the primary.
- Enable automated backups: 7-day retention + final snapshot on deletion.
- RDS Proxy: pools connections so Lambda/ECS doesn't exhaust DB connections during scaling.

**Exam trap:** Multi-AZ standby is NOT a read replica - it's a failover target only.
To scale reads, you need a separate Read Replica.

---

### Scenario 2.3 - Disaster Recovery: RTO 15min, RPO 1hr, Moderate Budget
> **Task 2.2:** DR strategies

**Business problem:**
A logistics company runs in us-east-1. Their board demands an RTO of 15 minutes
and RPO of 1 hour after a full regional failure. Budget is moderate.

**CloudAdhar DR architecture - Warm Standby:**
- Primary: full stack in us-east-1 (ALB + ASG EC2 + Aurora Multi-AZ).
- Secondary: scaled-down version in us-west-2 (minimum 1 EC2, Aurora Global secondary).
- Aurora Global DB: async replication lag < 1 second -> RPO easily within 1 hour.
- Route 53: active-passive failover routing, health check on primary ALB.
- On DR trigger: scale up ASG in us-west-2, promote Aurora Global secondary.
- S3 Cross-Region Replication for static assets and config.

**DR strategy comparison (must memorise):**
| Strategy | RTO | RPO | Cost |
|---|---|---|---|
| Backup & Restore | Hours | Hours | Lowest |
| Pilot Light | 10-30 min | Minutes | Low |
| Warm Standby | Minutes | Seconds | Medium |
| Multi-Site Active-Active | Near zero | Near zero | Highest |

**Exam rule:** Exam always gives you RTO/RPO + budget. Match strategy to the tightest RTO/RPO
within the budget. 'Minutes' + 'moderate cost' = Warm Standby.

---

## Domain 3 - High-Performing Architectures (24%)

### Scenario 3.1 - Read-Heavy News Site: DB Can't Keep Up
> **Task 3.3:** High-performing database solutions

**Business problem:**
A news website has 95% reads, 5% writes. The RDS MySQL primary is at 90% CPU.
Queries are timing out during breaking news events.

**CloudAdhar architecture:**
- Add RDS Read Replica(s) in the same Region - route all SELECT queries there.
- Add ElastiCache Redis in front of the most-read articles - cache hit rate > 90%.
- Application: check cache first (cache-aside pattern). On miss: read from replica, populate cache.
- If moving to Aurora: up to 15 read replicas with load balancing via reader endpoint.
- CloudFront: cache the article HTML at edge for anonymous users - zero DB hit.

**Exam trigger words:** 'read-heavy / offload reads' -> Read Replica.
'sub-millisecond latency / session store / leaderboard' -> ElastiCache Redis.
'DynamoDB reads too slow' -> DAX (DynamoDB Accelerator).

---

### Scenario 3.2 - Global SaaS: Users in US, EU, APAC All Complain About Latency
> **Task 3.4:** High-performing and scalable network architectures

**Business problem:**
A project management SaaS has a single US deployment.
EU and APAC users report 400-600ms latency. Churn is increasing.

**CloudAdhar architecture:**
- CloudFront: distribute all static assets globally from 450+ edge locations.
- Route 53 Latency Routing: route API calls to the nearest healthy Region.
- Deploy app stack in us-east-1, eu-west-1, ap-southeast-1.
- Aurora Global Database: primary in us-east-1, read-only secondary clusters in other Regions.
  Global reads served locally; writes go to primary (< 1s replication lag).
- AWS Global Accelerator: static IPs that route traffic over AWS backbone - reduces jitter.

**When to use Global Accelerator vs CloudFront:**
- CloudFront: HTTP/S caching of content at edge (CDN).
- Global Accelerator: non-HTTP (TCP/UDP), gaming, IoT, or when you need fixed static IPs.

---

### Scenario 3.3 - Real-Time IoT Pipeline: 100k Sensors, Zero Data Loss
> **Task 3.5:** High-performing data ingestion and transformation

**Business problem:**
A smart factory has 100,000 IoT sensors sending temperature and pressure every second.
They need: real-time alerting, 90-day queryable history, ML model retraining monthly.

**CloudAdhar architecture:**
- Kinesis Data Streams: ingest all sensor events (ordered, replayable for 7 days).
- Kinesis Data Analytics (Flink): detect anomalies in real time, trigger SNS alert if temp > threshold.
- Kinesis Firehose: buffer and deliver to S3 (Parquet format, partitioned by date/sensor).
- AWS Glue Crawler: auto-catalog the S3 data lake. Athena: ad-hoc SQL queries on history.
- SageMaker: pull from S3 monthly to retrain the anomaly detection model.

**Exam trigger words:** 'real-time streaming ordered data' -> Kinesis Data Streams.
'deliver to S3 / Redshift with no code' -> Kinesis Firehose.
'ad-hoc SQL on S3 with no server' -> Athena.

---

## Domain 4 - Cost-Optimized Architectures (20%)

### Scenario 4.1 - Nightly Batch Job: $8,000/month EC2 Bill
> **Task 4.2:** Cost-optimized compute

**Business problem:**
A data team runs a 3-hour ETL job every night using 50 x m5.2xlarge On-Demand instances.
Monthly EC2 bill: $8,200. The job can tolerate interruptions (it checkpoints to S3).

**CloudAdhar cost fix:**
- Switch to Spot Instances: same m5.2xlarge, up to 90% cheaper = ~$820/month.
- Use a Spot Fleet with multiple instance types (m5.2xlarge, m4.2xlarge, m5a.2xlarge).
  Diversification reduces interruption probability dramatically.
- Enable checkpointing to S3: on Spot interruption, job resumes from last checkpoint.
- EMR on Spot: managed Spark cluster with Spot for core + task nodes, On-Demand for master.
- Saving: ~$7,380/month = $88,560/year from one change.

**Exam trigger words:** 'fault-tolerant / can handle interruption / batch' -> Spot.
'steady 24/7 workload' -> Reserved or Savings Plans. 'flexible family/region' -> Savings Plans.

---

### Scenario 4.2 - S3 Bucket Costing $4k/month: 90% of Objects Never Accessed
> **Task 4.1:** Cost-optimized storage

**Business problem:**
A media company stores 500 TB in S3 Standard. 90% of objects are older than 90 days
and accessed less than once per year. Monthly S3 bill: $11,500.

**CloudAdhar cost fix:**
- S3 Lifecycle Policy:
  - Day 0: S3 Standard (hot, < 30 days)
  - Day 30: Transition to S3 Standard-IA (infrequent access, same durability, 40% cheaper)
  - Day 90: Transition to S3 Glacier Instant Retrieval (ms retrieval, 68% cheaper than Standard)
  - Day 365: Transition to S3 Glacier Deep Archive (lowest cost, 12hr retrieval, 95% cheaper)
- Enable S3 Intelligent-Tiering for objects with unknown access patterns (auto-moves between tiers).
- Estimated saving: 60-70% reduction in storage costs.

**Exam S3 storage class cheat sheet:**
| Class | Use case | Retrieval |
|---|---|---|
| Standard | Hot, frequent access | Instant |
| Standard-IA | Infrequent, kept >= 30 days | Instant |
| One Zone-IA | Infrequent, can lose one AZ | Instant |
| Glacier Instant | Archive, 1x/quarter | Instant |
| Glacier Flexible | Archive, 1x/year | Min - Hours |
| Deep Archive | Compliance, 7yr+ | 12 Hours |
| Intelligent-Tiering | Unknown pattern | Instant |

---

### Scenario 4.3 - NAT Gateway Costing $1,800/month
> **Task 4.4:** Cost-optimized network architectures

**Business problem:**
A company's private EC2 fleet downloads S3 data via NAT Gateway.
NAT Gateway data processing: 18 TB/month at $0.045/GB = $828 data charge + hourly = $1,800/month.

**CloudAdhar cost fix:**
- Replace NAT Gateway S3 traffic with a VPC Gateway Endpoint for S3.
  Gateway Endpoints are FREE - traffic stays inside AWS backbone, no data processing charge.
- For DynamoDB traffic: add a VPC Gateway Endpoint for DynamoDB (also free).
- Keep NAT Gateway only for external internet traffic (OS patches, external API calls).
- S3 Transfer Acceleration: only needed for uploads from outside AWS - not a cost fix for VPC traffic.

**Exam cost trap:** S3 and DynamoDB Gateway Endpoints are FREE.
Interface Endpoints (PrivateLink) cost money. The exam will try to make you choose PrivateLink for S3 - don't.

**Real saving: ~$1,200/month just by adding 2 Gateway Endpoints (5-minute console change).**

---

## CloudAdhar Exam Approach

When you see a scenario question, do this in 30 seconds:

1. **Identify the domain** - is it about security, resilience, performance, or cost?
2. **Spot the trigger words** - see [reference/TRIGGER-WORDS.md](../reference/TRIGGER-WORDS.md)
3. **Eliminate distractors** - 2 options will be obviously wrong, 2 will be close.
4. **Apply the constraint** - the question always has a limiting word: 'cheapest', 'lowest RTO',
   'least operational overhead', 'existing app can't be modified'.
5. **Pick the answer that satisfies the constraint** - not the 'best' answer in a vacuum.

_Understand -> Build -> Practice -> Certify -> Apply_
