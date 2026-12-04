
VULNERABILITY_RULES = [
    {
        "id": "SEC001",
        "name": "Hardcoded Password",
        "severity": "High",
        "description": "A password appears to be stored directly in the source code.",
        "recommendation": "Use environment variables or a secure secrets manager.",
    },
    {
        "id": "SEC002",
        "name": "Hardcoded API Key",
        "severity": "High",
        "description": "An API key or secret appears to be hardcoded.",
        "recommendation": "Store API keys securely outside the source code.",
    },
    {
        "id": "SEC003",
        "name": "Dangerous eval() Usage",
        "severity": "Critical",
        "description": "eval() dynamically evaluates Python expressions.",
        "recommendation": "Avoid eval() with untrusted input. Use safer alternatives.",
    },
    {
        "id": "SEC004",
        "name": "Dangerous exec() Usage",
        "severity": "Critical",
        "description": "exec() dynamically executes Python statements.",
        "recommendation": "Avoid exec() with untrusted input.",
    },
    {
        "id": "SEC005",
        "name": "Unsafe Shell Command",
        "severity": "High",
        "description": "A shell command is executed through a potentially unsafe function.",
        "recommendation": "Use subprocess with argument lists and avoid shell=True.",
    },
    {
        "id": "SEC006",
        "name": "Possible SQL Injection",
        "severity": "High",
        "description": "SQL queries may be constructed using string formatting or concatenation.",
        "recommendation": "Use parameterized queries instead of building SQL strings.",
    },
]
