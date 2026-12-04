# 🛡️ SecureCode Analyzer
### A Python-Based Static Code Analysis & Vulnerability Detection System

<p align="center">
  <strong>Detect Security Vulnerabilities. Analyze Code. Write Safer Python.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Django-6.1-green?logo=django&logoColor=white" />
  <img src="https://img.shields.io/badge/Project-Compiler%20Design-purple" />
  <img src="https://img.shields.io/badge/Analysis-Static-orange" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 🚀 Overview

**SecureCode Analyzer** is a web-based Python source code security analysis system developed as part of a Compiler Design project.

The application analyzes Python source code without executing it and identifies potentially dangerous coding practices using static analysis techniques.

It combines compiler design concepts such as **Lexical Analysis, Syntax Analysis, Semantic Analysis, and Vulnerability Detection** to provide an easy-to-use security scanning platform.

Users can enter Python code or upload `.py` files, scan them for potential vulnerabilities, view detailed results, track previous scans, and download PDF reports.

---

## ✨ Key Features

- 🔍 **Code Vulnerability Scanning** – Detects potentially insecure Python code.
- 🧩 **Lexical Analysis** – Identifies and processes source code tokens.
- 🌳 **Syntax Analysis** – Parses Python code using its Abstract Syntax Tree (AST).
- 🧠 **Semantic Analysis** – Performs basic semantic checks.
- 🔐 **Security Rule Engine** – Detects common security risks using predefined rules.
- 📁 **Python File Upload** – Upload and analyze `.py` files.
- 📊 **Professional Dashboard** – Displays scan statistics and vulnerability summaries.
- 📜 **Scan History** – Stores previous scan records.
- 📄 **PDF Reports** – Generates downloadable scan reports.
- 🎯 **Severity Classification** – Categorizes findings as Critical, High, Medium, or Low.

---

## 🛡️ Vulnerabilities Detected

| Rule ID | Vulnerability | Severity |
|---|---|---|
| SEC001 | Hardcoded Password | High |
| SEC002 | Hardcoded API Key | High |
| SEC003 | Dangerous `eval()` Usage | Critical |
| SEC004 | Dangerous `exec()` Usage | Critical |
| SEC005 | Unsafe Shell Command | High |
| SEC006 | Possible SQL Injection | High |

---

## 🏗️ Compiler Design Concepts

This project demonstrates the practical implementation of important compiler design concepts.

| Compiler Phase | Implementation |
|---|---|
| Lexical Analysis | Tokenization using Python `tokenize` |
| Syntax Analysis | Parsing using Python `ast` |
| Semantic Analysis | Basic semantic checks on AST |
| Security Analysis | Rule-based vulnerability detection |
| Output Generation | Scan results and PDF reports |

### 🔄 System Workflow

```text
       Python Source Code
               |
               ▼
        Lexical Analysis
               |
               ▼
         Syntax Analysis
               |
               ▼
        Semantic Analysis
               |
               ▼
      Vulnerability Detection
               |
               ▼
       Severity Classification
               |
               ▼
         Scan Results
               |
          ┌────┴────┐
          ▼         ▼
       Dashboard  PDF Report
```

---

## 🖥️ Application Modules

### 1. Dashboard
Provides an overview of total scans, detected vulnerabilities, severity statistics, and recent scan activity.

### 2. Code Scanner
Allows users to enter Python source code directly or upload Python files for analysis.

### 3. Lexical Analyzer
Converts source code into tokens and provides token information.

### 4. Syntax Analyzer
Checks Python syntax and generates an Abstract Syntax Tree.

### 5. Semantic Analyzer
Performs basic checks for unused-variable naming patterns and empty functions.

### 6. Vulnerability Detector
Uses predefined security rules and static analysis techniques to identify potentially unsafe code.

### 7. Scan History
Maintains records of previous scans and allows users to review their results.

### 8. Security Reports
Generates downloadable PDF reports containing scan information and detected vulnerabilities.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Django | Web application framework |
| SQLite | Database |
| HTML5 | Frontend structure |
| CSS3 | User interface design |
| JavaScript | Frontend interactions |
| Python AST | Syntax tree analysis |
| Python Tokenize | Lexical analysis |
| Regular Expressions | Pattern-based detection |
| ReportLab | PDF report generation |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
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
├── scanner/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── config/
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
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/sandeepkuma123s/SecureCode_Analyzer.git
```

### Step 2: Navigate to Project Directory

```bash
cd SecureCode_Analyzer
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

**Windows:**

```powershell
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

### Step 8: Open in Browser

```text
http://127.0.0.1:8000/
```

---

## 🧪 How to Use

1. Open SecureCode Analyzer in your browser.
2. Navigate to the Code Scanner.
3. Paste Python source code or upload a `.py` file.
4. Click the Analyze button.
5. Review detected vulnerabilities and severity levels.
6. Open scan history to view previous scans.
7. Download the PDF report for documentation.

---

## 📸 Application Screenshots

Add your actual project screenshots below to make the repository more attractive.

| Dashboard | Code Scanner |
|---|---|
| Add dashboard screenshot here | Add scanner screenshot here |

| Scan Results | Security Reports |
|---|---|
| Add results screenshot here | Add reports screenshot here |

---

## 🎯 Project Objectives

- Apply compiler design concepts in a practical application.
- Understand the structure and analysis of Python source code.
- Identify common insecure coding patterns.
- Develop a rule-based static vulnerability detection system.
- Build a user-friendly web interface for code analysis.
- Generate reports to support security review.

---

## ⚠️ Limitations

- Detection is based on predefined rules and static analysis heuristics.
- Some findings may be false positives and require manual review.
- The tool does not execute submitted Python code.
- It does not replace professional security auditing or comprehensive testing.
- It currently focuses on selected Python security patterns.

---

## 🔮 Future Enhancements

- Support for additional programming languages.
- More advanced vulnerability detection rules.
- Improved data-flow and control-flow analysis.
- Integration with additional security analysis tools.
- Enhanced scan comparison and reporting.
- Export reports in additional formats.

---

## 🎓 Academic Project

**Project Name:** SecureCode Analyzer  
**Domain:** Compiler Design & Software Security  
**Application Type:** Web-Based Static Code Analysis System  
**Primary Language:** Python  

---

## 👨‍💻 Repository

**GitHub Repository:**  
https://github.com/sandeepkuma123s/SecureCode_Analyzer

---

<p align="center">
  <strong>🔐 Secure Code. Better Software. Safer Development.</strong>
</p>

<p align="center">
  Developed as a Compiler Design Academic Project.
</p>
