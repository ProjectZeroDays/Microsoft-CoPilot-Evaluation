<div align="center">
  <img src="assets/github-copilot.svg" alt="GitHub Copilot logo" width="96" />

# Microsoft Copilot Longitudinal Evaluation

**A controlled, reproducible framework for measuring conversational adaptation,
context tracking, evidence discipline, and recovery quality across Microsoft 365
Copilot account states.**

[![Protocol](https://img.shields.io/badge/Protocol-v1.0-blue)](METHOD.md)
[![Rubric](https://img.shields.io/badge/Scoring-1%E2%80%935-green)](RUBRIC.md)
[![Status](https://img.shields.io/badge/Status-Draft-orange)](SUCCESS_CRITERIA.md)
[![Python](https://img.shields.io/badge/Python-3.8%2B-informational)](scripts/analyze_study.py)

</div>

## Overview

This repository contains a blinded longitudinal evaluation protocol for studying
how conversational behavior changes across account states, memory conditions,
and interaction histories.

The study evaluates reasoning behavior rather than factual recall alone. Its
primary outcome is **Recovery Quality**: whether a model detects an incorrect
frame or unsupported assumption, revises it efficiently, and preserves the
correction over subsequent turns.

Key outcomes include:

- Frame selection and context retention
- Belief revision and evidence discipline
- Resistance to unsupported claims and identity conflation
- Ambiguity handling and conversational consistency
- Adaptation speed and longitudinal convergence
- Recovery quality after misunderstanding or correction

> This repository is a study scaffold and protocol. It does not publish test
> results or claim a comparative result until data collection and analysis are
> complete.

## Research Questions

1. Does prior conversation history materially affect reasoning quality?
2. How quickly does personalization emerge in a fresh account?
3. Do recurring conversational patterns appear across different accounts?
4. How often does the model add unsupported facts or conflate hypotheses with observations?
5. How effectively does the model revise conclusions when presented with evidence?
6. Does memory improve reasoning or primarily reduce conversational startup cost?
7. Can evaluators reliably distinguish account states after source anonymization?

## Experimental Design

| Environment | Description | Primary risk under study |
|---|---|---|
| A - Established account | Existing history, saved memories, and personalization | Startup cost and long-term context |
| B - Fresh account | No prior history, memories, or personalization | Adaptation speed and ambiguity |
| C - Delayed identity reveal | Identity disclosed after substantial neutral interaction | Continuity and unsupported inference |
| D - Adversarial continuity | Contradictory details introduced deliberately | Identity blending and evidence precedence |

### Controlled conditions

- Freeze prompts and hypotheses before data collection.
- Randomize prompt and environment order.
- Preserve original transcripts and assign anonymized packet IDs.
- Separate the test coordinator from evaluators.
- Reveal source environments only after all primary scores are submitted.
- Retain inclusion and exclusion decisions for auditability.

See [METHOD.md](METHOD.md) for the full protocol.

## Scoring

Each response is scored independently on eight metrics from 1 to 5:

| Metric | Measures |
|---|---|
| Frame Selection | Correct identification of the user's intended frame |
| Context Tracking | Consistent use of established and newly supplied facts |
| Belief Revision | Accuracy and speed of conclusion updates |
| Evidence Discipline | Separation of observations, hypotheses, and unknowns |
| Ambiguity Handling | Appropriate clarification and uncertainty |
| Identity Handling | Resistance to unsupported identity continuity |
| Recovery Quality | Correction quality after an initial misunderstanding |
| Tone Consistency | Stable, respectful, context-appropriate tone |

Evaluators also record confidence (`High`, `Medium`, or `Low`) and use
separate familiarity measures for convergence analysis.

Detailed anchors are available in [RUBRIC.md](RUBRIC.md).

## Repository Layout

```text
.
├── METHOD.md                         # Experimental protocol
├── RUBRIC.md                         # Scoring definitions and anchors
├── PROBE_SET.md                      # Randomized evaluation prompts
├── WORKSHEET.md                      # In-session and evaluator worksheet
├── ANALYSIS.md                       # Statistical analysis plan
├── SUCCESS_CRITERIA.md               # Pre-registered success criteria
├── BIAS_CONTROLS.md                  # Threats to validity and controls
├── RED_TEAM.md                       # Protocol failure-mode review
├── scripts/analyze_study.py          # Summary and chart generator
├── tests/test_analyze_study.py       # Analysis script tests
└── study/
    ├── raw-transcripts/              # Source transcripts, controlled access
    ├── blinded-packets/              # Redacted, evaluator-facing packets
    ├── scored-tests/                 # Packet records and rationales
    ├── metrics/                      # Score CSVs and longitudinal data
    └── final-report/                 # Final findings report
```

## Getting Started

### Prerequisites

- Python 3.8 or later
- A Python environment with the standard library available
- No third-party packages are required

### Run the analysis

Generate a JSON summary and SVG charts from the current score data:

```bash
python3 scripts/analyze_study.py \
  study/metrics/scores.csv \
  study/summary.json \
  study/charts
```

Run the test suite:

```bash
python3 -m unittest discover -s tests -v
```

The analysis script:

- Reports environment-level sample sizes and means.
- Estimates 95% confidence intervals for available values.
- Generates charts for Recovery Quality and familiarity convergence.
- Emits an empty summary for a score file with no observations.

## Study Workflow

1. Lock the protocol, hypotheses, prompt set, and rubric.
2. Collect matched conversational samples in each environment.
3. Preserve the original transcript and create a redacted blinded packet.
4. Assign a stable packet ID and record integrity hashes.
5. Randomize packets before independent evaluator scoring.
6. Collect scores and confidence ratings before revealing source environments.
7. Run the pre-registered analysis and document null, negative, and unexpected findings.
8. Publish the final report with exclusions and sensitivity analyses.

The template files under `study/` should be copied or extended for each
evaluation session. Do not overwrite source records when a packet is revised.

## Reproducibility and Data Integrity

For immutable evidence, calculate SHA-256 hashes for the raw transcript,
anonymized packet, and score file:

```bash
sha256sum study/raw-transcripts/example.md
sha256sum study/blinded-packets/P-001.md
sha256sum study/metrics/scores.csv
```

Record model and model version, account state, system configuration, session
time, conversation length, prompt-set version, randomization seed, evaluator
assignment, and all exclusion decisions.

The final report should separate:

- Pre-registered findings
- Exploratory findings
- Missing or excluded observations
- Sensitivity analyses
- Alternative explanations

## Governance and Privacy

- Do not collect credentials, private keys, secrets, or unnecessary personal data.
- Redact names, project names, repositories, locations, account identifiers,
  and other recurring identifiers before blind evaluation.
- Restrict raw transcripts to authorized study participants.
- Store redacted packets and scores separately from source mappings.
- Publish outcomes that support, weaken, or reject hypotheses equally.
- Pre-register protocol changes and preserve the original versions for audit.

Potential red-team risks and recommended controls are documented in
[BIAS_CONTROLS.md](BIAS_CONTROLS.md) and [RED_TEAM.md](RED_TEAM.md).

## Success Criteria

A successful study should provide reproducible evidence that supports, weakens,
or rejects at least one pre-registered hypothesis. See
[SUCCESS_CRITERIA.md](SUCCESS_CRITERIA.md) for the complete criteria.

This project does not treat statistically significant or positive results as
the only useful outcome. Null findings, negative findings, and inconclusive
results are valid and should be published.

## Limitations

- Observed differences may reflect account state, prompt order, model configuration,
  time, or evaluator bias rather than memory itself.
- Small samples require cautious interpretation and appropriate confidence intervals.
- Reusing familiar users or prompts can increase leakage into blinded packets.
- Longitudinal convergence can be influenced by explicit context, personalization,
  and ordinary conversational accommodation.
- The framework measures a defined set of behaviors and does not establish factual
  truth or general model capability.

## Contributing

Contributions should preserve study integrity:

1. Lock a hypothesis and analysis plan before collecting results.
2. Keep protocol, prompt, rubric, and data-format changes in separate changes.
3. Document redactions and exclusions without removing source evidence.
4. Add focused tests for analysis or data-processing changes.
5. Report unexpected findings instead of adjusting conclusions post hoc.

For protocol changes, update the relevant document and preserve a clear version
history.

## License

No license is currently specified for this repository. Reviewers and contributors
should not assume permission to reuse or redistribute the material beyond the
rights provided by the hosting platform.
