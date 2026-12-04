::: {align="center"}
# 🛡️ SecureCode Analyzer

### A Python Static Code Analysis Tool for Detecting Common Security Vulnerabilities

**Write safer Python code. Detect risky patterns. Understand your code
before running it.**

```{=html}
<p>
```
`<img src="https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white" alt="Python">`{=html}
`<img src="https://img.shields.io/badge/Django-6.1-092E20?logo=django&logoColor=white" alt="Django">`{=html}
`<img src="https://img.shields.io/badge/Analysis-Static-informational" alt="Static analysis">`{=html}
`<img src="https://img.shields.io/badge/Project-Compiler%20Design-purple" alt="Compiler Design">`{=html}
```{=html}
</p>
```
:::

------------------------------------------------------------------------

## 📌 About the Project

**SecureCode Analyzer** is a web-based Python source-code analysis
application developed as a Compiler Design academic project. It examines
submitted Python code without executing it and identifies selected
coding patterns that may introduce security risks.

The application combines compiler-design concepts---including **lexical
analysis, syntax analysis, and basic semantic analysis**---with
rule-based security checks. It presents scan results in a dashboard and
stores scan history so users can review previous analyses and download
PDF reports.

> **Important:** This project is an educational static-analysis tool.
> Its findings are heuristic and should be reviewed by a developer; it
> is not a replacement for a professional security audit.

## ✨ Key Features

  -----------------------------------------------------------------------
  Feature                             Description
  ----------------------------------- -----------------------------------
  🧾 Code Editor                      Submit Python source code for
                                      analysis

  📂 File Upload                      Upload Python `.py` files for
                                      scanning

  🔤 Lexical Analysis                 Extract tokens and token
                                      information

  🌳 Syntax Analysis                  Parse Python code and identify
                                      syntax errors

  🧠 Basic Semantic Checks            Detect selected code-quality
                                      patterns

  🔍 Security Scanning                Check for configured risky code
                                      patterns

  🚦 Severity Classification          Categorize findings as Critical,
                                      High, Medium, or Low where
                                      applicable

  📊 Dashboard                        View scan statistics and recent
                                      activity

  🕘 Scan History                     Review previous scans and their
                                      results

  📄 PDF Reports                      Download scan reports
  -----------------------------------------------------------------------

## 🔐 Security Rules

The current rule set checks for patterns such as:

  Rule ID   Detection                              Severity
  --------- -------------------------------------- ----------
  SEC001    Hardcoded Password                     High
  SEC002    Hardcoded API Key                      High
  SEC003    Potentially Dangerous `eval()` Usage   Critical
  SEC004    Potentially Dangerous `exec()` Usage   Critical
  SEC005    Unsafe Shell Command Pattern           High
  SEC006    Possible SQL Injection Pattern         High

Detection is based on configured patterns and code inspection. A finding
indicates a **potential issue**, not proof that the application is
exploitable. False positives and missed issues are possible.

## 🧩 Compiler Design Concepts

This project demonstrates how selected compiler phases can be used in a
practical source-code analysis workflow.

1.  **Lexical Analysis** --- reads source code and extracts tokens.
2.  **Syntax Analysis** --- parses the source using Python's Abstract
    Syntax Tree (AST) and reports syntax errors.
3.  **Basic Semantic Analysis** --- performs simple checks on selected
    code structures.
4.  **Security Analysis** --- applies rule-based checks to identify
    potentially unsafe patterns.
5.  **Result Generation** --- organizes findings and scan information
    for display and reporting.

## 🔄 How It Works

``` text
       Python Source Code
                |
                v
       Code Editor / Upload
                |
                v
         Lexical Analysis
                |
                v
          Syntax Analysis
                |
                v
       Basic Semantic Checks
                |
                v
        Security Rule Checks
                |
                v
       Findings & Severity
                |
          +-----+------+
          |            |
          v            v
      Dashboard     PDF Report
          |
          v
      Scan History
```

If the submitted source contains a syntax error, the application reports
the error rather than continuing with later analysis stages.

## 🛠️ Technology Stack

-   **Language:** Python
-   **Web Framework:** Django
-   **Frontend:** HTML, CSS, JavaScript
-   **Parsing:** Python `tokenize` and `ast` modules
-   **Database:** SQLite
-   **PDF Generation:** ReportLab
-   **Development Environment:** Visual Studio Code

## 📁 Project Structure

``` text
SecureCode_Analyzer/
│
├── analyzer/
│   └── engine/
│       ├── lexer.py
│       ├── parser.py
│       ├── semantic.py
│       ├── vulnerability.py
│       └── rules.py
│
├── config/
│
├── scanner/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   ├── base.html
│   └── scanner/
│       ├── dashboard.html
│       ├── code_editor.html
│       ├── scan_results.html
│       ├── scan_history.html
│       └── reports.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
├── reports/
├── tests/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the repository

``` bash
git clone https://github.com/sandeepkuma123s/SecureCode_Analyzer.git
cd SecureCode_Analyzer
```

### 2. Create a virtual environment

``` bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

``` powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this in the current terminal and
try again:

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

### 5. Apply database migrations

``` bash
python manage.py migrate
```

### 6. Start the development server

``` bash
python manage.py runserver
```

### 7. Open the application

Visit:

``` text
http://127.0.0.1:8000/
```

## 🚀 Using the Application

1.  Open the SecureCode Analyzer dashboard.
2.  Navigate to **Code Scanner**.
3.  Paste Python code or upload a `.py` file.
4.  Start the scan.
5.  Review the analysis summary and detected findings.
6.  Open **Scan History** to revisit earlier scans.
7.  Use **Security Reports** to download an available PDF report.

## 🎓 Project Objectives

-   Demonstrate core compiler-design phases through a practical
    application.
-   Analyze Python source code without executing the submitted program.
-   Identify selected insecure coding patterns.
-   Present findings in a clear, user-friendly interface.
-   Maintain scan records and generate downloadable reports.

## ⚠️ Scope & Limitations

-   The analyzer uses a limited set of static rules and heuristics.
-   It does not execute submitted source code.
-   It does not guarantee detection of every vulnerability.
-   Some findings may be false positives and require manual review.
-   It is intended for learning and demonstration, not production
    security certification.

## 🔮 Future Enhancements

-   Add more security rules and configurable rule sets.
-   Improve AST-based data-flow and control-flow analysis.
-   Add downloadable JSON and CSV reports.
-   Provide code-line highlighting and remediation suggestions.
-   Expand automated test coverage.
-   Add support for more programming languages.

## 👨‍💻 Academic Project

**Project Name:** SecureCode Analyzer\
**Domain:** Compiler Design / Python Static Code Analysis\
**Purpose:** Academic learning and demonstration

## 📦 Repository

[View SecureCode Analyzer on
GitHub](https://github.com/sandeepkuma123s/SecureCode_Analyzer)

------------------------------------------------------------------------

::: {align="center"}
**Built to explore the connection between Compiler Design and Secure
Coding.**

⭐ If you find this project useful, consider giving the repository a
star.
:::
