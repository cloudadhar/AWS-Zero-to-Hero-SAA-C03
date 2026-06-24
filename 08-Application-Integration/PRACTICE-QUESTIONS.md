# 08: Application Integration & Serverless - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
A web tier spikes and overwhelms the worker tier. BEST way to decouple?

A. SNS topic
B. SQS queue
C. Direct calls
D. Bigger workers

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** An SQS queue buffers requests so workers process at their own pace.

</details>

---

### Question 2
One event must notify email, a Lambda, and an SQS queue at once. Which service?

A. SQS
B. SNS
C. Kinesis
D. Step Functions

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** SNS fan-out pushes a message to many subscribers (email, Lambda, SQS) simultaneously.

</details>

---

### Question 3
You need exactly-once, strictly-ordered processing. Which SQS type?

A. Standard
B. FIFO
C. Delay queue
D. DLQ

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** FIFO queues guarantee ordering and exactly-once processing.

</details>

---

### Question 4
Which service runs a Lambda on a cron-like schedule and routes SaaS events?

A. SQS
B. EventBridge
C. SNS
D. Kinesis

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** EventBridge supports scheduled rules and SaaS/event routing.

</details>

---

### Question 5
A clickstream must be processed in real time and replayed later. Which?

A. SQS
B. SNS
C. Kinesis Data Streams
D. Firehose

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Kinesis Data Streams provides ordered, replayable real-time streaming.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
