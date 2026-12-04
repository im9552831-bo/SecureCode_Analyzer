
import ast


def perform_syntax_analysis(source_code):
    """
    Parse Python source code into an Abstract Syntax Tree (AST).
    Does not execute the submitted code.
    """

    try:
        syntax_tree = ast.parse(source_code)

        return {
            "success": True,
            "tree": syntax_tree,
            "total_nodes": sum(1 for _ in ast.walk(syntax_tree)),
            "error": None,
            "line": None,
            "column": None,
        }

    except SyntaxError as error:
        return {
            "success": False,
            "tree": None,
            "total_nodes": 0,
            "error": error.msg,
            "line": error.lineno,
            "column": error.offset,
        }
