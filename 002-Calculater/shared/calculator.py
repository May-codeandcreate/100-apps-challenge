
import ast
import operator


# Supported binary operators
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

# Supported unary operators
UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def evaluate(node):

    # Handle numbers
    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numbers are allowed.")

        return node.value

    # Handle binary operations
    elif isinstance(node, ast.BinOp):

        operator_type = type(node.op)

        if operator_type not in OPERATORS:
            raise ValueError("Unsupported operator.")

        left = evaluate(node.left)
        right = evaluate(node.right)

        # Prevent extremely large exponents
        if operator_type == ast.Pow:
            if abs(right) > 100:
                raise ValueError("Exponent is too large.")

        return OPERATORS[operator_type](left, right)

    # Handle positive and negative numbers
    elif isinstance(node, ast.UnaryOp):

        operator_type = type(node.op)

        if operator_type not in UNARY_OPERATORS:
            raise ValueError("Unsupported unary operator.")

        operand = evaluate(node.operand)

        return UNARY_OPERATORS[operator_type](operand)

    else:
        raise ValueError("Invalid expression.")


def calculate(expression):

    if len(expression) > 200:
        raise ValueError("Expression is too long.")

    tree = ast.parse(expression, mode="eval")

    result = evaluate(tree.body)

    return result
