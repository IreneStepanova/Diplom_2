# API tests for Stellar Burgers

Tests cover user registration, user login, and order creation for the
[Stellar Burgers API](https://stellarburgers.education-services.ru/).

## Run tests

```bash
python -m pip install -r requirements.txt
pytest
```

Pytest writes Allure results to `allure-results`.

## Generate the Allure report

```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```
