import re

from stack import Stack

# ---------------------------------------------------------------------------
# Infix to Postfix conversion, done using the Stack from stack.py
# (the classic "Shunting-yard" style algorithm).
#
# We scan the infix expression left to right:
#   - operands go straight to the output
#   - '(' is pushed onto the operator stack
#   - ')' pops operators to the output until the matching '(' is found
#   - an operator pops any waiting operators of >= precedence to the
#     output first (so higher-precedence work gets done first, i.e. PEMDAS),
#     then gets pushed itself
# At the end, whatever operators are left on the stack are popped to output.
# ---------------------------------------------------------------------------

OPERATORS = {'+', '-', '*', '/', '^'}
OPERAND_PATTERN = re.compile(r'^[A-Za-z0-9]+$')
TOKEN_PATTERN = re.compile(r'\d+\.?\d*|[A-Za-z]+|[()+\-*/^]')

# PEMDAS: higher number = evaluated first / binds tighter
PRECEDENCE = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
RIGHT_ASSOCIATIVE = {'^'}  # A ^ B ^ C means A ^ (B ^ C) by default


def _tokenize(expression):
    """Split "A + (B * C)" into ['A', '+', '(', 'B', '*', 'C', ')'],
    rejecting any character that isn't a letter, digit, operator or
    parenthesis."""
    stripped = expression.replace(' ', '')
    if not stripped:
        raise ValueError('Empty expression.')

    tokens = TOKEN_PATTERN.findall(stripped)
    if sum(len(t) for t in tokens) != len(stripped):
        # Something in the string didn't match any valid token shape
        leftover = TOKEN_PATTERN.sub('', stripped)
        raise ValueError('Invalid character(s) "%s" in expression.' % leftover)

    return tokens


def infix_to_postfix(expression):
    tokens = _tokenize(expression)

    output = []
    op_stack = Stack()
    prev_token = None  # used to sanity-check operand/operator order

    for token in tokens:
        if token == '(':
            op_stack.push(token)

        elif token == ')':
            if op_stack.is_empty():
                raise ValueError('Unmatched ")" in expression.')
            while not op_stack.is_empty() and op_stack.peek() != '(':
                output.append(op_stack.pop())
            if op_stack.is_empty():
                raise ValueError('Unmatched ")" in expression.')
            op_stack.pop()  # discard the matching '('

        elif token in OPERATORS:
            if prev_token is None or prev_token in OPERATORS or prev_token == '(':
                raise ValueError('Operator "%s" is missing an operand before it.' % token)
            while (not op_stack.is_empty() and op_stack.peek() in OPERATORS and
                   (PRECEDENCE[op_stack.peek()] > PRECEDENCE[token] or
                    (PRECEDENCE[op_stack.peek()] == PRECEDENCE[token] and token not in RIGHT_ASSOCIATIVE))):
                output.append(op_stack.pop())
            op_stack.push(token)

        else:
            if not OPERAND_PATTERN.match(token):
                raise ValueError('Invalid token "%s".' % token)
            if prev_token is not None and (prev_token not in OPERATORS and prev_token != '('):
                raise ValueError('Missing an operator between "%s" and "%s".' % (prev_token, token))
            output.append(token)

        prev_token = token

    while not op_stack.is_empty():
        top = op_stack.pop()
        if top == '(':
            raise ValueError('Unmatched "(" in expression.')
        output.append(top)

    if not output:
        raise ValueError('Empty expression.')

    return ' '.join(output)