<p align="center"><img src="docs/banner.svg" width="100%" alt="Research data companion"/></p>

# Calibrated Client Selection under Threshold-Gated Federated Aggregation: Robust Error and Participation Trade-offs

**Research data and exact-verification companion**

## Scope

Exact ten-client finite-catalogue diagonal PSD certificates. Larger restricted-master and learning records are archived summaries only, not rerun here.

## Reproduce

Python 3.11.9 was used. Run python -m pip install -r requirements.txt and then python reproduce.py. The runner executes selected verification programs in a temporary copy. Where archived output is regenerated, it compares scientific JSON values, excluding explicit elapsed-time fields.

## Contents

- data/: scientific inputs and selected output records.
- Python scripts: documented verification scope.
- MANIFEST.json: SHA-256 integrity record.

## Research provenance

OpenAI ChatGPT substantially assisted in mathematical reasoning, literature screening, code development and drafting. Finite checks supplement rather than replace mathematical proofs and human scientific review. No acceptance, scientific priority or comprehensive independent review is claimed.

## Citation

Use the manuscript title and repository revision consulted. Manuscript authors: Manoharsinh R. Jadeja and Sunilgar L. Gusai. Cite the repository revision consulted; journal publication details are not yet assigned.


## Extended verification companion

The following curated archives extend the earlier public snapshot. Extract each archive into its own writable folder and follow the included README. Every archive contains a SHA-256 manifest. Finite checks and computational replay supplement, rather than replace, independent mathematical review. The original repository revision remains available.

| Evidence archive | Scientific scope | Main verification command |
|---|---|---|
| [robust-optimization-certificates.zip](reproducibility/robust-optimization-certificates.zip) | Six strict-floor brackets and 20-client relative gap 0.219699% | python verify_certificates.py |
| [matched-learning-evidence.zip](reproducibility/matched-learning-evidence.zip) | 324 historical records, 1080 main runs, 144 ablations | python verify_and_summarize.py |

No manuscript drafts or private working materials are distributed. The archives contain only research-facing data and verification programs. No acceptance or independent priority clearance is asserted.
