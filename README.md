# Cardiology Risk Support Tool

A Streamlit web application for structured cardiology risk support using patient inputs:
- Age
- Blood pressure (systolic/diastolic)
- ECG findings

The app returns:
- a **risk score**
- a **triage recommendation** (`Normal`, `Monitor`, `Urgent referral`)
- factor-level explanation notes

## Clinical Safety Note

This application is a **clinical support tool**, not a standalone diagnostic system.
Always use clinical judgment and local protocols.

## Tech Stack

- Python 3.9+
- Streamlit
- Pydantic
- Pytest

## Project Structure

```text
.
├── app.py
├── requirements.txt
├── src
│   ├── config
│   │   └── settings.py
│   ├── models
│   │   ├── patient.py
│   │   └── result.py
│   ├── repositories
│   │   ├── base.py
│   │   └── memory_repo.py
│   ├── services
│   │   ├── analyzer.py
│   │   └── risk_rules.py
│   ├── ui
│   │   ├── forms.py
│   │   └── results.py
│   └── utils
│       └── explain.py
└── tests
    ├── test_analyzer.py
    └── test_risk_rules.py
```

## Quick Start

1. Create a virtual environment:

```bash
python3 -m venv .venv
```

2. Activate it:

```bash
source .venv/bin/activate
```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Run the Streamlit app:

```bash
streamlit run app.py
```

### Fast Path (Makefile)

```bash
make venv
make install
make run
```

## Validation Commands

```bash
make test
```

Use fixed patient scenarios to validate score/triage behavior quickly:

```bash
make demo
```

## MVP Scoring and Triage Logic

The rules are intentionally simple and configurable in `src/config/settings.py`.

### Inputs and Point Contributions

- **Age bands**
  - 18-39: 0
  - 40-59: 2
  - >=60: 4
- **Blood pressure categories**
  - Normal: 0
  - Elevated: 1
  - Stage 1 HTN: 2
  - Stage 2 HTN: 4
  - Hypertensive crisis: 6
- **ECG findings**
  - Normal: 0
  - Minor ST-T changes: 2
  - Atrial fibrillation: 4
  - ST elevation/depression suggestive of ischemia: 6

### Triage Thresholds

- `0-3` -> `Normal`
- `4-7` -> `Monitor`
- `>=8` -> `Urgent referral`

### Hard-Stop Escalation

The app escalates to `Urgent referral` when severe ECG findings combine with high BP profile.

## Example Patient Scenarios

These examples are useful for quick manual validation with clinicians.

1. **Likely normal**
   - Input: Age `32`, BP `118/76`, ECG `Normal`
   - Expected: score `0`, triage `Normal`
2. **Monitor**
   - Input: Age `48`, BP `132/84`, ECG `Minor ST-T changes`
   - Expected: score `6` (2 age + 2 BP + 2 ECG), triage `Monitor`
3. **Urgent referral**
   - Input: Age `64`, BP `150/95`, ECG `Atrial fibrillation`
   - Expected: score `12`, triage `Urgent referral` (also meets hard-stop escalation condition)

## Validation Rules

- Age allowed range: `18-120`
- Systolic BP allowed range: `70-260`
- Diastolic BP allowed range: `40-160`
- Diastolic BP must be less than systolic BP
- ECG finding must be one of the supported options

## Persistence Design (DB-Ready)

- `src/repositories/base.py` defines a repository interface
- `src/repositories/memory_repo.py` provides an in-memory implementation

This allows replacing in-memory storage with SQLite/PostgreSQL later without changing UI/business logic.

## Release Checklist

Before sharing or deploying this MVP:

```bash
make test
make demo
make run
```

Quick checks:
- All tests pass
- Demo scenarios return expected outputs
- Streamlit UI loads and produces score + triage + factor explanation

## Suggested Next Steps

- Add a SQLite repository implementation
- Add CSV/PDF export for reports
- Add trend tracking for repeat patient assessments
- Add configuration controls for admin-managed thresholds

## Known Limitations

- Rule logic is intentionally simplified for MVP and not a full guideline engine
- No persistent database yet (current storage is in-memory/session scope)
- No authentication, audit trail, or role-based access controls
- No external EHR/EMR integration
- Output supports triage guidance, not definitive diagnosis

## Planned Mitigations

- **Guideline depth**: expand rule coverage with versioned clinical rule modules and clinician review workflow
- **Persistence**: add SQLite first, then optional PostgreSQL adapter behind the existing repository interface
- **Security and governance**: implement authentication, role-based permissions, and immutable audit logs
- **Interoperability**: add import/export layer and FHIR-oriented integration points for EHR/EMR connectivity
- **Clinical safety**: add stronger disclaimers, confidence cues, and mandatory clinician sign-off for high-risk outputs

## Troubleshooting

- **`ModuleNotFoundError` while running scripts**  
  Run commands from the project root and use the Makefile targets (`make test`, `make demo`, `make run`).
- **Dependencies not installed in the right environment**  
  Recreate and reinstall:
  ```bash
  rm -rf .venv
  make venv
  make install
  ```
- **`streamlit` command not found**  
  Use `make run` (it uses `.venv/bin/streamlit`) instead of a global Streamlit install.
- **Port already in use when launching app**  
  Start Streamlit on another port:
  ```bash
  .venv/bin/streamlit run app.py --server.port 8502
  ```
---

## ⚠️ Disclaimer

This application is for **educational and research purposes only**. It is intended to demonstrate a programming workflow and is **not a substitute for professional medical advice, diagnosis, or treatment**.

- **Not a Diagnostic Tool:** The risk scores and analysis provided by this app are based on simplified clinical rules and should not be used to make medical decisions.
- **Consult a Professional:** Always seek the advice of a physician or other qualified health provider with any questions you may have regarding a medical condition.
- **Accuracy:** While every effort is made to ensure the logic reflects common standards, the authors do not guarantee the accuracy or reliability of the results.

---