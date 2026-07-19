# Challenge 06: Secure Two-AZ VPC

## Objective

Build and validate a two-Availability-Zone VPC with controlled public access, private workload egress, private S3 connectivity, and layered network controls.

## Use

- Amazon VPC and a non-overlapping CIDR plan
- Public and private subnets across two Availability Zones
- Route tables and Internet Gateway
- NAT Gateway or a justified alternative
- Security Groups and Network ACLs
- S3 Gateway Endpoint
- VPC Flow Logs

## Constraints

- Public and private subnet classification must be proven through routing.
- Private workloads must not require public IPv4 addresses.
- Security Groups must be least-privileged.
- The NACL test must show stateless behaviour and return-path considerations.
- The design must address NAT availability and cost.

## Proof of completion

- Architecture diagram and CIDR table
- Route and subnet-association evidence
- Private S3 access without an internet path
- Security Group versus NACL test result
- Flow Logs evidence for accepted and rejected traffic
- NAT design trade-off

## Cleanup targets

Remove NAT Gateways, Elastic IPs, Interface Endpoints, temporary compute, Flow Logs, log groups, and other billable network resources.
