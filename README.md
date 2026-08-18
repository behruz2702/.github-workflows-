# SauceDemo Selenium + Pytest

[![CI](https://github.com/behruz2702/.github-workflows-/actions/workflows/tests.yml/badge.svg)](https://github.com/behruz2702/.github-workflows-/actions/workflows/tests.yml)

Selenium + pytest UI automation for SauceDemo with Page Objects, failure screenshots, Allure reporting, GitHub Actions and Docker.

## Run locally

```bash
pip install -r requirements.txt
pytest -v --alluredir=allure-results
```

## Run with Docker

```bash
docker build -t saucedemo-tests .
docker run --rm saucedemo-tests
```

## CI

GitHub Actions sets `CI=true`, so Chrome runs headless. Failed runs upload `screenshots/` as an artifact. Successful runs generate an Allure report and deploy it to GitHub Pages.

## Structure

```text
.github/workflows/tests.yml
pages/
tests/
conftest.py
Dockerfile
requirements.txt
README.md
```
