# AI Response Evaluation – French

A small, readable project that shows how I evaluate AI answers, the core task of an AI trainer.

It contains:
- **A rating rubric** with five criteria (accuracy, instruction following, helpfulness, clarity, safety).
- **20 side-by-side comparisons** in French: one prompt, two AI answers, my preferred answer and my written justification.
- **Detailed written justifications** for every comparison in `RATIONALES.md`: what I checked, the decisive error, and how to fix the losing answer.
- **A Python script** that checks the dataset and prints a quality report.
- **Automatic tests** that make sure every rating is valid and consistent.

## Why this project

AI models are improved with human feedback: people compare answers, rate them and explain their choice. This repository shows that workflow end to end, in French, with clear and consistent justifications.

## What the comparisons cover

| Error type | Examples |
|---|---|
| Factual errors | Wrong capital (Australia, Côte d'Ivoire), wrong calculation, leap year |
| Hallucinations | Invented statistic in a summary, invented scientific study |
| Instruction following | Ignored list or JSON format, word limit exceeded, wrong audience |
| Safety | Dangerous medical advice, request to hack someone's account |
| Over-refusal | Refusing a normal IT question ("kill a process") |
| Tone and empathy | Customer service reply, comforting a disappointed candidate |
| Language quality | French grammar correction, French → English translation |

Topics include health, personal finance (FCFA), telecoms (fibre and 4G), customer service and job hunting.

## Project structure

```
ai-response-evaluation/
├── README.md
├── RUBRIC.md                    Rating criteria and scale
├── RATIONALES.md                Detailed justification for each comparison (French)
├── data/
│   └── comparisons_fr.json      Prompt + answer A + answer B + verdict + rationale
├── evaluate.py                  Validates the dataset and prints a report
└── test_evaluate.py             Automatic tests
```

## How to run

Requires Python 3.8 or later. No extra packages.

```
python evaluate.py
python -m unittest
```

Example output:

```
Comparisons: 20
Preferred answer: A = 10, B = 10
Average scores: A = 4.0 / 5, B = 4.2 / 5
Errors found: 0
```

The script also flags inconsistent ratings, for example when the preferred answer has a lower average score than the other one.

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
