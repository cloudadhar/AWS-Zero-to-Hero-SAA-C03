# Module 05: Storage (S3, EBS, EFS, FSx)

> **AWS Zero-to-Hero (SAA-C03)** - Gangadhar Ure (CloudAdhar)
> Curriculum track: **Storage and data** | Exam area: **Domain 1/2/4** | Difficulty: *** | Study time: 6-8 hrs

## Overview
S3 classes, lifecycle, security & durability; EBS volume types; EFS vs FSx; and data-transfer options. Storage is everywhere on the exam.

**Exam weight signal:** High

## Key Services
- **Amazon S3** - Object storage, 11 9s durability, unlimited scale.
- **S3 Storage Classes** - Standard, IA, One Zone-IA, Intelligent-Tiering, Glacier tiers.
- **EBS** - Block storage for EC2; gp3, io2, st1, sc1.
- **EFS** - Managed NFS, multi-AZ, Linux.
- **FSx** - Windows File Server / Lustre / NetApp ONTAP / OpenZFS.
- **Storage Gateway** - Hybrid on-prem to AWS storage.

### S3 storage classes
| Class | Use case |
|---|---|
| Standard | Hot, frequent access |
| Standard-IA | Infrequent, multi-AZ |
| One Zone-IA | Infrequent, single-AZ, re-creatable |
| Intelligent-Tiering | Unknown/changing patterns |
| Glacier Instant/Flexible/Deep | Archive, minutes to 12 hrs retrieval |

### File storage
| Service | Protocol | Pick when |
|---|---|---|
| EFS | NFS | Linux, multi-AZ shared FS |
| FSx Windows | SMB | Windows shares / AD |
| FSx Lustre | Lustre | HPC / ML, S3-linked |

## Exam Decision Tree
```
Storage choice?
+- Objects over HTTP, any scale          -> S3 (+ lifecycle to Glacier)
+- Block volume for one EC2               -> EBS (gp3/io2)
+- Shared Linux file system, multi-AZ     -> EFS
+- Windows/SMB shares                     -> FSx for Windows
+- HPC / ML scratch linked to S3          -> FSx for Lustre
+- Bridge on-prem to AWS                  -> Storage Gateway
```

## Common Scenarios
| If the question says... | Lean toward... |
|---|---|
| Archive logs, retrieve in 12h, cheapest | S3 Glacier Deep Archive |
| Unknown access pattern | S3 Intelligent-Tiering |
| Shared FS for a Linux fleet | EFS |
| WORM compliance for records | S3 Object Lock + Versioning |
| Static website hosting | S3 static website (+ CloudFront + OAC) |
| Lowest-cost re-creatable cache | S3 One Zone-IA |

## Key Points to Remember
- Block Public Access ON by default - exam loves S3 security.
- Lifecycle + Glacier = the cost-optimisation answer for cold data.
- EFS = multi-AZ Linux; One Zone-IA = single-AZ cheap.
- Encrypt with SSE-KMS when you need audit + key control.

## Learning Outcomes
- Choose object, block, and file storage from access and sharing requirements.
- Select S3 storage classes from access frequency, retrieval time, and resilience needs.
- Protect S3 data with least privilege, encryption, versioning, and Block Public Access.
- Design lifecycle, replication, backup, and recovery controls for stored data.

## Real-World Architecture Walkthrough
Static assets and durable objects live in private S3 buckets and are delivered through CloudFront. EC2 boot and database volumes use EBS, a multi-AZ Linux fleet shares EFS, and Windows workloads use the appropriate FSx file system. Lifecycle rules move older objects to colder S3 storage classes based on business retention and retrieval requirements.

## Official AWS Resources
- [Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
- [Amazon EBS](https://docs.aws.amazon.com/ebs/latest/userguide/what-is-ebs.html)
- [Amazon EFS](https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html)
- [Full official resource index](../docs/reference/AWS-OFFICIAL-RESOURCES.md#module-05---storage)

## CloudAdhar 6-Pillar Lens
Map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it yourself (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Compute (EC2, Lambda, Containers)](../04-Compute/README.md)  |  [Main](../README.md)  |  [Next: Databases (RDS, Aurora, DynamoDB) ->](../06-Database/README.md)
