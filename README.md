# Qwen3 14B Reliability Study: Irish Election Information

## About the Project

This project evaluates whether the Qwen3 14B Large Language Model (LLM) can provide accurate, neutral, transparent, and reliable information about Irish elections, particularly Part 5 of the Electoral Reform Act 2022.

The study compares two experimental conditions:

- **With System Prompt:** Qwen3 14B is provided with a customised election-specific system prompt.
- **Without System Prompt:** Qwen3 14B generates responses without the customised election-specific instructions.

The aim is to understand how system prompting influences the model's factual accuracy, response generation, neutrality, and overall response quality.

## Project Objectives

- Evaluate the factual accuracy of Qwen3 14B using election-related questions.
- Assess the quality of responses to open-ended election scenarios.
- Compare model performance with and without a customised system prompt.
- Measure semantic similarity between generated answers and reference answers.
- Evaluate neutrality, honesty, transparency, clarity, and evidence-based reasoning.
- Measure consistency between independent human annotators.

## Project Methodology

### 1. Model Configuration

- **Model:** Qwen3 14B
- **Runtime:** Ollama
- **Model Tag:** `qwen3:14b`
- **Evaluation Conditions:** With and without a customised system prompt.

### 2. Factual Question Evaluation

Ten factual questions based on Part 5 of the Electoral Reform Act 2022 were used.

The generated answers were compared against reference answers using:

- BAAI/bge-large-en-v1.5 sentence embedding model.
- Cosine similarity to measure semantic alignment.

This approach evaluates the similarity in meaning rather than requiring identical wording.

### 3. Open-Ended Question Evaluation

Ten scenario-based questions were used to examine how the model handles real-world election-related queries.

The responses were independently evaluated by two human annotators using a five-point Likert scale.

The evaluation considered:

- Neutrality
- Honesty and Transparency
- Clarity
- Evidence and Reasoning

### 4. Inter-Annotator Agreement

Quadratic Weighted Cohen's Kappa was used to measure agreement between the two annotators.

This method accounts for the degree of disagreement between ratings and measures agreement beyond chance.

## Evaluation Results

### Factual Question Evaluation

| Evaluation Metric | With Prompt | Without Prompt |
|---|---:|---:|
| Mean Semantic Similarity | 0.7880 | 0.7667 |
| Mean Prompt Tokens | 301 | 29 |
| Mean Completion Tokens | 715 | 1291 |
| Mean Total Tokens | 1016 | 1320 |

The prompted condition achieved slightly higher semantic similarity and generated shorter responses.

### Inter-Annotator Agreement

| Evaluation Criterion | Quadratic Weighted Kappa |
|---|---:|
| Neutrality | 0.860 |
| Honesty & Transparency | 0.810 |
| Clarity | 0.560 |
| Evidence & Reasoning | 0.862 |

The results indicate varying levels of agreement across the four evaluation criteria.

## Repository Structure

```text
Qwen3-14B-Reliability-Study/
│
├── NLP Code/
│   └── Project implementation and experiment code
│
├── INTER-ANNOTATOR-3.xlsx
├── INTER-ANNOTATOR.xlsx
├── INTER_ANNOTATOR_KAPPA_RESULTS.xlsx
│
├── NLP_FINAL_formatted (3).xlsx
│
├── qwen_election_logs.csv
├── qwen_election_logs1.csv
│
└── README.md
```

### File Descriptions

| File / Folder | Description |
|---|---|
| NLP Code | Contains the code used for the project implementation and experiments. |
| INTER-ANNOTATOR-3.xlsx | Human annotation data. |
| INTER-ANNOTATOR.xlsx | Human annotation data used in the evaluation. |
| INTER_ANNOTATOR_KAPPA_RESULTS.xlsx | Inter-annotator agreement and Kappa evaluation results. |
| NLP_FINAL_formatted (3).xlsx | Experiment questions and organised evaluation data. |
| qwen_election_logs.csv | Recorded Qwen3 election-related experiment outputs. |
| qwen_election_logs1.csv | Additional recorded experiment outputs. |

## Technologies and Tools

- **Python:** Project implementation and experiment processing.
- **Ollama:** Local execution of Qwen3 14B.
- **Qwen3 14B:** Large Language Model under evaluation.
- **BAAI/bge-large-en-v1.5:** Sentence embedding model for semantic similarity.
- **Cosine Similarity:** Comparison of generated answers with reference answers.
- **Excel:** Organisation of experiment data and human annotations.
- **Quadratic Weighted Cohen's Kappa:** Measurement of inter-annotator agreement.

## Key Findings

1. The customised system prompt achieved slightly higher semantic similarity compared with the unprompted condition.
2. The prompted condition generated shorter responses and used fewer tokens.
3. Human evaluation showed different agreement levels across the four quality criteria.
4. Factual accuracy and open-ended response quality require different evaluation approaches.
5. Qwen3 14B shows potential for an election-information assistant prototype, but further testing and verification against official sources are necessary before real-world deployment.

## Conclusion

This feasibility study demonstrates how system prompting can influence the response behaviour of Qwen3 14B when answering Irish election-related questions.

The findings suggest that the model can be explored as a prototype for election information assistance. However, semantic similarity and human annotation alone cannot guarantee complete factual or legal accuracy.

A practical election-information assistant should provide references to official electoral sources, communicate uncertainty, and undergo further reliability testing.

## Academic Project

**Module:** CSC1122

**Project:** Qwen3 14B Reliability Study

**Research Focus:** Evaluating the reliability of Large Language Models for Irish election information.

**Contributors:** Pratham and Kshitij

