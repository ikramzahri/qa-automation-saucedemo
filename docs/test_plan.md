# Test plan: SauceDemo shop and Restful Booker API

## Scope

| In scope | Out of scope |
|---|---|
| Login (valid and invalid credentials, locked account) | Performance and load testing |
| Product list: sorting, images, cart badge | Visual regression |
| Cart and checkout, including form validation | Mobile browsers |
| Booking API: create, read, update, delete, authentication | Payment providers |

## Approach

- **Risk-based priority.** Each feature was ranked by how much damage a failure would cause a real shop. Login and checkout come first: if they break, no sale happens. Sorting and images come after.
- **UI tests** use Selenium WebDriver with the Page Object Model, so a change in the page touches one file, not every test.
- **API tests** use `requests` and check status codes, response bodies and access control (a write without a token must be refused).
- **Smoke suite** (`pytest -m smoke`) covers the main journeys in under a minute; the full suite runs on every push.
- **Known defects** are kept as `xfail` tests and documented in `bug_reports.md`, so a fix shows up as an unexpected pass.

## Test data

| Account | Purpose |
|---|---|
| `standard_user` | Happy path |
| `locked_out_user` | Locked account error |
| `problem_user` | Account the site ships with known defects |

## Entry and exit criteria

- Entry: the site and the API answer with HTTP 200.
- Exit: every smoke test passes; every failure has a bug report or a fix.

## Environment

Headless Chrome on `ubuntu-latest` in GitHub Actions, Python 3.12. An HTML report and screenshots of failures are kept as build artifacts.
