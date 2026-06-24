# 11: Analytics & AI/ML - Practice Questions

> **DISCLAIMER:** Original practice questions for education, modelled on the SAA-C03 style. **Not** real exam questions. No dumps.

These are the kind of 10 MCQs we run live at the end of the session.

### Question 1
Analysts need ad-hoc SQL over data in S3 with no infrastructure. Which service?

A. Redshift
B. Athena
C. EMR
D. Glue

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Athena runs serverless SQL directly on S3 and charges per data scanned.

</details>

---

### Question 2
Which service delivers streaming data into S3/Redshift in near real time?

A. Kinesis Data Streams
B. Kinesis Firehose
C. Glue
D. Athena

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Firehose is the managed delivery stream into S3, Redshift, OpenSearch.

</details>

---

### Question 3
A petabyte-scale complex BI warehouse is needed. Which service?

A. DynamoDB
B. Redshift
C. Athena
D. RDS

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Redshift is the columnar data warehouse built for large-scale analytics.

</details>

---

### Question 4
How do you reduce Athena cost on large datasets?

A. Scan all data
B. Use CSV
C. Partition + columnar Parquet
D. Disable catalog

<details><summary>Show Answer</summary>

**Answer: C**

**Explanation:** Partitioning and columnar formats (Parquet) reduce bytes scanned and cost.

</details>

---

### Question 5
Which AI API detects objects and faces in images with no ML expertise?

A. Comprehend
B. Rekognition
C. Polly
D. Transcribe

<details><summary>Show Answer</summary>

**Answer: B**

**Explanation:** Rekognition provides image/video analysis (labels, faces) via a simple API.

</details>

---

**Score:** ___ / 5   ·   Log it in `mock-tests/score-log.md`.
