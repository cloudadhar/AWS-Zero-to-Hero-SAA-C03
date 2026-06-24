# 04: Storage (S3, EBS, EFS, FSx) - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S4, S6**.

## Goal
Host a static site on S3 and prove lifecycle + security.

## Steps
1. Create a bucket, upload an index.html, enable static website hosting.
2. Keep Block Public Access ON; serve via CloudFront + Origin Access Control.
3. Enable Versioning; overwrite the file and restore a previous version.
4. Add a lifecycle rule: Standard -> Standard-IA (30d) -> Glacier (90d).
5. Enable SSE-KMS and confirm new objects are encrypted.

## Cleanup (avoid charges)
Empty + delete the bucket and CloudFront distribution.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
