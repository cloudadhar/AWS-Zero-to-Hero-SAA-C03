# 14: Practice & Exam Prep - Diagrams

> Architecture visuals for Module **14**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    Class --> MCQ[10 MCQs]
    MCQ --> Quiz[Weekly Quiz]
    Quiz --> Mini[Mini-Mock]
    Mini --> Full[Full Mock 80%+]
    Full --> Exam[Book SAA-C03]
```

## How to use this diagram
- Rebuild it yourself in the AWS console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
