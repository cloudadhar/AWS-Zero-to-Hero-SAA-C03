# 14: Practice & Exam Prep - Diagrams

> Architecture visuals for CloudAdhar session **S5, S8, S13**. Rendered by GitHub's Mermaid support.

## Reference architecture
```mermaid
graph LR
    Class --> MCQ[10 MCQs]
    MCQ --> Quiz[Weekly Quiz]
    Quiz --> Mini[Mini-Mock]
    Mini --> Full[Full Mock 80%+]
    Full --> Exam[Book SAA-C03]
```

## How to use in class
- Trainer draws this live, then students rebuild it in the console (see LAB.md).
- Map each node to a Well-Architected pillar.
- Ask: what fails if this node dies? (resilience lens)
