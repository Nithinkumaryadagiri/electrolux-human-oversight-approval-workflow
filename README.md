# Human Oversight Approval Workflow for Automated Decisions

> Synthetic learning project built Dec 2026 for internship preparation. All data is synthetic and generated for demonstration; no employer or customer data is used.

Routes automated decisions to human reviewers based on model confidence and customer impact, tracking approval times, overrides and audit completeness.

## Architecture

```mermaid
flowchart LR
    Automated decision --> Confidence and impact check --> Human review queue --> Approve or override --> Audit log --> Quality review
```

## What it demonstrates

- Clear input validation and documented scoring or routing rules
- Human review gates where automated decisions carry risk
- Auditable outputs with owners, reasons and measurable outcomes
- Standard library only Python, so the demo runs anywhere

## Run

```bash
python3 main.py
python3 -m unittest -q
```

## Limitations

Synthetic demo data only. Thresholds in `config.json` are illustrative and would be calibrated with stakeholders, real volumes and governance owners before any production use.
