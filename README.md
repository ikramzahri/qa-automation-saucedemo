# QA automation: SauceDemo shop and Booking API

![Automated tests](https://github.com/ikramzahri/qa-automation-saucedemo/actions/workflows/tests.yml/badge.svg)

Automated test suite for a demo online shop ([SauceDemo](https://www.saucedemo.com)) and a REST API ([Restful Booker](https://restful-booker.herokuapp.com)), both public sites made for practicing test automation.

I built it to move from quality engineering in industry to software QA. The method is the one I used on plants: rank what can fail by its impact, test the critical paths first, and report each defect with clear steps and evidence.

## What it covers

| Area | Tests | Tools |
|---|---|---|
| Login, product list, cart, checkout | 14 UI tests | Selenium WebDriver, Page Object Model |
| Booking API (CRUD and access control) | 5 API tests | requests |
| Known defects | 3 tests marked `xfail`, documented in [bug reports](docs/bug_reports.md) | pytest |

Every push runs the full suite in GitHub Actions with headless Chrome. The HTML report and screenshots of failed tests are saved as build artifacts.

## Project structure

```
pages/            page objects (one class per screen)
tests/ui/         browser tests
tests/api/        REST API tests
docs/             test plan, test cases (CSV, importable into Jira/Xray), bug reports
.github/workflows CI pipeline
conftest.py       browser setup, screenshot on failure
```

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest                 # full suite, report in reports/report.html
pytest -m smoke        # main journeys only
pytest tests/api       # API tests only
pytest --headed        # watch the browser
```

Needs Python 3.10+ and Google Chrome.

## Documents

- [Test plan](docs/test_plan.md): scope, risk-based priorities, test data, exit criteria
- [Test cases](docs/test_cases.csv): 22 cases with steps and expected results
- [Bug reports](docs/bug_reports.md): defects found, with steps to reproduce

## Next steps

- Mobile tests with Appium on an Android emulator
- Same suite in Java with Selenium and JUnit
