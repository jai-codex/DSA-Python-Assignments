# Function to find precedence of operators
def precedence(op):
    if op == '^':
        return 3
    elif op in ['*', '/']:
        return 2
    elif op in ['+', '-']:
        return 1
    return 0

# Function to convert infix to postfix
def infix_to_postfix(expression):
    stack = []
    postfix = ""

    for ch in expression:

        # Operand
        if ch.isalnum():
            postfix += ch

        # Left Parenthesis
        elif ch == '(':
            stack.append(ch)

        # Right Parenthesis
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            stack.pop()  # Remove '('

        # Operator
        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                postfix += stack.pop()
            stack.append(ch)

    # Pop remaining operators
    while stack:
        postfix += stack.pop()

    return postfix


# Main Program
expression = input("Enter Infix Expression: ")
result = infix_to_postfix(expression)

print("Postfix Expression:", result)