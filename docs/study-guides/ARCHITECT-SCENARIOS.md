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

## Domain 2.4 - Container Platform with Blue/Green and Shared Storage
> **Bonus:** Exam-aligned production pattern from CloudAdhar

**Business problem:**
A multi-tier application runs on containers and needs secure access, zero-downtime
releases, shared storage, and private network access across multiple AZs.
The app needs to serve HTTP and TCP workloads, and the database must survive AZ loss.

**CloudAdhar architecture:**
- **Identity:** AWS IAM Identity Center + AWS Directory Service for workforce access.
  Operators use role-based permission sets; app services use IAM roles, not keys.
- **Compute:** Amazon EKS for container orchestration, with AWS Fargate for serverless
  pods and Amazon ECS/EC2 Auto Scaling for workers that need dedicated compute.
- **Load Balancing:** Application Load Balancer for HTTP/S traffic and Network Load
  Balancer for TCP/UDP workloads.
- **Zero-downtime release:** Blue/Green using ALB target groups or Route 53 weighted
  routing. New version goes to the green target group first; rollback is a traffic switch.
- **Data:** Amazon RDS PostgreSQL Multi-AZ or Amazon Aurora with read replicas.
- **Shared storage:** Amazon EFS for shared files across pods/instances.
- **Secrets:** AWS Secrets Manager for database credentials and application secrets.
- **Security:** AWS WAF on ALB for Layer 7 attacks, AWS Shield for DDoS protection.
- **Visibility:** Amazon CloudWatch, Amazon Managed Service for Prometheus, and
  Amazon Managed Grafana for metrics and dashboards.

**Exam alignment (Domain 2 - Resilience):**
- Blue/Green via ALB target groups = zero-downtime deployment.
- EKS or ECS on Fargate = less operational overhead / serverless containers.
- EFS = shared storage across AZs and replicas.
- RDS Multi-AZ = automatic failover. NLB = Layer 4. ALB = Layer 7.

**Exam trigger words:** 'zero-downtime deployment' -> Blue/Green + ALB.
'shared storage for containers' -> EFS. 'private subnets + least privilege' -> SGs + IAM roles.
'DDoS and SQL injection' -> Shield + WAF.

**Real-world note:** Route 53 weighted routing can switch an entire stack between blue
and green environments if the question asks for DNS-level traffic shifting.

---

## Domain 3 - High-Performing Architectures (24%)

### Scenario 3.4 - Amazon Keyspaces for Cassandra-Style Workloads (BONUS)
> **Task 3.3:** High-performing database solutions + NoSQL design

**Business problem:**
A SaaS needs a managed Cassandra-compatible database for time-series metrics and
write-heavy ingestion. The application uses Cassandra query patterns, but the team
doesn't want to manage EC2 nodes or replication manually.

**CloudAdhar architecture:**
- Use **Amazon Keyspaces (for Apache Cassandra)** when the question says Cassandra
  data model, wide-column tables, or Cassandra-compatible drivers on AWS.
- Partition by `device_id + date`, cluster by timestamp for efficient time-series queries.
- Use **DynamoDB** if the requirement is simpler key-value access, massive scale, and
  TTL-based item expiry.
- Use **Amazon ElastiCache Redis** for hot aggregates, counters, or session-like reads.
- Use **CloudWatch** and **Amazon Managed Service for Prometheus/Grafana** for metrics
  visibility and alerting.

**Exam alignment (Domain 3 - Performance):**
- Cassandra-compatible workload on AWS → Amazon Keyspaces.
- Simple serverless NoSQL at scale → DynamoDB.
- Hot-cache / sub-ms latency → ElastiCache Redis.

**Exam trigger words:** 'Cassandra-compatible on AWS' -> Amazon Keyspaces.
'time-series with high write throughput' -> DynamoDB or Keyspaces depending on the query
model. 'session store / leaderboard' -> Redis.

**Why not self-managed Cassandra on EC2?**
The exam usually prefers managed services when operational overhead is a factor.
Amazon Keyspaces keeps the Cassandra model without managing nodes, patching, or
replication yourself.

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

### Scenario 4.4 - Multi-Region Kubernetes + EKS Cost Optimization (BONUS)
> **Task 4.2 + 4.4:** Cost-optimized compute + network

**Business problem:**
Company runs EKS clusters in us-east-1, eu-west-1, ap-southeast-1.
Monthly AWS bill for compute: $45k (6-month Reserved Instances already purchased).
Traffic is 70% to us-east-1, 20% to eu-west-1, 10% to ap-southeast-1.
Most workloads are fault-tolerant batch processing + web services.

**CloudAdhar cost optimization:**
- **Compute:** Use Spot instances for 80% of worker nodes (up to 90% savings vs On-Demand).
  - Primary Region (us-east-1): 1x On-Demand master, 10x Spot workers.
  - Secondary Regions: 1x On-Demand master, 5x Spot workers (lower traffic = smaller clusters).
- **Node Selection:** Mix instance types (t3.xlarge, t3a.xlarge, m5.xlarge) - Spot is more available.
- **Scaling:** Cluster Autoscaler scales up Spot nodes first. If Spot unavailable, Spot Interruption Handler
  gracefully drains pods before node termination.
- **Network:** Use VPC Gateway Endpoint for S3 (data-heavy logs). No NAT Gateway charges.
- **Storage:** EBS gp3 instead of gp2 (30% cheaper, faster). EFS with Intelligent-Tiering.
- **Database:** RDS Single-AZ in secondary Regions (not Multi-AZ). Multi-AZ only in primary.
  Use Aurora Global DB read replicas (secondary Regions pay no data transfer for cross-region).

**Monthly cost impact:**
- Spot for 70% of compute: saves $28k/month.
- Single-AZ RDS in secondaries: saves $4k/month.
- Gateway Endpoint vs NAT: saves $1.2k/month.
**Total: $45k -> $12k/month (73% reduction!).**

**Exam alignment:**
- 'Minimize cost for batch workloads' -> Spot Instances.
- 'Multi-region low-cost' -> Single-AZ in secondary + Aurora Global (read-only replicas free cross-region).
- 'Kubernetes on AWS with cost control' -> EKS on Spot + Cluster Autoscaler.

---

## Domain 1.5 - EKS Cluster Security + Directory Service (BONUS)
> **Task 1.1:** Secure EKS workload access + enterprise identity

**Business problem:**
Enterprise has 200+ developers across 10 teams. They all need access to Kubernetes clusters.
Current: everyone gets kubeconfig + AWS CLI keys - chaos for audit + rotation.
New requirement: LDAP/AD-based access, team-level RBAC, zero key sharing.

**CloudAdhar security architecture:**
- **AWS Directory Service (Managed AD):** Sync enterprise LDAP/Active Directory.
  Provides managed Microsoft AD or Simple AD for 200 users = $300-800/month.
- **IAM Identity Center (AWS SSO):** Federate to Directory Service.
  Single sign-on portal. Permission sets per team (DevTeam, QATeam, ProdOps).
- **EKS RBAC Integration:** Map IAM roles to Kubernetes RBAC via IRSA (IAM Roles for Service Accounts).
  - Create IAM role per team with access to specific K8s namespaces.
  - Kubernetes ServiceAccount assumes that IAM role via OIDC provider (EKS built-in).
  - Pods authenticate to AWS services without keys (same as EC2 IAM instance profiles).
- **kubectl Access:** Developer logs in via SSO portal -> gets temporary AWS credentials.
  AWS CLI auto-generates kubeconfig with MFA. Credentials rotate hourly.
- **Audit:** CloudTrail logs all EKS API calls. AWS Config tracks RBAC changes.

**Exam trigger words:**
- 'enterprise directory + AWS' -> Directory Service.
- 'single sign-on + multiple services' -> IAM Identity Center.
- 'Pod needs AWS permissions' -> IRSA (IAM Roles for Service Accounts).
- 'no keys in pods / pod assumes role' -> IRSA (similar to EC2 instance profiles).

**Real-world production additions:**
- Network Policy (Cilium on EKS): only allow inter-pod traffic between namespaces that explicitly allow it.
- Pod Security Policy: enforce no-root containers, read-only filesystems, drop dangerous capabilities.
- Secrets Manager integration: pods fetch DB credentials from Secrets Manager (rotated automatically).
- ECR Private Registry: all container images scanned for CVEs on push. IAM role controls who can push.

---

## Domain 2.5 - EFS for Shared Storage + Container Persistence (BONUS)
> **Task 2.1:** Highly available shared storage for containers

**Business problem:**
Multi-pod deployment on EKS needs to write logs/data to shared storage.
Pods are scheduled across 3 AZs. EBS volumes can't be shared (one pod at a time).
Also need: auto-scaling pod replicas with data available to all replicas.

**CloudAdhar architecture:**
- **EFS (Elastic File System):** NFS 4.1 file system across 3 AZs.
  - Create one EFS, mount targets in each AZ's private subnet.
  - All pods (regardless of AZ) mount the same EFS via CSI driver.
  - EFS Inodes scale automatically, no pre-provisioning.
- **Fargate Pods:** If using Fargate (serverless Kubernetes), pods auto-mount EFS volumes.
  No EC2 instance management - Fargate handles it.
- **Persistence:** Logs written to /data/logs on EFS. Pod dies, recreated pod sees same data.
- **S3 for Archive:** Run periodic job (CronJob) to copy EFS logs to S3, move to Glacier after 90 days.
- **Monitoring:** CloudWatch monitor EFS Throughput, IOPS, Burst Credits.

**Exam trigger words:**
- 'shared storage for Kubernetes pods' -> EFS.
- 'pod data persistence across restarts' -> EFS or PersistentVolume.
- 'no ops, managed Kubernetes' -> EKS on Fargate + EFS.

**When NOT to use EFS:**
- Single pod, single AZ -> use EBS volume (faster, cheaper).
- High-frequency random I/O (database) -> use EBS gp3 or io1.
- Temporary scratch space -> use emptyDir (local pod storage, no persistence).

---

## Domain 1 - From the Field: Real Security Architectures (Gangadhar Ure)

### Scenario 1.6 - OIDC Federation for External CI/CD
> **Task 1.1:** Secure access to AWS resources | *Source: external CI/CD pattern*

**Business problem:**
An external CI/CD system needs to deploy to AWS without storing long-lived access keys.
The current setup uses static IAM user keys in secrets, which is a security risk.
A compromised key would grant broad access to production resources.

**CloudAdhar architecture fix:**
- Configure the external identity provider as an **OIDC provider** in IAM.
- Create an **IAM role** with a trust policy that allows `sts:AssumeRoleWithWebIdentity`.
- Use short-lived AWS STS credentials instead of static IAM user keys.
- Scope the role to the minimum required permissions for the pipeline.
- Apply least privilege and keep the trust policy as narrow as possible.

**Exam alignment:**
- 'External system needs AWS access without long-lived credentials' → OIDC + IAM role.
- 'Web identity federation' on the exam = OIDC + STS `AssumeRoleWithWebIdentity`.
- Same pattern applies to EKS pods (IRSA) and any other web identity use case.

**Exam trigger words:** 'no long-lived credentials / external system assumes role' → OIDC identity provider.
'temporary credentials for external system' → STS AssumeRoleWithWebIdentity.

**Key exam trap:** Storing AWS keys in secrets = wrong. OIDC role = right.
The exam will offer both — pick OIDC every time for external access from a trusted IdP.

---

### Scenario 1.7 - AWS Cognito for Application SSO (Volkswagen Pattern)
> **Task 1.1 + 1.2:** Secure app access + identity federation | *Source: Volkswagen production*

**Business problem:**
An enterprise application suite has multiple internal apps and needs one login,
LDAP/AD integration, MFA, audit trail, and no per-app user management.

**CloudAdhar architecture (Volkswagen production):**
- **Cognito User Pool:** Acts as the identity store + IdP. Federate with corporate AD
  via SAML or OIDC. Users log in with corporate credentials and receive JWT tokens.
- **Cognito Identity Pool:** Exchanges JWT for temporary AWS credentials (STS).
  Used when apps need direct AWS access from the browser or mobile app.
- **SAML 2.0 integration:** Cognito can federate enterprise apps and centralize login.
- **MFA:** Enforce TOTP MFA at the user-pool level — applies to all apps automatically.
- **Audit:** CloudTrail logs every Cognito authentication event.

**Cognito quick reference (must-know for exam):**
| Feature | User Pool | Identity Pool |
|---|---|---|
| Purpose | Auth / identity store | AWS credential vending |
| Output | JWT token | Temporary AWS creds (STS) |
| Use case | App login, SSO, SAML | S3 access from mobile/web app |
| Federation | Google, SAML, OIDC | User Pool, SAML, Social |

**Exam trigger words:** 'mobile/web app user login' → Cognito User Pool.
'app users need AWS service access' → Cognito Identity Pool.
'SSO for enterprise apps with AD' → Cognito + SAML federation.

**Exam trap:** Cognito ≠ IAM Identity Center. Cognito = for your application's end users.
IAM Identity Center = for your AWS account admin access. Different tools, different purpose.

---

### Scenario 1.8 - SSM Session Manager: Kill the Bastion Host
> **Task 1.2:** Secure workloads | *Source: Accenture + Wolters Kluwer production*

**Business problem:**
Ops team SSHs into 50+ EC2 instances via a bastion host in a public subnet.
Bastion has port 22 open to the internet. Every developer has their own SSH key.
Audit requirement: log every command run on prod servers. Current setup: no audit trail.

**CloudAdhar architecture:**
- **Delete the bastion host. Close port 22 on all security groups.**
- Install SSM Agent on all EC2 instances (pre-installed on Amazon Linux 2/2023).
- Attach `AmazonSSMManagedInstanceCore` IAM role to all EC2s.
- Developers use `aws ssm start-session --target i-xxxxxx` — browser or CLI.
  No SSH keys, no open ports, no bastion. Access goes through AWS SSM endpoints.
- **Audit:** Every session logged to S3 + CloudWatch Logs automatically.
  CloudTrail logs who started each session (IAM identity, timestamp, commands).
- **Patch Management:** SSM Patch Manager applies OS patches on schedule — no SSH needed.
- **Run Command:** SSM Run Command executes scripts across 100+ instances simultaneously.

**Exam trigger words:** 'secure EC2 access without SSH / no bastion / audit commands'
→ SSM Session Manager. 'patch EC2 at scale' → SSM Patch Manager.
'run script on many EC2s' → SSM Run Command.

**Key exam trap:** Some options offer 'bastion host in public subnet' as an answer.
SSM Session Manager is always preferred: fewer attack surfaces, built-in audit, no key management.

---

## Domain 2 - From the Field: Blue/Green + Migration Resilience

### Scenario 2.7 - Blue/Green on ECS + ALB
> **Task 2.1 + 2.2:** Scalable + fault-tolerant | *Source: generic exam pattern*

**Business problem:**
SaaS platform serves global enterprise customers (Oil & Gas, Chemicals, Energy).
Monthly releases cause 5-10 minute downtime. Customers in EU timezone affected.
Need: zero-downtime deployments with instant rollback capability.

**CloudAdhar production architecture (Wolters Kluwer):**
- ECS Service with 2 target groups registered to one ALB (Blue = current, Green = new).
- Deploy new version to Green ECS service (traffic weight: Blue=100%, Green=0%).
- Run smoke tests against Green target group directly (health check endpoint).
- Shift traffic: Blue=10%, Green=90% → wait → Blue=0%, Green=100%.
- If errors detected: flip back to Blue=100% instantly (< 10 seconds, no redeploy).
- The traffic shift can be performed by switching the ALB target group or by using
  Route 53 weighted routing at the DNS layer.
- Combined with RDS Multi-AZ (DB is always HA) and versioned config for rollback safety.

**When to use which zero-downtime strategy:**
| Strategy | Rollback speed | Cost | Best for |
|---|---|---|---|
| Blue/Green | Instant (traffic switch) | 2x resources temporarily | ECS, Lambda, Beanstalk |
| Rolling | Minutes (redeploy old) | 1x resources | EC2 ASG, EKS |
| Canary | Instant (shift back) | 2x temporarily | Progressive risk reduction |
| Immutable | Minutes | 2x temporarily | EC2 Beanstalk |

**Exam trigger words:** 'zero downtime + instant rollback' → Blue/Green.
'gradual traffic shift + monitor' → Canary. 'least cost zero-downtime' → Rolling.

**Real-world addition:** Route 53 weighted routing can also implement Blue/Green
at DNS level for entire-stack switches (not just ECS).

---

## Domain 3 - From the Field: Hybrid Connectivity

### Scenario 3.6 - On-Premises to AWS: Direct Connect with VPN Failover
> **Task 3.4:** High-performing and scalable network architectures | *Source: AWS hybrid pattern*

**Business problem:**
A company has on-premises applications that must access AWS privately with low latency.
They need a dedicated connection for production, but also want a backup path if the
direct circuit fails. DNS must resolve both on-prem and AWS names cleanly.

**CloudAdhar architecture:**
- **AWS Direct Connect** for the primary low-latency private connection.
- **Site-to-Site VPN** as the backup path if Direct Connect goes down.
- **Transit Gateway** to connect multiple VPCs and the on-prem network centrally.
- **Route 53 Resolver endpoints** for hybrid DNS resolution between on-prem and AWS.
- **VPC private subnets** for application and database tiers; public subnets only for
  public load balancers and other internet-facing components.
- **Security groups** and route tables to control traffic flow end-to-end.
- **PrivateLink/VPC endpoints** for private access to AWS services where appropriate.

**Exam alignment (Domain 3 - Network):**
- Dedicated hybrid connectivity → Direct Connect.
- Backup connectivity → VPN.
- Multi-VPC hub-and-spoke → Transit Gateway.
- DNS resolution across hybrid environments → Route 53 Resolver endpoints.

**Exam trigger words:** 'private line / low latency / dedicated connectivity'
→ Direct Connect. 'backup if dedicated line fails' → VPN. 'multiple VPCs and on-prem'
→ Transit Gateway.

---

## Domain 4 - From the Field: Real Cost Wins

### Scenario 4.5 - RDS SQL Server → Aurora MySQL Migration (Pitney Bowes)
> **Task 4.1 + 4.2:** Cost-optimized database | *Source: Pitney Bowes production*

**Business problem:**
Company runs 6 x RDS SQL Server Enterprise instances (Multi-AZ).
SQL Server license cost via AWS: ~$15,000/month on top of EC2 costs.
Performance issues: single-AZ failover takes 3-4 minutes. Read queries impact OLTP.
Goal: cut licensing cost, improve failover, add read scaling.

**CloudAdhar migration (Pitney Bowes pattern):**
- **Assessment:** AWS Schema Conversion Tool (SCT) to identify incompatible SQL Server
  stored procedures, functions, data types. SCT converts ~80%, manual work for the rest.
- **Migration:** AWS DMS (Database Migration Service) in Full Load + CDC mode.
  CDC = Change Data Capture: captures inserts/updates/deletes during migration (zero downtime).
- **Target:** Aurora MySQL (Multi-AZ by default, 6 copies across 3 AZs).
- **Cutover:** When DMS lag < 1 second, update app connection string to Aurora endpoint.
  Failover with Aurora: < 30 seconds (vs 3-4 minutes with SQL Server Multi-AZ).
- **Add Read Replicas:** Aurora reader endpoint auto load-balances across up to 15 replicas.
- **Result:** Licensing eliminated, failover 6x faster, read scaling added.

**Exam alignment:**
- 'Migrate on-prem Oracle/SQL Server to AWS with minimal downtime' → DMS + SCT.
- 'Eliminate licensing cost' → move from commercial DB to Aurora (BYOL removed).
- 'Heterogeneous DB migration (Oracle → Aurora)' → SCT first, then DMS.
- 'Homogeneous migration (MySQL → Aurora MySQL)' → DMS only (no SCT needed).

**Exam trigger words:** 'lift database to AWS / minimal downtime' → DMS.
'convert schema Oracle/SQL Server → Aurora' → Schema Conversion Tool (SCT).
'continuous replication during migration' → DMS CDC mode.

---

## Domain 4 - From AWS Solutions: Instance Scheduler Pattern

### Scenario 4.6 - EC2 + RDS Running 24/7: $14k/month Wasted on Dev/Test
> **Task 4.2:** Cost-optimized compute | *Source: aws-solutions/instance-scheduler-on-aws*

**Business problem:**
A company has 80 dev/test EC2 instances and 15 RDS databases running 24/7.
Dev team works Mon-Fri 9 AM to 6 PM. Instances idle for 128 hours every week.
Monthly bill: $14,000. At least $8,500 of that is pure overnight/weekend waste.

**CloudAdhar architecture (Instance Scheduler pattern):**
- **EventBridge Scheduler:** Cron rules fire at 6 PM (stop) and 9 AM (start) on weekdays.
  Separate rules for each timezone (APAC/EU/US teams have different hours).
- **Lambda Function:** EventBridge triggers Lambda, which calls `ec2:StopInstances`
  and `rds:StopDBInstance` on all tagged resources.
- **DynamoDB:** Stores schedule config (schedule name, start/stop times, timezone,
  enabled flag). Lambda reads from DynamoDB - change schedule without redeploying.
- **Resource Tagging:** EC2/RDS tagged `scheduler:schedule = dev-hours`.
  Lambda filters by tag - no hardcoded instance IDs.
- **Cross-Account:** Hub account runs the scheduler. IAM cross-account roles
  allow Lambda to start/stop resources in spoke accounts (multi-account orgs).
- **Override:** Developer can set `scheduler:override = skip-stop` tag on their
  instance to keep it running during a late-night deployment.

**Monthly saving calculation:**
- Dev hours: 9 AM - 6 PM Mon-Fri = 45 hrs/week ON, 123 hrs/week OFF.
- Before: 168 hrs/week billed. After: 45 hrs/week billed = **73% cost reduction**.
- $14,000 → $3,780/month = **$10,220 saved/month, $122,640/year**.

**Exam alignment (Domain 4 - Cost):**
- 'Automatically stop non-prod instances on schedule' → EventBridge + Lambda.
- 'Store dynamic config for Lambda' → DynamoDB (not SSM Parameter Store for structured data).
- 'Tag-based resource management' → Tags on EC2/RDS, Lambda filters by tag.
- 'Cross-account automation' → IAM cross-account role assumed by Lambda.

**Exam trigger words:** 'reduce cost of dev/test / instances not needed at night'
→ EventBridge scheduled rules + Lambda. 'no instances running when nobody is working'
→ same pattern. Never use EC2 Instance Stop as the answer; always Lambda + schedule.

---

## Domain 1 - From AWS Solutions: Automated Security Response Pattern

### Scenario 1.9 - 200 Security Hub Findings, Team Has 3 Days to Fix Them All
> **Task 1.2:** Automate security response | *Source: aws-solutions/automated-security-response-on-aws*

**Business problem:**
Security Hub shows 200+ critical findings: open S3 buckets, disabled CloudTrail,
unrestricted security groups, unrotated IAM keys, VPC Flow Logs not enabled.
Security team has 2 people. Manual remediation takes 3 weeks. New findings arrive daily.
Compliance audit is in 2 weeks (NIST 800-53 + AWS FSBP standards).

**CloudAdhar architecture (Automated Security Response pattern):**
- **Security Hub:** Aggregates findings from GuardDuty, Inspector, Config, Macie, IAM AA.
  Normalizes findings into ASFF (Amazon Security Finding Format).
- **EventBridge Rule:** Triggers on Security Hub finding events filtered by severity=CRITICAL.
  Pattern: `{source: [aws.securityhub], detail-type: [Security Hub Findings - Imported]}`
- **Step Functions Orchestrator:** Routes findings by control ID to the right SSM document.
  State machine: Parse finding → identify resource type → select SSM runbook → execute → update finding.
- **SSM Automation Documents (Runbooks):** One per finding type:
  - `S3.2 finding` → SSM doc: `aws:runCommand` → `s3:PutBucketPublicAccessBlock`
  - `CloudTrail.1 finding` → SSM doc: enable CloudTrail logging in the affected account
  - `EC2.18 finding` → SSM doc: remove 0.0.0.0/0 inbound rules from security groups
  - `IAM.3 finding` → SSM doc: disable unused IAM access key
  - `VPC.9 finding` → SSM doc: enable VPC Flow Logs to CloudWatch
- **Cross-account IAM Roles:** Hub account Step Functions assumes member account
  remediation roles to execute SSM documents across all accounts in the org.
- **Finding Update:** After remediation, Lambda calls `BatchUpdateFindings`
  to mark Security Hub finding as RESOLVED with a note.

**AWS services chain (exam must-know):**
Security Hub → EventBridge → Step Functions → SSM Automation → IAM cross-account role → Resource fixed

**Exam alignment (Domain 1 - Security):**
- 'Aggregate security findings from multiple services' → Security Hub.
- 'Auto-remediate security findings' → EventBridge + Lambda/Step Functions + SSM.
- 'Run automation against EC2/resources without SSH' → SSM Automation (not Run Command).
- 'Cross-account security enforcement' → IAM cross-account role from hub.

**Exam trigger words:** 'centralize security findings' → Security Hub.
'automatically remediate on finding' → EventBridge rule on Security Hub event.
'run SSM document on resource' → SSM Automation. 'no manual intervention' → same chain.

**Shared Responsibility reminder (Solutions Architect Handbook Ch. 8):**
AWS secures the cloud (hardware, hypervisor, network). YOU secure what's in the cloud:
OS patches, app code, IAM, encryption, VPC rules, S3 bucket policies. This is
exactly what Security Hub checks — the customer's half of the responsibility model.

---

## Domain 2 - From AWS Solutions: Multi-Account Quota Monitoring

### Scenario 2.8 - Service Quota Breach at 2 AM Took Production Down
> **Task 2.2:** Resilient multi-account architecture | *Source: aws-solutions/quota-monitor-for-aws*

**Business problem:**
Company hit the Lambda concurrent executions limit (1,000 default) during a marketing
campaign at 2 AM. New Lambda invocations throttled → queue backed up → users got errors.
No one knew the limit was being approached. By the time on-call responded: 45 min outage.

**CloudAdhar architecture (Quota Monitor hub-spoke pattern):**
- **Spoke Accounts (each monitored AWS account):**
  - Trusted Advisor checks refresh every 5 minutes for TA-supported quotas.
  - AWS Service Quotas API polled by CloudWatch scheduled Lambda for all quotas.
  - Quota usage events published to **EventBridge** with utilization percentage.
- **Hub Account (central monitoring):**
  - EventBridge bus receives all spoke quota events via cross-account event routing.
  - Lambda processes events: filters usage > 80% → publishes to SNS WARN topic.
  - Lambda filters usage > 95% → publishes to SNS CRITICAL topic.
  - **DynamoDB:** Stores historical quota usage per service/region/account.
    Enables trend analysis: 'Lambda concurrency growing 15%/week → will hit limit in 3 days'.
- **Notifications:** SNS → email + Slack (Lambda webhook) for WARN and CRITICAL.
- **AWS Organizations + StackSets:** Spoke templates auto-deployed to all accounts
  in targeted OUs via CloudFormation StackSets. New account gets monitoring automatically.
- **Quota Increase:** On CRITICAL alert, team requests quota increase via Service Quotas API.
  Some quotas (e.g., Lambda concurrency) support automated quota increase requests.

**Exam alignment (Domain 2 - Resilience + Domain 1 - Security):**
- 'Monitor resource limits across multiple accounts' → Trusted Advisor + Service Quotas.
- 'Alert when approaching limits' → CloudWatch Alarm → SNS.
- 'Deploy solution to all org accounts automatically' → CloudFormation StackSets.
- 'Cross-account event aggregation' → EventBridge cross-account event bus.
- 'Trend analysis on usage data' → DynamoDB time-series + Lambda.

**Exam trigger words:** 'proactively prevent service limit breaches' → Trusted Advisor.
'send quota events to central account' → EventBridge cross-account bus.
'auto-deploy monitoring to new accounts in org' → CloudFormation StackSets.

---

## Domain 2 - From Handbook: SNS Fan-Out → SQS Pattern (Ch. 6 Pub/Sub)

### Scenario 2.9 - One Event Must Trigger Multiple Independent Downstream Systems
> **Task 2.1:** Loosely coupled scalable architecture | *Source: Solutions Architect Handbook Ch.6 Pub/Sub*

**Business problem:**
E-commerce order placed → 5 things must happen simultaneously:
1. Send confirmation email to customer
2. Deduct inventory from warehouse system
3. Notify fraud detection service
4. Trigger analytics pipeline
5. Notify logistics partner API

**Wrong approach (tightly coupled - sequential):**
Lambda calls Email API → Inventory API → Fraud API → Analytics API → Logistics API in sequence.
If Logistics API is slow (3s), all 5 steps add up to 15s. If any one fails, the chain breaks.

**CloudAdhar architecture (SNS Fan-Out, Handbook Ch.6 Pub/Sub model):**
- Order service publishes ONE message to **SNS topic** `order-placed`.
- SNS fans out to 5 independent **SQS queues** (one per downstream system).
- Each SQS queue has its own **Lambda consumer** processing at its own rate.
- Email Lambda: processes instantly, SQS retention 1 day.
- Inventory Lambda: idempotent, SQS FIFO for order guarantee.
- Fraud Lambda: may take 30s, visibility timeout = 60s.
- Analytics Lambda: batches 100 messages at a time (BatchSize=100).
- Logistics Lambda: has DLQ → failed deliveries go to DLQ for retry.
- **Result:** If Logistics is slow, it does NOT affect Email. Each consumer scales independently.
- **S3 trigger variant (from handbook example):** S3 `s3:ObjectCreated` → SNS → [SQS, Lambda, Email]
  Same fan-out pattern. Used for image processing pipelines.

**SNS vs SQS - exam must-know:**
| | SNS | SQS |
|---|---|---|
| Model | Push (fan-out to many) | Pull (one consumer group) |
| Persistence | No (fire and forget) | Yes (up to 14 days) |
| Consumers | Many simultaneous | One consumer group |
| Use case | Fan-out, notify many | Decouple, buffer, retry |

**Exam trigger words:** 'one event → multiple systems simultaneously' → SNS fan-out.
'order of messages matters + exactly once' → SQS FIFO.
'message must not be lost if consumer is down' → SQS (not SNS alone).
'SNS + SQS together' → fan-out pattern = most resilient combo.

---

## Domain 3 - From Handbook: Stateless Architecture + ElastiCache Session Store (Ch. 6)

### Scenario 3.5 - Stateful App Can't Scale: Sticky Sessions Causing Uneven Load
> **Task 3.1:** High-performing compute + **Task 3.3:** High-performing database | *Source: Handbook Ch.6*

**Business problem:**
A financial portal stores user sessions in-memory on EC2 servers.
ALB uses sticky sessions (session affinity) to route each user to the same server.
During market open (9:30 AM), some EC2s are at 100% CPU, others at 20%.
Scaling up adds new EC2s but sticky sessions mean new users go there, not overflow from hot servers.
One EC2 crash = all users on that server lose their session (logout).

**CloudAdhar fix (Handbook Ch. 6 stateless architecture pattern):**
- **Externalize the session store:** Remove session from EC2 memory → move to **ElastiCache Redis**.
  Each EC2 reads/writes session by session ID stored in browser cookie.
  Any EC2 can serve any user → ALB can use round-robin (no sticky sessions needed).
- **ElastiCache Redis (Multi-AZ):** In-memory, sub-millisecond reads, TTL on sessions.
  If EC2 crashes: user hits any other EC2, reads session from Redis → seamless.
- **ALB without sticky sessions:** Load evenly distributed, new EC2s from ASG immediately
  carry full traffic load. Horizontal scaling now works correctly.
- **DynamoDB as alternative:** If session data > Redis sweet spot, use DynamoDB
  on-demand (also sub-10ms reads via DAX accelerator).

**Exam alignment (Domain 3 - Performance):**
- 'Sub-millisecond latency session store / leaderboard / counter' → ElastiCache Redis.
- 'Remove sticky sessions to enable proper horizontal scaling' → externalize to Redis.
- 'Shared session state for stateless app' → ElastiCache (Redis preferred) or DynamoDB.

**Memcached vs Redis (must-know):**
| Feature | Memcached | Redis |
|---|---|---|
| Data structures | Simple key-value | Rich (lists, sets, sorted sets, hashes) |
| Persistence | No | Yes (snapshot + AOF) |
| Multi-AZ failover | No | Yes |
| Pub/Sub | No | Yes |
| Use cases | Simple caching | Sessions, leaderboards, queues, pub/sub |

**Exam trap:** Memcached = simple, no persistence, no HA. Redis = sessions, sorted sets, HA.
The exam question will say 'leaderboard / gaming score / session store' → Redis.
'Simple object caching, multi-threaded, horizontal scale' → Memcached.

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
