# ast_nodes.py
# Defines all AST (Abstract Syntax Tree) node classes
#
# IMPORTANT DESIGN PRINCIPLES:
# 1. AST nodes contain ONLY DATA (no logic, no printing)
# 2. Each node has an accept(visitor) method for the Visitor pattern
# 3. The Visitor pattern allows us to add operations without modifying these classes

"""
AST Node Hierarchy:

    ASTNode (abstract base)
    ├── Expression (abstract)
    │   ├── BinaryOp          (e.g., 3 + 4, x * y)
    │   ├── IntegerLiteral    (e.g., 42, 100)
    │   └── Identifier        (e.g., x, myVar)
    │
    └── Statement (abstract)
        ├── Program           (root of entire program)
        ├── FunctionDecl      (function definition)
        ├── Block             (group of statements in {})
        ├── VarDecl           (variable declaration)
        ├── Assignment        (variable assignment)
        ├── IfStatement       (if-else)
        ├── WhileStatement    (while loop)
        └── ReturnStatement   (return)
"""


# ═══════════════════════════════════════════════════════════
# BASE CLASSES
# ═══════════════════════════════════════════════════════════

class ASTNode:
    """
    Base class for all AST nodes.
    Every node must implement accept() for the Visitor pattern.
    """
    def accept(self, visitor):
        """
        Accept a visitor to perform operations on this node.
        This is the core of the Visitor pattern.
        """
        raise NotImplementedError("Subclasses must implement accept()")


class Expression(ASTNode):
    """
    Base class for all expression nodes.
    Expressions evaluate to values (e.g., 3+4, x, myVar*2)
    """
    pass


class Statement(ASTNode):
    """
    Base class for all statement nodes.
    Statements perform actions but don't evaluate to values
    (e.g., variable declaration, assignment, if, while)
    """
    pass


# ═══════════════════════════════════════════════════════════
# EXPRESSION NODES
# ═══════════════════════════════════════════════════════════

class BinaryOp(Expression):
    """
    Represents a binary operation: left operator right
    
    Examples:
        3 + 4       → BinaryOp(IntegerLiteral(3), '+', IntegerLiteral(4))
        x * y       → BinaryOp(Identifier('x'), '*', Identifier('y'))
        a + b * c   → BinaryOp(Identifier('a'), '+', 
                              BinaryOp(Identifier('b'), '*', Identifier('c')))
    """
    def __init__(self, left, operator, right):
        self.left = left          # Left operand (Expression)
        self.operator = operator  # Operator as string ('+', '-', '*', '/')
        self.right = right        # Right operand (Expression)
    
    def accept(self, visitor):
        return visitor.visit_binary_op(self)


class IntegerLiteral(Expression):
    """
    Represents an integer constant.
    
    Examples:
        42      → IntegerLiteral(42)
        1000    → IntegerLiteral(1000)
    """
    def __init__(self, value):
        self.value = value  # Integer value
    
    def accept(self, visitor):
        return visitor.visit_integer_literal(self)


class Identifier(Expression):
    """
    Represents a variable reference.
    
    Examples:
        x           → Identifier('x')
        myVariable  → Identifier('myVariable')
    """
    def __init__(self, name):
        self.name = name  # Variable name as string
    
    def accept(self, visitor):
        return visitor.visit_identifier(self)


# ═══════════════════════════════════════════════════════════
# STATEMENT NODES
# ═══════════════════════════════════════════════════════════

class Program(Statement):
    """
    Represents the entire program (root of AST).
    Contains a list of function declarations.
    
    Example:
        int main() { ... }
        int add(int a, int b) { ... }
        
        → Program([FunctionDecl('main', ...), FunctionDecl('add', ...)])
    """
    def __init__(self, functions):
        self.functions = functions  # List of FunctionDecl nodes
    
    def accept(self, visitor):
        return visitor.visit_program(self)


class FunctionDecl(Statement):
    """
    Represents a function declaration.
    
    Example:
        int add(int a, int b) {
            return a + b;
        }
        
        → FunctionDecl(
            return_type='int',
            name='add',
            parameters=[Parameter('int', 'a'), Parameter('int', 'b')],
            body=Block([ReturnStatement(...)])
          )
    """
    def __init__(self, return_type, name, parameters, body):
        self.return_type = return_type  # Return type as string ('int')
        self.name = name                # Function name
        self.parameters = parameters    # List of Parameter objects
        self.body = body                # Block node (function body)
    
    def accept(self, visitor):
        return visitor.visit_function_decl(self)


class Parameter:
    """
    Represents a function parameter.
    Not a full Statement/Expression, just a helper data structure.
    
    Example:
        int x   → Parameter('int', 'x')
    """
    def __init__(self, param_type, name):
        self.type = param_type  # Parameter type ('int')
        self.name = name        # Parameter name


class Block(Statement):
    """
    Represents a block of statements enclosed in { }.
    
    Example:
        {
            int x;
            x = 5;
            return x;
        }
        
        → Block([VarDecl(...), Assignment(...), ReturnStatement(...)])
    """
    def __init__(self, statements):
        self.statements = statements  # List of Statement nodes
    
    def accept(self, visitor):
        return visitor.visit_block(self)


class VarDecl(Statement):
    """
    Represents a variable declaration.
    
    Example:
        int x;      → VarDecl('int', 'x')
        int count;  → VarDecl('int', 'count')
    """
    def __init__(self, var_type, name):
        self.type = var_type  # Variable type ('int')
        self.name = name      # Variable name
    
    def accept(self, visitor):
        return visitor.visit_var_decl(self)


class Assignment(Statement):
    """
    Represents an assignment statement.
    
    Example:
        x = 5;          → Assignment('x', IntegerLiteral(5))
        y = x + 3;      → Assignment('y', BinaryOp(...))
    """
    def __init__(self, variable, expression):
        self.variable = variable      # Variable name (string)
        self.expression = expression  # Expression to assign (Expression node)
    
    def accept(self, visitor):
        return visitor.visit_assignment(self)


class IfStatement(Statement):
    """
    Represents an if-else statement.
    
    Example:
        if (x > 0) {
            return x;
        } else {
            return 0;
        }
        
        → IfStatement(
            condition=BinaryOp(...),
            then_statement=Block([...]),
            else_statement=Block([...])
          )
    
    Note: else_statement can be None if there's no else clause
    """
    def __init__(self, condition, then_statement, else_statement=None):
        self.condition = condition              # Expression (the condition)
        self.then_statement = then_statement    # Statement (executed if true)
        self.else_statement = else_statement    # Statement (executed if false) or None
    
    def accept(self, visitor):
        return visitor.visit_if_statement(self)


class WhileStatement(Statement):
    """
    Represents a while loop.
    
    Example:
        while (x > 0) {
            x = x - 1;
        }
        
        → WhileStatement(
            condition=BinaryOp(...),
            body=Block([...])
          )
    """
    def __init__(self, condition, body):
        self.condition = condition  # Expression (loop condition)
        self.body = body            # Statement (loop body)
    
    def accept(self, visitor):
        return visitor.visit_while_statement(self)


class ReturnStatement(Statement):
    """
    Represents a return statement.
    
    Example:
        return x;       → ReturnStatement(Identifier('x'))
        return 5 + 3;   → ReturnStatement(BinaryOp(...))
    """
    def __init__(self, expression):
        self.expression = expression  # Expression to return
    
    def accept(self, visitor):
        return visitor.visit_return_statement(self)
