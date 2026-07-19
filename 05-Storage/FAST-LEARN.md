# 04: Storage (S3, EBS, EFS, FSx) - Fast Learn (45 min)

> CloudAdhar condensed essentials with decision logic.

## Overview
S3 classes, lifecycle, security & durability; EBS volume types; EFS vs FSx; and data-transfer options. Storage is everywhere on the exam.

## Services at a glance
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

## Scenarios -> Answers
| If the question says... | Lean toward... |
|---|---|
| Archive logs, retrieve in 12h, cheapest | S3 Glacier Deep Archive |
| Unknown access pattern | S3 Intelligent-Tiering |
| Shared FS for a Linux fleet | EFS |
| WORM compliance for records | S3 Object Lock + Versioning |
| Static website hosting | S3 static website (+ CloudFront + OAC) |
| Lowest-cost re-creatable cache | S3 One Zone-IA |

## Remember
- Block Public Access ON by default - exam loves S3 security.
- Lifecycle + Glacier = the cost-optimisation answer for cold data.
- EFS = multi-AZ Linux; One Zone-IA = single-AZ cheap.
- Encrypt with SSE-KMS when you need audit + key control.
