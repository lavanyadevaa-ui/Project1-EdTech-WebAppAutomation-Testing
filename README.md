# GUVI Automation Testing Framework using Selenium & Pytest

## Project Overview

This project automates the testing of the GUVI Web Application (https://www.guvi.in) using Python, Selenium WebDriver, and Pytest.

The framework follows the Page Object Model (POM) design pattern to ensure maintainability, scalability, and reusability of test scripts.

The automation suite validates major functionalities including:

- Homepage Validation
- Login Validation
- Invalid Login Validation
- Menu Validation
- Logout Validation

---

# Features

## Homepage Validation

- Verify website accessibility
- Verify page title
- Verify Login button visibility
- Verify Sign Up button visibility

## Login Validation

- Login using valid credentials
- Login using invalid credentials
- Verify successful authentication

## Menu Validation

- Verify Courses menu
- Verify LIVE Classes menu
- Verify Practice menu

## Logout Validation

- Verify user logout functionality

---

# Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Selenium WebDriver | Browser Automation |
| Pytest | Test Execution Framework |
| Pytest HTML | Reporting |
| POM | Design Pattern |
| Git | Version Control |
| GitHub | Repository Management |

---

# Prerequisites

Ensure the following software is installed:

- Python 3.10+
- Google Chrome Browser
- ChromeDriver
- Git
- PyCharm / VS Code

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/GUVI_Automation.git
```

## Navigate to Project Directory

```bash
cd GUVI_Automation
```

## Create Virtual Environment

```bash
python -m venv .venv
```

## Activate Virtual Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Configuration

Update credentials inside:

```python
utilities/config.py
```

Example:

```python
BASE_URL = "https://www.guvi.in"

VALID_EMAIL = "your_email@gmail.com"
VALID_PASSWORD = "your_password"

INVALID_EMAIL = "invalid@gmail.com"
INVALID_PASSWORD = "invalid123"
```

---

# Running Tests

## Run Complete Test Suite

```bash
pytest
```

## Run All Tests in Verbose Mode

```bash
pytest -v
```

## Run Login Tests

```bash
pytest tests/test_login.py
```

## Run Menu Tests

```bash
pytest tests/test_menu.py
```

## Run Logout Tests

```bash
pytest tests/test_logout.py
```

## Generate HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

---

# Project Structure

```text
GUVI_Automation
│
├── pages
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests
│   ├── test_home_page.py
│   ├── test_login.py
│   ├── test_menu.py
│   └── test_logout.py
│
├── utilities
│   └── config.py
│
├── reports
│   └── report.html
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Test Scenarios Covered

## TC001 - Homepage Validation

### Objective

Verify that the GUVI homepage loads successfully.

### Expected Result

Website should open without errors.

---

## TC002 - Login Button Validation

### Objective

Verify Login button visibility.

### Expected Result

Login button should be visible and clickable.

---

## TC003 - Sign Up Button Validation

### Objective

Verify Sign Up button visibility.

### Expected Result

Sign Up button should be visible and clickable.

---

## TC004 - Valid Login

### Objective

Verify login using valid credentials.

### Expected Result

User should be redirected to the authenticated homepage.

---

## TC005 - Invalid Login

### Objective

Verify login using invalid credentials.

### Expected Result

User should remain on the login page.

---

## TC006 - Menu Validation

### Objective

Verify availability of navigation menus.

### Expected Result

The following menus should be visible:

- Courses
- LIVE Classes
- Practice

---

## TC007 - Logout Validation

### Objective

Verify user logout functionality.

### Expected Result

User should be redirected to the login page after logout.

---

# Framework Design

This framework follows the Page Object Model (POM) architecture.

## Advantages

- Reusable code
- Easy maintenance
- Better readability
- Improved scalability
- Separation of test logic and page locators

---

# Reporting

HTML reports are generated using pytest-html.

Generate report using:

```bash
pytest --html=reports/report.html --self-contained-html
```

Generated report location:

```text
reports/report.html
```

Report includes:

- Passed Tests
- Failed Tests
- Execution Time
- Error Details
- Test Summary

---

# Future Enhancements

- Allure Reports
- Jenkins CI/CD Integration
- GitHub Actions
- Data Driven Testing
- Excel Integration
- Parallel Execution using pytest-xdist
- BrowserStack Integration
- Docker Support
- API Testing Integration

---

# Author

**Lavanya PM**

### Skills

- Selenium WebDriver
- Playwright
- Pytest
- Python
- Automation Framework Design
- Page Object Model (POM)

GitHub:
https://github.com/lavanyadevaa-ui

LinkedIn:
https://www.linkedin.com/in/lavanya-pm-975282309/

---

# Conclusion

This automation framework provides a robust, scalable, and maintainable solution for testing the GUVI web application. By leveraging Selenium WebDriver, Pytest, and the Page Object Model, the framework ensures reliable automated testing, reusable code structure, and efficient validation of critical application workflows.
