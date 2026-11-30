# AI Response Evaluation – French

A small, readable project that shows how I evaluate AI answers, the core task of an AI trainer.

It contains:
- **A rating rubric** with five criteria (accuracy, instruction following, helpfulness, clarity, safety).
- **A dataset of side-by-side comparisons** in French: one prompt, two AI answers, my preferred answer and my written justification.
- **A Python script** that checks the dataset and prints a quality report.

## Why this project

AI models are improved with human feedback: people compare answers, rate them and explain their choice. This repository shows that workflow end to end, in French, with clear and consistent justifications.

## Project structure

```
ai-response-evaluation/
├── README.md
├── RUBRIC.md                    Rating criteria and scale
├── data/
│   ├── comparisons_fr.json      Prompt + answer A + answer B + verdict + rationale
│   └── akan_template.csv        Template for Akan ↔ French items (native speaker work)
└── evaluate.py                  Validates the dataset and prints a report
```

## How to run

Requires Python 3.8 or later. No extra packages.

```
python evaluate.py
```

Example output:

```
Comparisons: 6
Preferred answer: A = 3, B = 3
Average scores: A = 4.1 / 5, B = 4.3 / 5
Errors found: 0
```

## Rating approach

1. Read the prompt carefully and list what it asks for.
2. Check every factual claim. A single false fact weighs more than style.
3. Check that every part of the instruction is answered.
4. Score each answer 1 to 5 on each criterion (see `RUBRIC.md`).
5. Choose the better answer and write a short, specific justification.

## About me

Isabelle Françoise Coffy · Akan (native), French (fluent), English (conversational).
I design and test conversational AI tools, with a focus on evaluation and hallucination control.

## Note

This project was built with the help of an AI assistant. The evaluation method, the choice of examples and the justifications reflect my own approach to rating AI answers.
