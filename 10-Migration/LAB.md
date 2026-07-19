# Challenge 10: Recovery and Hybrid Architecture

## Objective

Design and validate a recovery approach that meets stated RTO and RPO targets while comparing suitable hybrid connectivity options.

## Use

- AWS Backup
- Cross-Region snapshots or replication
- Amazon Route 53 failover routing
- A pilot-light, warm-standby, or backup-and-restore pattern
- Site-to-Site VPN, Direct Connect, or Transit Gateway in the design

## Constraints

- RTO and RPO must be measurable and justified.
- The recovery design must identify dependencies and failback considerations.
- Connectivity choices must address cost, setup time, bandwidth, and resilience.
- Public documentation must not expose network or account identifiers.

## Proof of completion

- Primary and recovery architecture diagram
- RTO/RPO table
- Backup or replication evidence
- Tabletop or controlled failover result
- Hybrid connectivity decision matrix
- Recovery runbook focused on decisions and validation, not console clicks

## Cleanup targets

Remove challenge-only backups, cross-Region copies, recovery compute, DNS health checks, and connectivity resources that generate cost.
