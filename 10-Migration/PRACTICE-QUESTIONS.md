# 10: Migration, Transfer & Hybrid - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
A business needs near-zero RTO/RPO for a critical app. Which DR strategy?

A. Backup & Restore
B. Pilot Light
C. Warm Standby
D. Multi-Site active-active

<details><summary>Show Answer</summary>

**Answer: D**

**Explanation:** Multi-Site active-active runs full capacity in two Regions for near-zero RTO/RPO.

</details>

---

### Question 2
80 TB must move to S3 but bandwidth is poor. Best option?

A. DataSync
B. Snowball
C. DMS
D. Direct Connect

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Snowball ships data offline - ideal when network transfer would be too slow.

</details>

---

### Question 3
Migrate an on-prem Oracle DB to Aurora PostgreSQL. Best tools?

A. DataSync
B. DMS + SCT
C. Snowball
D. Storage Gateway

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** DMS migrates the data; the Schema Conversion Tool handles the engine difference.

</details>

---

### Question 4
RPO measures what?

A. Time to recover
B. Acceptable data loss window
C. Backup cost
D. Network latency

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** RPO is how much data (time) you can afford to lose; RTO is recovery time.

</details>

---

### Question 5
Which gives consistent, private bandwidth from on-prem to AWS?

A. Site-to-Site VPN
B. Direct Connect
C. DataSync
D. Transit Gateway

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Direct Connect is a dedicated private link with consistent bandwidth (VPN is a backup).

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
