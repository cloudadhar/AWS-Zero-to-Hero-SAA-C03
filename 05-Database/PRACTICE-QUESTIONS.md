# 05: Databases (RDS, Aurora, DynamoDB) - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
A relational DB must fail over automatically with no data loss. Which feature?

A. Read Replica
B. Multi-AZ deployment
C. DAX
D. Global Table

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Multi-AZ keeps a synchronous standby and fails over automatically.

</details>

---

### Question 2
Read traffic is overwhelming the primary RDS. BEST way to scale reads?

A. Multi-AZ
B. Read Replicas
C. Larger instance only
D. DynamoDB

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Read Replicas (async) offload read traffic and can be promoted if needed.

</details>

---

### Question 3
A global app needs <1s cross-region replication for DR. Which?

A. RDS Multi-AZ
B. Aurora Global Database
C. DynamoDB Streams
D. ElastiCache

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Aurora Global Database replicates cross-region with ~1s lag for low-RPO DR.

</details>

---

### Question 4
A serverless app needs single-digit millisecond key-value lookups at scale. Which DB?

A. RDS
B. Aurora
C. DynamoDB
D. Redshift

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** DynamoDB is serverless NoSQL delivering single-digit ms at any scale.

</details>

---

### Question 5
Lambda functions exhaust RDS connections at peak. Best fix?

A. Bigger DB
B. RDS Proxy
C. More Lambda memory
D. Multi-AZ

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** RDS Proxy pools and reuses connections - ideal for spiky Lambda workloads.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
