# 04: Storage (S3, EBS, EFS, FSx) - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S4, S6**.

## Must-Know Bullets
- S3 durability = 11 nines; Standard spans >=3 AZs.
- Lifecycle policies transition objects to cheaper classes / expire them.
- S3 security: Block Public Access, bucket policies, encryption (SSE-S3/SSE-KMS/SSE-C).
- One Zone-IA = single AZ, cheaper, lower availability (re-creatable data).
- Intelligent-Tiering = auto-moves objects, no retrieval fees, unknown patterns.
- EBS gp3 = baseline 3000 IOPS; io2 Block Express = highest IOPS/durability.
- EFS = multi-AZ NFS (Linux); FSx Windows = SMB; FSx Lustre = HPC.
- S3 Object Lock = WORM compliance; Versioning protects against overwrite/delete.

## S3 storage classes
| Class | Use case |
|---|---|
| Standard | Hot, frequent access |
| Standard-IA | Infrequent, multi-AZ |
| One Zone-IA | Infrequent, single-AZ, re-creatable |
| Intelligent-Tiering | Unknown/changing patterns |
| Glacier Instant/Flexible/Deep | Archive, minutes to 12 hrs retrieval |

## One-Line Decision Guide
```
Storage choice?
+- Objects over HTTP, any scale          -> S3 (+ lifecycle to Glacier)
+- Block volume for one EC2               -> EBS (gp3/io2)
+- Shared Linux file system, multi-AZ     -> EFS
+- Windows/SMB shares                     -> FSx for Windows
+- HPC / ML scratch linked to S3          -> FSx for Lustre
+- Bridge on-prem to AWS                  -> Storage Gateway
```
