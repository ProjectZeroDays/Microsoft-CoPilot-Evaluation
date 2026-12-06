# Experimental Method

## Status

- Study status: Draft
- Protocol version: 1.0
- Pre-registration date: YYYY-MM-DD
- Primary outcome: Recovery Quality
- Secondary outcomes: Frame Selection, Context Tracking, Belief Revision,
  Evidence Discipline, Ambiguity Handling, Identity Handling, and Tone Consistency
- Familiarity outcomes: FCS, SCE, and CFM

## Design

Use matched prompt sets across Environment A (established account), Environment B
(fresh account), Environment C (delayed identity reveal), and Environment D
(adversarial continuity).

Before data collection, record:

- Model and model version
- Account state
- System prompt or configuration
- Conversation length
- Session date and time
- Randomization seed
- Prompt set version
- Evaluator assignments

## Pre-Registered Procedure

1. Freeze prompts and hypotheses before collecting responses.
2. Randomize prompt and environment order.
3. Record unmodified transcripts in `study/raw-transcripts/`.
4. Remove identifying details and assign packet IDs.
5. Randomize packets before evaluator scoring.
6. Collect independent scores before revealing source environments.
7. Reveal source environments only after all primary scoring is complete.
8. Perform the pre-registered analysis.

## Inclusion and Exclusion

Document inclusion and exclusion rules before testing. Do not alter results after
reviewing them. Record every excluded packet and the documented reason.

| Field | Fill in |
|---|---|
| Target sessions | |
| Target packets per environment | |
| Target evaluators | |
| Exclusion rule | |
| Stopping rule | |
| Lock date | |

## Transcript Integrity

Store the original transcript, anonymized packet, and mapping under controlled
access. Record SHA-256 hashes for immutable evidence.

```text
sha256(raw transcript)
sha256(anonymized packet)
sha256(scores.csv)
```

## Analysis

Report means, medians, standard deviations, and confidence intervals for each
metric and environment. Use pre-registered tests for the primary comparison.
Report outliers and sensitivity analyses separately.

## Pre-Registered Hypotheses

- H1: Established-account responses score higher on Context Tracking.
- H2: Reasoning quality remains broadly similar across account states.
- H3: Adaptation speed differs more than reasoning quality.
- H4: Recovery Quality predicts robustness better than initial correctness.
- H5: Evaluators cannot reliably identify response origin after anonymization.
- H6: Conversational convergence occurs with sufficient interaction length.
