<div align="center">

<img src="assets/aws-saa-badge.png" width="120" alt="AWS Certified Solutions Architect - Associate"/>

# #10WeeksOfAWS

### Learn AWS the way you will actually use it - one week at a time, in public.

**Gangadhar Ure (CloudAdhar) x TrainWithShubham**
Community challenge for **AWS Certified Solutions Architect - Associate (SAA-C03)**

[![AWS SAA-C03](https://img.shields.io/badge/AWS-SAA--C03-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white)](https://aws.amazon.com/certification/certified-solutions-architect-associate/)
[![License](https://img.shields.io/badge/License-MIT-FFD93D?style=for-the-badge)](LICENSE)

[![CloudAdhar Website](https://img.shields.io/badge/CloudAdhar-Website-0A66C2?style=flat-square&logo=googlechrome&logoColor=white)](https://trainwithcloudadhar.com)
[![CloudAdhar YouTube](https://img.shields.io/badge/YouTube-CloudAdhar-FF0000?style=flat-square&logo=youtube&logoColor=white)](https://youtube.com/@cloudadhar)
[![TrainWithShubham Website](https://img.shields.io/badge/TrainWithShubham-Website-FF6F00?style=flat-square&logo=googlechrome&logoColor=white)](https://trainwithshubham.com)
[![TrainWithShubham YouTube](https://img.shields.io/badge/YouTube-TrainWithShubham-FF0000?style=flat-square&logo=youtube&logoColor=white)](https://youtube.com/@TrainWithShubham)

**Understand -> Build -> Practice -> Certify -> Apply**

</div>

## What this is

**#10WeeksOfAWS** is a free, community-driven learning challenge that takes you from AWS foundations to SAA-C03 readiness. Each week groups related services so you can understand the concepts, build in your own AWS account, practise exam decisions, and explain what you learned in public.

The challenge is inspired by [#90DaysOfDevOps](https://github.com/TrainWithShubham/90DaysOfDevOps), with a weekly rhythm that gives you enough room to learn deeply and produce proof of work.

## How each week works

| Section | What it gives you |
|---|---|
| Theory and concepts | The must-know ideas and why they matter for the exam and the job |
| Hands-on challenges | The objective, AWS services, constraints, proof, and cleanup targets - without implementation walkthroughs |
| Carry-forward | Security, observability, reliability, and cost habits used across later weeks |
| Exam mapping | The SAA-C03 domains covered by the topic |
| Learn in public | A GitHub, LinkedIn, or X post you can adapt and share |

## How to take part

1. Star and fork this repository.
2. Start with the [learner setup guide](00-START-HERE/README.md).
3. Study the weekly theme and solve the linked challenges in your own AWS account.
4. Save sanitized notes, diagrams, commands, and screenshots in your fork.
5. Open a pull request when you want community review.
6. Share what you learned with `#10WeeksOfAWS`, `#CloudAdhar`, and `#TrainWithShubham`.

Read [SUBMISSION_GUIDE.md](SUBMISSION_GUIDE.md) before submitting work.

## Learner leaderboard

Reviewed challenge submissions can earn up to 100 points for documentation, architecture, validation evidence, security and sanitization, cleanup, and reflection. Learner rankings and community contributor recognition are kept separate.

[View the top-five learner leaderboard, scoring rubric, and Copilot review model](leaderboard/README.md)

## Ten-week roadmap

| Week | Theme | SAA-C03 domain | Modules |
|---|---|---|---|
| 1 | Cloud foundations and IAM users, groups, policies, MFA, billing, and account safety | D1 - Secure | [Fundamentals](01-AWS-Fundamentals/README.md), [IAM](02-IAM/README.md) |
| 2 | IAM roles, STS, temporary credentials, Organizations, SCPs, and IAM Identity Center | D1 - Secure | [IAM](02-IAM/README.md), [Security](07-Security/README.md) |
| 3 | VPC fundamentals, CIDR, subnets, routing, NAT, Security Groups, NACLs, endpoints, peering, Transit Gateway, and Flow Logs | D1 / D2 / D3 / D4 | [Networking](06-Networking/README.md), [Secure VPC project](projects/project-1-secure-vpc/README.md) |
| 4 | EC2 essentials, AMIs, IMDSv2, pricing models, EBS, snapshots, instance store, and placement groups | D2 / D4 | [Compute](03-Compute/README.md), [Storage](04-Storage/README.md) |
| 5 | Auto Scaling, launch templates, ALB, NLB, GWLB, health checks, and the first mini-mock | D2 / D3 | [Compute](03-Compute/README.md), [Architecture](12-Architecture-Patterns/README.md) |
| 6 | S3 foundations, storage classes, lifecycle, security, encryption, replication, EFS, and FSx | D1 / D3 / D4 | [Storage](04-Storage/README.md) |
| 7 | RDS, Aurora, DynamoDB, DAX, ElastiCache, backup, failover, and scaling decisions | D2 / D3 | [Databases](05-Database/README.md) |
| 8 | Route 53, CloudFront, Global Accelerator, edge security, hybrid connectivity, backup, and disaster recovery | D2 / D3 | [Networking](06-Networking/README.md), [Migration and hybrid](10-Migration/README.md) |
| 9 | SQS, SNS, EventBridge, Kinesis, Lambda, API Gateway, Step Functions, and App Runner | D2 / D3 | [Application integration](08-Application-Integration/README.md), [Compute](03-Compute/README.md) |
| 10 | Containers, security services, analytics, observability, cost optimization, Well-Architected review, projects, and the full mock | D1-D4 | [Security](07-Security/README.md), [Analytics](11-Analytics/README.md), [Monitoring](09-Monitoring/README.md), [Cost](13-Cost-Optimization/README.md), [Practice](14-Practice/README.md) |

SAA-C03 domain weights: **Design Secure Architectures 30%**, **Design Resilient Architectures 26%**, **Design High-Performing Architectures 24%**, and **Design Cost-Optimized Architectures 20%**.

See the [curriculum session map](sessions/README.md) for the topic-level sequence.

## Quiz availability

Quizzes are published only for completed topics:

- [AWS Foundations quiz](01-AWS-Fundamentals/PRACTICE-QUESTIONS.md)
- [IAM, roles/STS, Organizations, SCPs, and Identity Center quiz](02-IAM/PRACTICE-QUESTIONS.md)

There is no standalone VPC quiz because VPC Parts 1 and 2 were merged into the completed networking block. Quizzes for future topics will be added only after those topics are completed.

## Repository map

```text
AWS-Zero-to-Hero-SAA-C03/
  00-START-HERE/        Learner orientation and safety setup
  01..14/               Topic modules, diagrams, notes, and labs
  sessions/             Curriculum sequence without calendar dates
  projects/             Portfolio projects and capstone
  mock-tests/           Readiness tracker and exam strategy
  docs/                 Study guides and official references
  assets/               Repository images
```

## Guided learning

This public challenge is a community companion to the guided [AWS Zero to Hero - Solutions Architect Associate course](https://www.trainwithshubham.com/courses/AWS--Zero-To-Hero-2026-Solutions-Architect-Level-691452a5c26d79058b6982e6), taught by **Gangadhar Ure (CloudAdhar)** and **TrainWithShubham**.

[Join the guided cohort](https://bit.ly/aws-saa-live)

## Cost and safety

- Use AWS Free Tier eligible resources wherever possible, but remember that Free Tier does not make every service free.
- Create a budget alert before starting labs.
- Never commit account IDs, access keys, secret keys, session tokens, private keys, MFA details, billing data, or unmasked console screenshots.
- Run every cleanup step. Pay special attention to NAT Gateways, Elastic IPs, load balancers, databases, Interface Endpoints, EC2 instances, and EBS volumes.
- Use a sandbox account and verify the active identity with `aws sts get-caller-identity` before running CLI commands.

## Community and license

Please read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [CONTENT-POLICY.md](CONTENT-POLICY.md), and [GOVERNANCE.md](GOVERNANCE.md). This repository contains original educational content and no exam dumps.

Licensed under the [MIT License](LICENSE). Built by the **Gangadhar Ure (CloudAdhar) x TrainWithShubham** community.
