# 06: Networking (VPC, Route 53, CloudFront) - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
Private subnet instances need to download patches but not be reachable. What enables this?

A. Internet Gateway
B. NAT Gateway
C. VPC Peering
D. Egress-only IGW (IPv4)

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** A NAT Gateway gives private subnets outbound-only internet access (IPv4).

</details>

---

### Question 2
Which provides FREE private access to S3 from a VPC?

A. Interface Endpoint
B. Gateway Endpoint
C. NAT Gateway
D. Direct Connect

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Gateway VPC Endpoints (S3 & DynamoDB) add a route and incur no hourly charge.

</details>

---

### Question 3
You must connect 20 VPCs and on-prem in a hub-and-spoke. Best service?

A. VPC Peering mesh
B. Transit Gateway
C. Multiple IGWs
D. PrivateLink

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Transit Gateway is the scalable hub for many VPCs + on-prem (peering is non-transitive).

</details>

---

### Question 4
Which firewall is STATELESS and evaluates numbered rules in order?

A. Security Group
B. Network ACL
C. WAF
D. Shield

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** NACLs are stateless subnet firewalls with ordered allow/deny rules.

</details>

---

### Question 5
Route users to a standby site only when primary fails. Which Route 53 policy?

A. Weighted
B. Latency
C. Failover
D. Geolocation

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Failover routing implements active-passive DR using health checks.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
