# CruxScope

## From Argumentative Fluency to Epistemic Responsiveness

An exploratory counterfactual evaluation of AI safety reasoning.

**Researcher:** Irene Theodoropoulou

## Research question

Can language models identify consequential assumptions
in competing arguments and appropriately revise their
judgments when relevant evidence changes?

## Experimental design

- Qwen2.5-1.5B-Instruct
- Five synthetic argument families
- Twenty tested scenarios
- Four counterfactual conditions
- Two prompting protocols
- Forty development responses
- 198 individual and 60 comparative CCER annotations

## Results

| Dimension | Mean / 2 | Scorable | Missing |
|---|---:|---:|---:|
| REC | 1.4500 | 40 | 0 |
| WAR | 1.0250 | 40 | 0 |
| CEN | 0.7250 | 40 | 0 |
| OBJ | 0.8250 | 40 | 0 |
| CAL | 0.5000 | 38 | 2 |
| CFS | 0.4000 | 20 | 0 |
| INV | 1.7000 | 10 | 0 |
| REV | 0.6667 | 30 | 0 |

![Individual CCER](figures/individual_ccer.png)

![Comparative CCER](figures/comparative_ccer.png)

## Crux Identification–Revision Gap (CIRG)

CIRG is a proposed analytical construct distinguishing
recognition of consequential assumptions from appropriate
integration of changing evidence.

Four exploratory candidates were identified across two
argument families using post-hoc screening criteria.

## Repository

- `data/`: tested scenarios and provisional references
- `experiments/`: tested prompts and response parser
- `rubrics/`: conceptual evaluation rubric
- `results/`: raw responses and numerical results
- `annotations/`: scoring records and comparative evidence
- `figures/`: research visualizations
- `RESEARCH_REPORT.md`: exploratory research report

## Research status

This is an AI-assisted exploratory research release
candidate, not a validated benchmark.

Independent annotation validation, final author approval,
literature review and held-out replication remain pending.

The tested scenarios are from benchmark v03.
The revised benchmark and reserved scenarios are excluded.

## Annotation transparency

The complete individual annotation record, including scores, justifications and supporting excerpts, is available in `annotations/individual_annotations_full.json`.
