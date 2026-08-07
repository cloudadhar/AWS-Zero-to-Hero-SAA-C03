<div align="center">

<img src="assets/aws-saa-badge.png" width="120" alt="AWS Certified Solutions Architect - Associate"/>

# AWS Zero to Hero — SAA-C03 Learning Hub

### Learn the architecture. Build the outcome. Prove the decision.

**Created and maintained by Gangadhar Ure (CloudAdhar)**<br>
Public learning platform for **AWS Certified Solutions Architect – Associate (SAA-C03)**

[![AWS SAA-C03](https://img.shields.io/badge/AWS-SAA--C03-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white)](https://aws.amazon.com/certification/certified-solutions-architect-associate/)
[![Content verified](https://img.shields.io/badge/Official_AWS_sources-verified_August_2026-1F883D?style=for-the-badge)](docs/reference/CURRENT-STATUS.md)
[![Challenge Style](https://img.shields.io/badge/Format-Outcome--Based-00A4EF?style=for-the-badge)](SUBMISSION_GUIDE.md)
[![License](https://img.shields.io/badge/License-MIT-FFD93D?style=for-the-badge)](LICENSE)

[![CloudAdhar Website](https://img.shields.io/badge/CloudAdhar-Website-0A66C2?style=flat-square&logo=googlechrome&logoColor=white)](https://trainwithcloudadhar.com)
[![CloudAdhar YouTube](https://img.shields.io/badge/YouTube-CloudAdhar-FF0000?style=flat-square&logo=youtube&logoColor=white)](https://youtube.com/@cloudadhar)
[![CloudAdhar Instagram](https://img.shields.io/badge/Instagram-@cloudadhar-E4405F?style=flat-square&logo=instagram&logoColor=white)](https://www.instagram.com/cloudadhar/)

<img src="assets/gangadhar-ure-cloudadhar.jpg" width="900" alt="Gangadhar Ure, CloudAdhar founder and AWS Zero to Hero mentor"/>

**Understand → Architect → Validate → Document → Improve**

</div>

## Purpose

This repository is a public, session-based learning hub for SAA-C03 preparation and practical AWS architecture. It follows the course syllabus while giving learners room to make their own implementation decisions, test the result, and explain the trade-offs.

Each module has one detailed learning path: the module `README.md`, architecture diagrams, a hands-on challenge, and original practice questions where published. There are no duplicate fast/cram versions.

The exam code, blueprint, registration details, and AWS Free Tier guidance were last checked against official AWS sources on **7 August 2026**. See [Current certification and account status](docs/reference/CURRENT-STATUS.md) for the verification record and update policy.

It is not a click-by-click lab manual. Every hands-on file defines the **outcome, services to consider, constraints, evidence, and cleanup expectation**. Learners decide how to reach the outcome using the AWS Console, CLI, SDK, or infrastructure as code.

## Current cohort: in progress

The guided AWS Zero to Hero cohort has already started. This repository intentionally follows the **live session sequence** instead of displaying an outdated promotional start date.

| If you are... | Continue here |
|---|---|
| Joining the active learning flow | [Open the current batch guide](CURRENT-BATCH.md) |
| Looking for the latest class topic | [Check the syllabus-aligned session map](sessions/README.md) |
| Starting AWS from the beginning | [Complete account safety and prerequisites](00-START-HERE/README.md) |
| Preparing for the certification | [Use the SAA-C03 exam-readiness path](14-Practice/README.md) |
| Building portfolio evidence | [Choose an architecture project](projects/README.md) |

> **Cohort status:** Learning is in progress. New notes, diagrams, challenges, and quizzes are published according to completed sessions—not a fixed calendar banner.

## Learning model

| Stage | Learner outcome |
|---|---|
| **Understand** | Explain the service, architecture problem, and SAA-C03 decision point |
| **Architect** | Select AWS services and document trade-offs |
| **Validate** | Prove both a success path and a failure or resilience path |
| **Document** | Submit sanitized diagrams, evidence, and observations |
| **Improve** | Use reviewer feedback to strengthen security, reliability, performance, and cost |

## Curriculum tracks

| Track | Coverage | Study modules |
|---|---|---|
| **Foundation and identity** | Cloud concepts, IAM, roles, STS, Organizations, SCPs, and Identity Center | [AWS Fundamentals](01-AWS-Fundamentals/README.md), [IAM](02-IAM/README.md) |
| **Network and compute** | VPC, routing, security controls, endpoints, EC2, EBS, Auto Scaling, and load balancing | [Networking](03-Networking/README.md), [Compute](04-Compute/README.md) |
| **Storage and data** | S3, EFS, FSx, RDS, Aurora, DynamoDB, and caching | [Storage](05-Storage/README.md), [Databases](06-Database/README.md) |
| **Delivery and integration** | Route 53, CloudFront, hybrid connectivity, DR, messaging, streaming, and serverless | [Migration and Hybrid](07-Migration/README.md), [Application Integration](08-Application-Integration/README.md) |
| **Operate and optimize** | Analytics, security services, observability, cost, architecture review, and exam practice | [Analytics](09-Analytics/README.md), [Security](10-Security/README.md), [Monitoring](11-Monitoring/README.md), [Cost](12-Cost-Optimization/README.md), [Practice](14-Practice/README.md) |

The [curriculum session map](sessions/README.md) contains the topic-level syllabus sequence without calendar dates. SAA-C03 domain weights are **Secure 30%**, **Resilient 26%**, **High-Performing 24%**, and **Cost-Optimized 20%**.

## Module order

The module numbering follows the syllabus sequence. Topics that return later in the course, such as Route 53 and CloudFront, remain grouped with their core service module.

| Module | Topic |
|---:|---|
| 01 | [AWS Fundamentals](01-AWS-Fundamentals/README.md) |
| 02 | [Identity and Access Management](02-IAM/README.md) |
| 03 | [Networking — VPC, Route 53, CloudFront](03-Networking/README.md) |
| 04 | [Compute — EC2, scaling, load balancing, containers](04-Compute/README.md) |
| 05 | [Storage — EBS, S3, EFS, FSx](05-Storage/README.md) |
| 06 | [Databases — RDS, Aurora, DynamoDB, caching](06-Database/README.md) |
| 07 | [Migration, Hybrid, Backup, and Disaster Recovery](07-Migration/README.md) |
| 08 | [Application Integration and Serverless](08-Application-Integration/README.md) |
| 09 | [Analytics and AI/ML](09-Analytics/README.md) |
| 10 | [Security and Encryption](10-Security/README.md) |
| 11 | [Monitoring and Observability](11-Monitoring/README.md) |
| 12 | [Cost Optimization and FinOps](12-Cost-Optimization/README.md) |
| 13 | [Architecture Patterns](13-Architecture-Patterns/README.md) |
| 14 | [Practice and Exam Readiness](14-Practice/README.md) |

## Start learning

1. Read [Start Here](00-START-HERE/README.md) for account safety, tools, and evidence rules.
2. Select the current topic from the [session map](sessions/README.md).
3. Study the module concepts, architecture walkthrough, diagrams, and [official AWS references](docs/reference/AWS-OFFICIAL-RESOURCES.md).
4. Solve the outcome-based challenge in your own AWS account.
5. Submit sanitized proof using [SUBMISSION_GUIDE.md](SUBMISSION_GUIDE.md).
6. Clean up billable resources immediately after validation.

## Published quizzes

Quizzes exist only for topics that have been completed:

- [AWS Foundations](01-AWS-Fundamentals/PRACTICE-QUESTIONS.md)
- [IAM, roles/STS, Organizations, SCPs, and Identity Center](02-IAM/PRACTICE-QUESTIONS.md)

VPC is part of the merged networking learning block and does not have a separate quiz. Future-topic quizzes will be published only after their learning block is complete.

## Learner Skillboard

Accepted challenge submissions can be reviewed against a 100-point evidence rubric covering documentation, architecture, validation, security, cleanup, and reflection.

[Open the Skillboard guide and scoring rubric](leaderboard/README.md) · [View the live top-five dashboard](https://cloudadhar.github.io/AWS-Zero-to-Hero-SAA-C03/)

Automated review is advisory: the repository’s GitHub Copilot reviewer proposes a score, and a maintainer approves or adjusts it before publication.

## Repository map

```text
00-START-HERE/        Account safety and learner orientation
01..14/               Service modules, diagrams, concepts, and challenges
sessions/             Syllabus-aligned session sequence
projects/             Architecture portfolio projects and capstone
mock-tests/           Readiness tracking and exam practice
leaderboard/          Reviewed learner Skillboard and top five
docs/                 Study guides and official references
```

## Cost and public-repository safety

- New AWS customers can choose a **Free plan** or **Paid plan** and may receive up to **$200 USD in credits**. The Free plan lasts up to six months or until credits are exhausted; service access is limited. Accounts created before 15 July 2025 remain on the legacy Free Tier model.
- Offers, eligibility, credits, and pricing change. Check the [AWS Free Tier page](https://aws.amazon.com/free/) and each service's pricing page before creating resources.
- Enable a budget alert before starting challenges.
- Never commit credentials, tokens, private keys, full account identifiers, Organization IDs, portal URLs, billing information, or unredacted console output.
- Pay special attention to cleanup for NAT Gateways, Elastic IPs, load balancers, databases, Interface Endpoints, EC2 instances, and EBS volumes.
- Confirm the active identity before CLI work with `aws sts get-caller-identity`.

## Live learning and community

For live video sessions and detailed learning with real-world scenarios and architecture discussions, contact **[@cloudadhar on Instagram](https://www.instagram.com/cloudadhar/)** and follow the **[CloudAdhar YouTube channel](https://youtube.com/@cloudadhar)**.

[Open the current cohort page](https://bit.ly/aws-saa-live) · [Follow the active batch guide](CURRENT-BATCH.md)

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [CONTENT-POLICY.md](CONTENT-POLICY.md), and [GOVERNANCE.md](GOVERNANCE.md) before contributing. Licensed under the [MIT License](LICENSE).
