# 03: Compute (EC2, Lambda, Containers) - Hands-On Lab

> The CloudAdhar way: build every concept yourself, hands-on. Session **S4, S10, S11**.

## Goal
Build a self-healing, load-balanced web tier across two AZs.

## Steps
1. Create a launch template (Amazon Linux + user-data installing httpd).
2. Create an ASG (min 2, max 4) across two AZs.
3. Put an ALB in front; target group health check on '/'.
4. Terminate one instance and watch the ASG replace it.
5. Add a target-tracking policy at 50% CPU and load-test it.

## Cleanup (avoid charges)
Delete ALB, ASG, launch template, and any leftover instances.

## Deliverable
- Screenshot the working result and (where relevant) push IaC/notes to your GitHub.
- Note one Well-Architected trade-off you made.
