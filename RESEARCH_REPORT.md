# CruxScope — Exploratory Research Report

## Abstract

CruxScope investigates the relationship between argumentative
fluency, conceptual discrimination and epistemic responsiveness
in language models.

## Methodology

The development study uses benchmark v03 and prompt protocol
v04, comprising five argument families, twenty scenarios
and forty model responses.

The Counterfactual Crux Evaluation Rubric (CCER v03)
distinguishes five individual and three comparative
dimensions of argumentative competence.

Argument families are the primary analysis units.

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

![Individual results](figures/individual_ccer.png)

![Comparative results](figures/comparative_ccer.png)

Argument reconstruction exceeds crux centrality and
epistemic calibration in this exploratory sample.

Peripheral invariance exceeds counterfactual sensitivity,
suggesting that stability alone does not establish
evidence-sensitive reasoning.

Direct prompting produced mean CFS of 0.60, compared
with 0.20 for structured prompting. These descriptive
results do not establish a general prompting effect.

## Exploratory CIRG analysis

Four central comparisons met the post-hoc screening rule
of baseline CEN = 2 and CFS below 2.

Two received CFS = 0 and two received CFS = 1.
These comparisons originate from two argument families.

The researcher endorsed the four summarized judgments
after seeing their proposed scores. This is not
independent validation.

## Limitations

- One small language model and five development argument families.
- Synthetic hypothetical scenarios.
- AI-assisted benchmark reconstruction and revision.
- Original pre-migration pilot responses were not recovered.
- AI-assisted conceptual annotations are not independently validated.
- Author review covered four summarized comparisons with proposed scores visible.
- Individual scoring was partially blinded.
- Comparative scoring was not blinded to intervention labels.
- CIRG screening criteria were operationalized post hoc.
- CIRG candidates originate from two argument families.
- Original CS005 manipulation partly confounded coverage and independence.
- CS001 research question and evaluation target may provide competing cues.
- Output-format failures required exploratory field recovery.
- Full individual annotation justifications are not included in the Drive score matrix.
- Revised benchmark scenarios differ from the original development scenarios.
- Held-out experiments have not been conducted.

## Future research

Refine intervention isolation, evaluation-target specificity,
response-format reliability and CIRG eligibility criteria.

Establish independent annotation validation before conducting
the 120 planned held-out trials.

## Provenance

AI-assisted research draft, informed by original author
conceptual contributions. All annotations remain exploratory.

Full individual qualitative justifications are included in annotations/individual_annotations_full.json.
