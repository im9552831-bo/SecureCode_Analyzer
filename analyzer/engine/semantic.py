
import ast


def perform_semantic_analysis(source_code):
    """
    Inspect the Python AST for basic semantic issues.
    This analysis does not execute source code.
    """

    try:
        tree = ast.parse(source_code)
    except SyntaxError as error:
        return {
            "success": False,
            "issues": [],
            "error": error.msg,
        }

    issues = []

    for node in ast.walk(tree):

        # Detect variables assigned but never meaningfully used
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            if node.id.startswith("unused_"):
                issues.append({
                    "type": "Potential Unused Variable",
                    "variable": node.id,
                    "line": node.lineno,
                    "description": (
                        f"Variable '{node.id}' appears to be marked as unused."
                    ),
                })

        # Detect empty function definitions
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body

            if (
                len(body) == 1
                and isinstance(body[0], ast.Pass)
            ):
                issues.append({
                    "type": "Empty Function",
                    "variable": node.name,
                    "line": node.lineno,
                    "description": (
                        f"Function '{node.name}' contains only a pass statement."
                    ),
                })

    return {
        "success": True,
        "issues": issues,
        "total_issues": len(issues),
        "error": None,
    }
