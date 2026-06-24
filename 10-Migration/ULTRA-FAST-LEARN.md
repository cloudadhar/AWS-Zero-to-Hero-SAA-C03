# 10: Migration, Transfer & Hybrid - Ultra-Fast Learn (15 min)

> CloudAdhar cram sheet. Read these the morning of session **S9**.

## Must-Know Bullets
- 4 DR strategies (cheap->fast): Backup & Restore, Pilot Light, Warm Standby, Multi-Site.
- RTO = how fast you recover; RPO = how much data you can lose.
- Petabytes offline -> Snowball; exabytes -> Snowmobile.
- Ongoing online transfer -> DataSync; DB migration -> DMS (+ SCT for heterogeneous).
- Direct Connect = private consistent bandwidth; VPN = encrypted over internet (DX backup).
- Storage Gateway: File (NFS/SMB), Volume (iSCSI), Tape (VTL).
- AWS Backup centralises policies + compliance across many services.
- Lift-and-shift (rehost) is fastest; replatform/refactor add value/effort.

## DR strategies
| Strategy | RTO/RPO | Cost |
|---|---|---|
| Backup & Restore | Hours | $ |
| Pilot Light | 10s of min | $$ |
| Warm Standby | Minutes | $$$ |
| Multi-Site Active-Active | Near-zero | $$$$ |

## One-Line Decision Guide
```
Move/protect data?
+- Cheapest DR, slow recovery        -> Backup & Restore
+- Fast DR, low cost                  -> Pilot Light
+- Very fast DR                       -> Warm Standby / Multi-Site
+- Huge one-time offline transfer     -> Snow Family
+- Continuous online transfer         -> DataSync
+- Migrate a database                 -> DMS (+ SCT if engine differs)
```
