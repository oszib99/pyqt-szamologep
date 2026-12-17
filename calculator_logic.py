import ast
import operator
from typing import Union

ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def evaluate_expression(expression: str) -> str:
    """Biztonságosan kiértékel egy matematikai kifejezést eval() nélkül."""
    cleaned = expression.replace("×", "*").replace("÷", "/").strip()
    if not cleaned:
        return ""

    try:
        tree = ast.parse(cleaned, mode="eval")
        result = _eval_node(tree.body)
    except ZeroDivisionError:
        return "Nullával nem osztható"
    except (SyntaxError, ValueError, TypeError):
        return "Hibás kifejezés"

    if isinstance(result, float):
        result = round(result, 10)
        if result.is_integer():
            result = int(result)

    return str(result)


def _eval_node(node: ast.AST) -> Union[int, float]:
    if (
        isinstance(node, ast.Constant)
        and isinstance(node.value, (int, float))
        and not isinstance(node.value, bool)
    ):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_OPERATORS:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        return ALLOWED_OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_OPERATORS:
        return ALLOWED_OPERATORS[type(node.op)](_eval_node(node.operand))

    raise ValueError("Nem támogatott művelet")