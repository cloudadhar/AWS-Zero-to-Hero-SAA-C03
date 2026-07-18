# 06: Networking (VPC) - Practice Questions

> **DISCLAIMER:** These are original educational practice questions modelled on
> the SAA-C03 style. They are not real exam questions or exam dumps.

Answer Questions 1-5 after Day 5. Answer Questions 6-10 after Day 6. Try each
question before expanding the answer.

## Today - Day 5: VPC, CIDR, Subnets, and Routing

### Question 1

A company creates a subnet named `production-public`, but its associated route
table contains only the VPC local route. How should this subnet be classified?

- A. Public, because its name contains `public`
- B. Public, because every VPC has an Internet Gateway
- C. Private, because it has no route to an Internet Gateway
- D. Private, because it cannot use a Security Group

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** A subnet is public when its route table has a route to an
Internet Gateway. The subnet name does not control routing behavior.

</details>

---

### Question 2

How many IPv4 addresses are usable by resources in an AWS subnet with CIDR
`10.10.1.0/24`?

- A. 256
- B. 254
- C. 251
- D. 250

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** A `/24` contains 256 total IPv4 addresses. AWS reserves the
first four addresses and the final address, leaving 251 usable addresses.

</details>

---

### Question 3

An EC2 instance is in a public subnet whose route table contains
`0.0.0.0/0 -> Internet Gateway`. What else does the instance require for IPv4
internet communication?

- A. A public IPv4 address or Elastic IP, plus applicable security rules
- B. A NAT Gateway in the private subnet
- C. An egress-only Internet Gateway
- D. A VPC Peering connection

<details><summary>Show Answer</summary>

**Answer: A**

**Explanation:** The IGW route supplies the path, but an instance also needs a
public IPv4 or Elastic IP and security controls that allow the traffic.

</details>

---

### Question 4

A route table contains these routes:

```text
10.10.0.0/16 -> local
0.0.0.0/0    -> Internet Gateway
```

Where is traffic to `10.10.12.25` sent?

- A. Internet Gateway
- B. Local VPC route
- C. Main route table
- D. The traffic is dropped because two routes match

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** AWS uses longest-prefix match. The `/16` route is more specific
than `/0`, so traffic to the VPC address follows the local route.

</details>

---

### Question 5

A solutions architect is planning VPC CIDRs for AWS and an on-premises network
that will be connected later. Which design should be used?

- A. Use identical CIDRs to simplify routing
- B. Use non-overlapping CIDRs with capacity for future subnets
- C. Use one `/28` VPC for every workload
- D. CIDR overlap does not matter when route tables are used

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Connected networks need non-overlapping address ranges.
Planning capacity early avoids routing conflicts and difficult renumbering.

</details>

---

**Day 5 Score:** ___ / 5

## Tomorrow - Day 6: NAT, Security, Endpoints, and Flow Logs

### Question 6

Private subnet instances must download operating-system updates from the
internet without accepting direct inbound internet connections. Which design
meets this requirement with the least administration?

- A. Route the private subnet directly to an Internet Gateway
- B. Use a public NAT Gateway and route private IPv4 egress to it
- C. Assign an Elastic IP to every private instance
- D. Create a VPC Peering connection

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** A public NAT Gateway allows private IPv4 workloads to initiate
outbound internet connections without assigning public IPv4 addresses to them.

</details>

---

### Question 7

Which statement correctly compares Security Groups and Network ACLs?

- A. Both are stateful and support only allow rules
- B. Security Groups are stateless; NACLs are stateful
- C. Security Groups are stateful; NACLs are stateless and support allow/deny
- D. NACLs apply to ENIs, while Security Groups apply to subnets

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Security Groups are stateful resource-level controls with allow
rules. NACLs are stateless subnet-level controls with ordered allow and deny
rules, so return traffic must be permitted explicitly.

</details>

---

### Question 8

Instances in private subnets need private access to Amazon S3 while minimizing
NAT processing cost. Which option is the best fit?

- A. S3 Gateway VPC Endpoint
- B. EC2 Interface Endpoint
- C. Internet Gateway
- D. Transit Gateway

<details><summary>Show Answer</summary>

**Answer: A**

**Explanation:** An S3 Gateway Endpoint adds a service prefix-list route to the
selected route tables and has no endpoint hourly or processing charge. IAM and
resource policies must still allow access.

</details>

---

### Question 9

VPC A is peered with VPC B and VPC C. Resources in VPC B must communicate with
VPC C through VPC A. What should the architect do?

- A. Add routes through VPC A because peering is transitive
- B. Attach another Internet Gateway to VPC A
- C. Create direct B-C peering or use Transit Gateway
- D. Add an S3 Gateway Endpoint to all three VPCs

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** VPC Peering is non-transitive. A direct B-C connection is
required, or Transit Gateway can provide a scalable transitive hub.

</details>

---

### Question 10

A VPC Flow Log record shows `ACCEPT`, but users still cannot open the web
application. What should be investigated next?

- A. Only the route table, because `ACCEPT` proves the application is healthy
- B. The listener, process, host firewall, DNS, TLS, and application logs
- C. The packet payload stored inside the Flow Log
- D. The organization consolidated bill

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Flow Logs contain network metadata, not packet payload or
application health. `ACCEPT` means the recorded network controls accepted the
flow; the failure may exist at the host or application layer.

</details>

---

**Day 6 Score:** ___ / 5

## Weekly Score

```text
Day 5: ___ / 5
Day 6: ___ / 5
Total: ___ / 10
```

Record your results and revise the explanations for every incorrect answer.
