# Module 04: Storage (S3, EBS, EFS, FSx)

> **AWS Zero-to-Hero (SAA-C03)** - CloudAdhar Weekend Batch | TrainWithShubham x CloudAdhar  
> Live session(s): **S4, S6** | Exam area: **Domain 1/2/4** | Difficulty: *** | Study time: 6-8 hrs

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

## CloudAdhar 6-Pillar Lens
In class we map this module to the Well-Architected pillars - ask *why, when, where, how* for every service, then build it live (see **LAB.md**).

## Files in this module
- `README.md` - this comprehensive guide
- `ULTRA-FAST-LEARN.md` - 15-minute cram bullets
- `FAST-LEARN.md` - 45-minute condensed essentials
- `DIAGRAMS.md` - architecture diagrams (Mermaid)
- `PRACTICE-QUESTIONS.md` - exam-style questions + explanations
- `LAB.md` - the hands-on lab for this module

---
[<- Previous: Compute (EC2, Lambda, Containers)](../03-Compute/README.md)  |  [Main](../README.md)  |  [Next: Databases (RDS, Aurora, DynamoDB) ->](../05-Database/README.md)
