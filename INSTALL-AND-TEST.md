# Installation, usage and test reference

## Requirements
Python 3.10 or later, Git, and a local checkout of the project to audit. No pip dependencies, API keys, paid services or administrator permissions are required for the CLI.

## Installation — Windows PowerShell
```powershell
git clone https://github.com/rasmussencasper-web/project-benchmark-standard.git
Set-Location project-benchmark-standard
python --version
git --version
python -m unittest -v
python benchmark.py --help
```

## Installation — Linux and macOS
```bash
git clone https://github.com/rasmussencasper-web/project-benchmark-standard.git
cd project-benchmark-standard
python3 --version
git --version
python3 -m unittest -v
python3 benchmark.py --help
```

## Run the benchmark
```bash
python benchmark.py scan /path/to/target/repository --output report.json
python benchmark.py scan /path/to/target/repository --evidence evidence.json --output report.json
python benchmark.py compare report.json other-report.json
```
On Windows replace the target with a quoted path such as "C:/Projects/example"; on systems where Python 3 is named python3, substitute python3 throughout.

## What the tests verify

| Test | Expected outcome |
|---|---|
| Empty evidence | Overall score is unknown, not zero |
| Complete evidence | All maximum criterion values yield 100 |
| Partial evidence | Category below 60% coverage receives no score |
| Not applicable criterion | Remaining criteria are normalized correctly |
| Size classification boundary | 150,000 verified own-code SLOC maps to S5 |

The initial local test run reported 5/5 passing. These tests cover the original scoring examples and a size boundary; they do not prove security, performance, full language-aware source analysis, or the correctness of an AI-generated audit.

## Evidence and interpretation

The scanner reports tracked-file inventory, source file counts, nonblank source line proxy, language-extension distribution, test/documentation files, commit and working-tree status, plus scoring from supplied evidence. Nonblank lines include comments and cannot establish verified own-code SLOC. The full audit prompt covers 21 sections and produces additional metrics and economic estimates from evidence. Missing data is N/D, irrelevant data is N/A, and estimated data must be marked separately. Compare the same benchmark version, scope and evidence quality.

## GitHub Actions

Open Actions > PBS benchmark > Run workflow after publication. Download the report artifact from the completed workflow. Check test and scan exit status; an empty or provisional audit score is expected when no criterion evidence is supplied.

## Troubleshooting

If git is unavailable, install Git from git-scm.com. If Python is unavailable, install Python 3 from python.org or your OS package manager. If the target is not a Git repository, select its actual Git root. If GitHub returns 404 for this repository, verify that the initial commit has been pushed. Do not treat a repository creation response as proof that files were uploaded.
