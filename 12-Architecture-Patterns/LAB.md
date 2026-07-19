# Challenge 12: Serverless Reference Architecture

## Objective

Build an end-to-end serverless application and justify its security, resilience, performance, and cost characteristics.

## Use

- Amazon S3 and CloudFront with Origin Access Control
- Amazon API Gateway
- AWS Lambda
- Amazon DynamoDB
- Amazon Route 53 or a managed application endpoint
- CloudWatch observability

## Constraints

- The S3 origin and data layer must not be publicly accessible.
- API and Lambda permissions must follow least privilege.
- The design must address retries, throttling, and failure handling.
- No idle server capacity should be required.

## Proof of completion

- Working end-to-end request flow
- Architecture diagram
- Success and failure-path evidence
- Security and observability controls
- Well-Architected trade-off review

## Cleanup targets

Remove API, function, database, distribution, storage, DNS, and logging resources created only for the challenge.
