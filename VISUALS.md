# PBS visual reporting and product overview

PBS evaluates software projects using a common 21-section audit, 20 equally weighted maturity categories, a nominal 2,000-point scorecard, independent size and release-stage classifications, evidence coverage, and comparable economic estimates. It is intended for human and AI-assisted development teams. It does not execute target project code or send source code to an AI service.

## Example dashboard (fictional data, not a measured project)

| Metric | Example A | Example B | Example C |
|---|---:|---:|---:|
| Own-code SLOC | 350,000 | 82,000 | 1,200,000 |
| Modules | 64 | 18 | 145 |
| Agents | 24 | 3 | 12 |
| Services | 32 | 8 | 65 |
| Unique tests | 2,450 | 420 | 8,900 |
| Test pass rate | 99.2% | 94.1% | 98.2% |
| Implementation | 96% | 85% | 92% |
| Calendar development months | 4 | 8 | 36 |
| Cash expenditure (EUR) | 1,200 | 8,500 | 850,000 |
| Illustrative replacement cost (EUR) | 450,000 | 120,000 | 2,400,000 |
| Size | S5 | S4 | S7 |
| Stage | M4 Closed Beta | M3 Alpha | M7 Production |
| Overall score (illustrative) | 82.7 | 64.5 | 91.2 |

## Dashboard requirements

Display overall score /100, nominal raw score /2,000 (only when all categories are assessed), assessed maximum, evidence coverage, size, maturity, implementation, verification, production readiness, costs and blockers. Display all 20 category bars on a common 0–100 axis. Unknown values must remain unknown, not zero. N/A must be distinguished from N/D. Show provisional status and evidence coverage per category. Provide comparison table, readable English report, and portable JSON.

Example chart (illustrative, rounded bars):

```text
Project A  █████████████████░░░  82.7
Project B  █████████████░░░░░░░  64.5
Project C  ██████████████████░░  91.2
```

## Economics calculator

Inputs: traditional development hours, benchmark hourly rate in EUR, actual cash cost, team size. Outputs: modeled labor replacement cost = hours × rate; difference = modeled cost − cash cost; difference percentage = difference / modeled cost × 100 (undefined if zero); person-years = hours / 1,600; modeled months = person-years × 12 / team size. Clearly label the simplifying assumptions; difference is not proven savings and excludes comparable costs unless explicitly included. Replacement cost is not business valuation.

## Workflow

1. Scan a Git repository using the local Python CLI.
2. Run the English audit prompt using an assistant with read access to the project.
3. Save criterion evidence and run the scoring engine.
4. Export JSON and compare reports from equivalent scopes and evidence.
5. Present a visual scorecard and disclose limitations.

No project-specific names, private data, or actual project metrics are included in these examples.
