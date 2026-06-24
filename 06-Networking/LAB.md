# 06: Networking (VPC, Route 53, CloudFront) - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S3, S8, S9**.

## Goal
Build a 2-AZ VPC with public/private subnets and a private S3 path.

## Steps
1. Create a VPC (10.0.0.0/16) with public + private subnets in 2 AZs.
2. Attach an IGW; add a NAT Gateway in a public subnet.
3. Wire route tables: public -> IGW, private -> NAT.
4. Add an S3 Gateway Endpoint and confirm private `aws s3 ls`.
5. Compare SG (stateful) vs NACL (stateless) by blocking a port.

## Cleanup (avoid charges)
Delete NAT (to stop charges), endpoints, then the VPC.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
