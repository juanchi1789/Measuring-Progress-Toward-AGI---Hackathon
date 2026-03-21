# Measuring-Progress-Toward-AGI---Hackathon
This repository documents my progress in the Kaggle Hackathon (Google DeepMind), where I design, implement, and evaluate benchmark tasks to assess large language models across different cognitive capabilities such as reasoning, symbolic manipulation, and structured problem solving


# 🧠 Measuring AGI – Cognitive Benchmarking (Kaggle Hackathon)

This repository documents my work and progress in the **Kaggle Hackathon: Measuring Progress Toward AGI (Google DeepMind)**.

The project focuses on designing, implementing, and analyzing **benchmark tasks for Large Language Models (LLMs)**, with the goal of evaluating different **cognitive capabilities** such as reasoning, attention, symbolic manipulation, and multi-step execution.

---

## 🎯 Objective

The main goal of this repository is to:

- Build **well-defined benchmark tasks** that evaluate specific cognitive abilities in LLMs
- Explore how different models behave under controlled and reproducible conditions
- Understand strengths and limitations of models beyond traditional accuracy metrics
- Connect practical implementations with theoretical frameworks from recent research

---


### 🔹 `tasks/`
Contains individual benchmark tasks implemented using `kaggle-benchmarks`.  
Each task is designed to evaluate a specific capability (e.g., symbolic transformation, attention filtering, multi-step reasoning).

### 🔹 `datasets/`
Custom datasets (or structured test cases) used to evaluate tasks at scale.  
These datasets are manually curated or programmatically generated.

### 🔹 `experiments/`
Exploratory notebooks and tests:
- task iterations
- prompt variations
- model comparisons
- failure analysis

### 🔹 `benchmarks/`
Aggregated benchmarks composed of multiple tasks and datasets.  
These represent more complete evaluation frameworks.

### 🔹 `docs/`
Notes and summaries of relevant research papers and theoretical concepts.

---

## 🧠 Cognitive Framework

This project is inspired by recent work on evaluating AI systems through **cognitive capabilities rather than task-specific performance**.

The benchmarks developed here are aligned with dimensions such as:

- **Reasoning** (logical and symbolic transformations)
- **Attention** (handling noise and relevant information)
- **Executive Functions** (multi-step execution and planning)
- **Learning** (pattern generalization from examples)
- **Metacognition** (self-evaluation and confidence estimation)

---

## 🔬 Approach

Instead of optimizing model performance, this project focuses on:

- Designing **tasks with objective and verifiable outputs**
- Building **datasets that control difficulty and edge cases**
- Evaluating models using **structured and reproducible pipelines**
- Analyzing **where and why models fail**

Each task is treated as a **controlled experiment**, not just a prompt.

---

## 📚 Research & References

This work is guided by concepts from:

- Measuring Progress Toward AGI: A Cognitive Framework (DeepMind)
- BIG-Bench
- ARC (Abstraction and Reasoning Corpus)
- Chain-of-Thought and reasoning papers
- Evaluation frameworks such as HELM

Summaries and notes are available in the `/docs` folder.

---

## 🚀 Current Progress

- [x] Initial task: Integer → Roman numeral conversion
- [ ] Parametrized datasets and batch evaluation
- [ ] Multi-step reasoning tasks (arithmetic + symbolic transformation)
- [ ] Attention-based tasks with distractors
- [ ] First integrated benchmark

---

## 💡 Motivation

The goal is not only to understand how LLMs perform, but to explore:

- What does it mean for a model to "reason"?
- How can we measure cognitive capabilities in a structured way?
- Where do current models break under controlled conditions?

This repository is both:
- a **learning process**, and
- a **practical exploration of AI evaluation**

---

## 🛠️ Tools & Technologies

- Python
- `kaggle-benchmarks`
- Pandas
- Jupyter / Kaggle Notebooks

---

## 📌 Notes

This is an ongoing project. Tasks, benchmarks, and structure will evolve as new ideas and insights emerge.

---

## 🤝 Contributions

This is a personal project, but feedback and discussion are always welcome.

---

## 📬 Contact

If you're interested in this topic or working on something similar, feel free to connect.
