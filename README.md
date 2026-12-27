# Project Benchmark Standard (PBS-1.0)

PBS combines a [21-section audit prompt](PROMPT.md) with a Python command-line tool that inventories tracked files, scores supplied evidence and compares reports. This proposed standard has no industry accreditation.

## Explore the fictional dashboard

[![Fictional PBS scores out of 100 for examples A (82.7), B (64.5) and C (91.2)](docs/preview.svg)](docs/index.html)

Open [docs/index.html](docs/index.html) locally in a browser with JavaScript enabled after cloning. Switch examples to inspect 20 category scores, compare metrics and try the economics calculator. The JSON download contains all three fictional reports and excludes calculator edits. The demo does not load CLI reports or perform an audit. See [VISUALS.md](VISUALS.md) for the assumptions and [PROMPT.md](PROMPT.md) for the audit.

### Optional GitHub Pages setup

In repository Settings → Pages → Build and deployment, choose **Deploy from a branch**, select **main** and **/docs**, then save. After a successful deployment, open the URL shown in Pages. These instructions assume no active deployment.

## Install and test

Install [Git](https://git-scm.com/) and [Python 3.10 or later](https://www.python.org/downloads/) using the installers or your OS package manager. Both commands must be on PATH. The CLI uses only the Python standard library and Git. It needs no pip packages, API keys, paid services or administrator privileges.

### Windows PowerShell

```powershell
git --version
python --version
git clone https://github.com/rasmussencasper-web/project-benchmark-standard.git
Set-Location project-benchmark-standard
python -m unittest -v
python benchmark.py --help
```

### Linux and macOS

```sh
git --version
python3 --version
git clone https://github.com/rasmussencasper-web/project-benchmark-standard.git
cd project-benchmark-standard
python3 -m unittest -v
python3 benchmark.py --help
```

### Test coverage and observed results

On Windows with Python 3.14.10, `python -m unittest -v` reported **5 tests in 0.001s, OK**. These are all the assertions in [test_benchmark.py](test_benchmark.py).

| Test | Input | Observed result |
|---|---|---|
| `test_empty` | Empty evidence | Overall score is null |
| `test_full` | 20 for all 100 criteria | Overall score is 100 |
| `test_partial` | Only project scope’s `scope` criterion is 20 (20% category coverage) | Overall score is null |
| `test_na` | Project scope’s `scope` is N/A and its other four criteria are 10 | Overall score is 50 |
| `test_size` | 150,000 verified own-code SLOC | Size helper returns S5 |

The suite does not exercise file scanning, CLI comparison, the exact coverage thresholds or AI audit accuracy. No line coverage percentage was measured.

## Run a preliminary scan

Run the remaining examples from the cloned directory. Use `python3` in place of `python` on Linux and macOS.

```sh
python benchmark.py scan . --output baseline.json
```

Replace `.` with the root of any Git checkout with at least one commit. The command prints a Markdown table and writes JSON to `pbs-report.json` in the current directory. Use `--output` to choose another path. Existing output files are overwritten. Without evidence, scores remain unknown.

## Complete the audit

1. Record the target revision, feature baseline, workload and observation window. Prefer a clean checkout.
2. Give an authorized assistant read-only access to the project and paste [PROMPT.md](PROMPT.md) in full. Review the resulting English audit and its evidence sources. Keep the narrative, full metrics JSON and justifications separately.
3. Save the criterion judgments as `evidence.json`. Use the 20 category keys in the prompt's Scorecard section. This partial example covers one category.

```json
{
  "testing": {
    "scope": 15,
    "functionality": 10,
    "quality": 20,
    "verification": "N/D",
    "robustness": "N/A"
  }
}
```

4. Scan the same checkout with the saved evidence and compare the two PBS-1.0 reports.

```sh
python benchmark.py scan . --evidence evidence.json --output report.json
python benchmark.py compare baseline.json report.json
```

Comparison accepts one or more JSON paths and prints Markdown. Missing values appear as N/D. Check key spelling carefully. Unknown keys are ignored and omitted criteria count as N/D.

## Interpret the results

Use integers 0 (documented absence), 5 (prototype or major gaps), 10 (partial), 15 (working with minor gaps) or 20 (fully evidenced). Justify each N/A in the audit. N/A removes a criterion from the denominator. N/D reduces coverage without adding zero points.

The example scores 75/100 for testing at 75% category coverage. Overall coverage is only 3.0% (3 of 99 applicable criteria), so the overall score of 75 is provisional. A category needs at least 60% coverage to contribute its mean known points multiplied by five. Eligible categories carry equal weight and contribute 100 possible points each, up to 2,000. With no eligible categories the overall score is unavailable. Otherwise it is provisional below 80% overall coverage or whenever any applicable category is incomplete.

## Limits and privacy

- The scanner reads tracked working-tree files, including local edits. It records HEAD and dirty status. Extension and path rules can misclassify tests, dependencies and generated files. Check unreadable paths and exclusions.
- Nonblank source counts include comments. Verified own-code SLOC and size class stay null. The scanner does not run target tests, verify judgments or calculate maturity and economics.
- Compare equivalent scopes, workloads, categories and coverage. AI judgments and replacement estimates can vary. Score bands are custom labels. Replacement cost does not establish market value.
- Review paths, project names, commit IDs and evidence before sharing. Only provide material approved for the chosen AI service.

## GitHub Actions

1. With Actions enabled and [benchmark.yml](.github/workflows/benchmark.yml) on the default branch, open **Actions → PBS benchmark → Run workflow**.
2. Select **main** and click **Run workflow**. Open the run and check that both the unit test and scan steps passed.
3. Read the summary and download **pbs-report** under **Artifacts**. Extract `pbs-report.json`. Expect a null overall score and `insufficient` status because the workflow supplies no evidence.

Pushes to main and manual runs execute unit tests on Python 3.12, scan this checkout without evidence, publish a Markdown job summary and upload the JSON as the `pbs-report` artifact. The workflow makes no AI calls. To use it elsewhere, copy both Python files and the workflow into the target repository.

## License

[MIT](LICENSE)

GitHub Actions workflow publication is pending additional workflow permission. See [installation and tests](INSTALL-AND-TEST.md).
