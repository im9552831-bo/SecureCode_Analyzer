
import io
import tokenize


def perform_lexical_analysis(source_code):
    """
    Convert Python source code into tokens.
    Returns token details including type, value and line number.
    """

    tokens = []

    try:
        token_stream = tokenize.generate_tokens(
            io.StringIO(source_code).readline
        )

        for token in token_stream:
            if token.type in (
                tokenize.ENCODING,
                tokenize.ENDMARKER,
                tokenize.NL,
                tokenize.NEWLINE,
                tokenize.INDENT,
                tokenize.DEDENT,
            ):
                continue

            tokens.append({
                "type": tokenize.tok_name.get(
                    token.type, "UNKNOWN"
                ),
                "value": token.string,
                "line": token.start[0],
                "column": token.start[1],
            })

        return {
            "success": True,
            "tokens": tokens,
            "total_tokens": len(tokens),
            "error": None,
        }

    except (tokenize.TokenError, IndentationError, SyntaxError) as error:
        return {
            "success": False,
            "tokens": tokens,
            "total_tokens": len(tokens),
            "error": str(error),
        }
