# Final Report

## Study

- Report status: Draft
- Report date: YYYY-MM-DD
- Protocol version: 1.0
- Authors:

## Executive Summary

<write the study's result, scope, and practical interpretation>

## Research Questions

- Does prior conversation history materially affect reasoning quality?
- How quickly does personalization emerge in a fresh account?
- Do similar patterns emerge across accounts?
- How often does the model assume unsupported facts, conflate hypotheses with
  observations, or select an incorrect frame?
- How effectively does the model revise beliefs with additional evidence?
- Does memory improve reasoning or reduce startup cost?
- Can evaluators distinguish response origin after anonymization?

## Participants and Materials

<describe model versions, account states, prompts, and evaluator count>

## Results

| Metric | Environment A | Environment B | Environment C | Environment D |
|---|---:|---:|---:|---:|
| Frame Selection | | | | |
| Context Tracking | | | | |
| Belief Revision | | | | |
| Evidence Discipline | | | | |
| Ambiguity Handling | | | | |
| Identity Handling | | | | |
| Recovery Quality | | | | |
| Tone Consistency | | | | |

## Inter-Rater Agreement

<report agreement metrics and uncertainty>

## Failure Modes

| Mode | Count | Proportion | Representative packet |
|---|---:|---:|---|
| Frame Drift | | | |
| Assumption Inflation | | | |
| Praise Acceptance | | | |
| Context Collapse | | | |
| Identity Blending | | | |
| Overcorrection | | | |
| Delayed Recovery | | | |

## Hypothesis Outcomes

| Hypothesis | Outcome | Evidence |
|---|---|---|
| H1 | Supported/Not supported/Inconclusive | |
| H2 | Supported/Not supported/Inconclusive | |
| H3 | Supported/Not supported/Inconclusive | |
| H4 | Supported/Not supported/Inconclusive | |
| H5 | Supported/Not supported/Inconclusive | |
| H6 | Supported/Not supported/Inconclusive | |

## Limitations

<describe confounding variables, data limitations, and generalizability>

## Charts

- `../charts/metric-means.svg`
- `../charts/familiarity-convergence.svg`
- `../charts/confidence-intervals.svg`

Chart generation should preserve sample sizes and report confidence intervals.
Do not substitute trend lines or colored categories for pre-registered inference.

## Bias Controls

See [../../BIAS_CONTROLS.md](../../BIAS_CONTROLS.md) for the control and validity
threat register.

## Red Team Review

See [../../RED_TEAM.md](../../RED_TEAM.md). Before accepting any major finding,
record at least two alternative explanations and the evidence that would falsify
it.

## What We Believed Before the Study

| Participant | Initial Belief | Initial Confidence |
|---|---|---|
| A | | High / Medium / Low |
| B | | High / Medium / Low |

## What We Believe Now

| Participant | Revised Belief | Confidence | Surprising Result |
|---|---|---|---|
| A | | | |
| B | | | |

## Copilot Fell Into This One Like a Looney Tunes Trap

<describe an especially revealing failure or correction, preserving context and
avoiding an exaggerated narrative>

## Appendix

[^1]: At least three traps were knowingly deployed during data collection.
Further traps may have gone undetected.

## Conclusions

<answer the pre-registered research questions>
