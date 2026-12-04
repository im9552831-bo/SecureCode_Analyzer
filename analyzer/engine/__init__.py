
from .lexer import perform_lexical_analysis
from .parser import perform_syntax_analysis
from .semantic import perform_semantic_analysis
from .vulnerability import detect_vulnerabilities


def analyze_python_code(source_code):
    """
    Run all analysis stages on Python source code.
    Submitted code is never executed.
    """

    if not isinstance(source_code, str) or not source_code.strip():
        return {
            "success": False,
            "error": "Please provide valid Python source code.",
        }

    # Stage 1: Lexical Analysis
    lexical_result = perform_lexical_analysis(source_code)

    # Stage 2: Syntax Analysis
    syntax_result = perform_syntax_analysis(source_code)

    if not syntax_result["success"]:
        return {
            "success": False,
            "error": syntax_result["error"],
            "error_line": syntax_result["line"],
            "error_column": syntax_result["column"],
            "lexical_analysis": lexical_result,
            "syntax_analysis": syntax_result,
            "semantic_analysis": None,
            "vulnerability_analysis": None,
        }

    # Stage 3: Semantic Analysis
    semantic_result = perform_semantic_analysis(source_code)

    # Stage 4: Vulnerability Detection
    vulnerability_result = detect_vulnerabilities(source_code)

    return {
        "success": True,
        "error": None,
        "lexical_analysis": lexical_result,
        "syntax_analysis": syntax_result,
        "semantic_analysis": semantic_result,
        "vulnerability_analysis": vulnerability_result,
    }
