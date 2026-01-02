# Evidence-Grounded Extraction & Evaluation

A **deterministic, evidence-grounded information extraction system** for free-form journaling text.  
The pipeline extracts structured signals while guaranteeing that **every output is backed by an exact evidence span from the source text**, eliminating hallucinations by design.

---

## 🔍 Overview

This project implements a **safe, auditable information extraction pipeline** for journaling data.  
It focuses on extracting structured signals across four domains:

- **Symptom**
- **Food**
- **Emotion**
- **Mind**

Every extracted item is explicitly anchored to an **exact substring in the original text**, ensuring full traceability and zero hallucinated outputs.

The primary objective is to **maximize correctness and safety**, making the system suitable for **health-adjacent and personal journaling applications**.

---

## 🛠 What’s Implemented

### Deterministic Extraction Pipeline

The extraction system:

- Identifies candidate mentions across four domains:
  - Symptom
  - Food
  - Emotion
  - Mind
- Anchors each extracted item to an **exact evidence span** in the source text
- Assigns structured attributes:
  - Polarity
  - Time bucket
  - Intensity / arousal (where applicable)

All extraction logic is **fully deterministic** — no generative models are used.

---

## 📊 Evaluation Framework

The evaluation script:

- Computes **exact-match Precision, Recall, and F1**
- Evaluates at the **evidence span level**
- Does **not rely on canonical label vocabularies**, as required by the task constraints

This ensures evaluation strictly measures **evidence correctness**, not semantic similarity.

---

## 🚀 How to Run

```bash
python src/extractor.py
python eval/evaluate.py
## 📁 Outputs

| File | Description |
|------|-------------|
| `outputs/predictions.jsonl` | Structured extraction results with evidence spans |
| `outputs/metrics.json` | Span-level precision, recall, and F1 scores |

---

## 🧠 Key Design Decision

This system **prioritizes evidence correctness over recall**.

Any candidate that cannot be anchored to an exact substring in the original text is **discarded**.

While this slightly reduces recall, it guarantees:

- Zero hallucinated evidence  
- Full traceability  
- High trustworthiness for downstream use  

This tradeoff is **intentional** and critical for health-adjacent systems where **correctness and auditability matter more than aggressive coverage**.

---

## 📐 Evaluation Strategy

- Exact string-match evaluation on evidence spans
- Precision, Recall, and F1 computed at the **span level**
- No dependence on predefined vocabularies or ontologies

---

## 📈 Results

| Metric | Score |
|------|------|
| Span Precision | **1.00** |
| Span Recall | **0.72** |
| Span F1 | **0.837** |

These results reflect a **safety-first tradeoff**, favoring correctness and transparency over maximum recall.

---

## ⚠️ Assumptions & Limitations

- Conservative extraction may miss implicit or weakly expressed mentions
- Time buckets are inferred when explicit temporal cues are absent
- Phrase matching is optimized for correctness under strict evidence-based constraints

---

## 🔮 Future Improvements

- Introduce learned span detectors to improve recall while preserving grounding
- Add attribute-level confidence scores
- Implement canary journals and regression tests for production monitoring
- Support human-in-the-loop review for ambiguous cases

---

## 📌 Use Cases

- Health and wellness journaling systems  
- Safety-critical NLP pipelines  
- Auditable AI systems  
- Evidence-grounded information extraction research  


