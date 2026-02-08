# visitor.py
# Implements the Visitor pattern for AST traversal
#
# KEY CONCEPT:
# The Visitor pattern separates operations (like printing, interpreting, 
# code generation) from the AST node structure.
#
# Benefits:
# - Add new operations without modifying AST classes
# - Keep AST nodes simple (data only)
# - All logic for one operation is in one place

from ast_nodes import *


# ═══════════════════════════════════════════════════════════
# VISITOR BASE CLASS (INTERFACE)
# ═══════════════════════════════════════════════════════════

class Visitor:
    """
    Base class for all visitors.
    
    Each visitor must implement a visit method for every AST node type.
    This defines the "interface" that all visitors must follow.
    """
    
    # Visit methods for Expression nodes
    def visit_binary_op(self, node):
        raise NotImplementedError("visit_binary_op not implemented")
    
    def visit_integer_literal(self, node):
        raise NotImplementedError("visit_integer_literal not implemented")
    
    def visit_identifier(self, node):
        raise NotImplementedError("visit_identifier not implemented")
    
    # Visit methods for Statement nodes
    def visit_program(self, node):
        raise NotImplementedError("visit_program not implemented")
    
    def visit_function_decl(self, node):
        raise NotImplementedError("visit_function_decl not implemented")
    
    def visit_block(self, node):
        raise NotImplementedError("visit_block not implemented")
    
    def visit_var_decl(self, node):
        raise NotImplementedError("visit_var_decl not implemented")
    
    def visit_assignment(self, node):
        raise NotImplementedError("visit_assignment not implemented")
    
    def visit_if_statement(self, node):
        raise NotImplementedError("visit_if_statement not implemented")
    
    def visit_while_statement(self, node):
        raise NotImplementedError("visit_while_statement not implemented")
    
    def visit_return_statement(self, node):
        raise NotImplementedError("visit_return_statement not implemented")


# ═══════════════════════════════════════════════════════════
# PRINT VISITOR - Prints AST as a tree structure
# ═══════════════════════════════════════════════════════════

class PrintVisitor(Visitor):
    """
    Visitor that prints the AST in a readable tree format.
    
    Uses indentation to show the hierarchical structure.
    This is useful for debugging and understanding the AST.
    """
    
    def __init__(self):
        """Initialize with indentation level 0."""
        self.indent_level = 0
        self.indent_string = "  "  # Two spaces per level
    
    def indent(self):
        """Return the current indentation string."""
        return self.indent_string * self.indent_level
    
    def print_line(self, text):
        """Print a line with current indentation."""
        print(f"{self.indent()}{text}")
    
    # ───────────────────────────────────────────────────────
    # EXPRESSION NODES
    # ───────────────────────────────────────────────────────
    
    def visit_binary_op(self, node):
        """
        Print a binary operation.
        
        Example output:
            BinaryOp (+)
              IntegerLiteral: 3
              IntegerLiteral: 4
        """
        self.print_line(f"BinaryOp ({node.operator})")
        
        # Print left operand (indented)
        self.indent_level += 1
        node.left.accept(self)
        
        # Print right operand (same indentation)
        node.right.accept(self)
        self.indent_level -= 1
    
    def visit_integer_literal(self, node):
        """
        Print an integer literal.
        
        Example output:
            IntegerLiteral: 42
        """
        self.print_line(f"IntegerLiteral: {node.value}")
    
    def visit_identifier(self, node):
        """
        Print an identifier (variable reference).
        
        Example output:
            Identifier: x
        """
        self.print_line(f"Identifier: {node.name}")
    
    # ───────────────────────────────────────────────────────
    # STATEMENT NODES
    # ───────────────────────────────────────────────────────
    
    def visit_program(self, node):
        """
        Print the entire program.
        
        Example output:
            Program
              FunctionDecl: main
                ...
        """
        self.print_line("Program")
        
        # Print each function
        self.indent_level += 1
        for function in node.functions:
            function.accept(self)
        self.indent_level -= 1
    
    def visit_function_decl(self, node):
        """
        Print a function declaration.
        
        Example output:
            FunctionDecl: add (returns int)
              Parameters:
                int a
                int b
              Body:
                Block
                  ...
        """
        self.print_line(f"FunctionDecl: {node.name} (returns {node.return_type})")
        
        self.indent_level += 1
        
        # Print parameters
        if node.parameters:
            self.print_line("Parameters:")
            self.indent_level += 1
            for param in node.parameters:
                self.print_line(f"{param.type} {param.name}")
            self.indent_level -= 1
        else:
            self.print_line("Parameters: (none)")
        
        # Print body
        self.print_line("Body:")
        self.indent_level += 1
        node.body.accept(self)
        self.indent_level -= 1
        
        self.indent_level -= 1
    
    def visit_block(self, node):
        """
        Print a block of statements.
        
        Example output:
            Block
              VarDecl: x (int)
              Assignment: x
                ...
        """
        self.print_line("Block")
        
        self.indent_level += 1
        for statement in node.statements:
            statement.accept(self)
        self.indent_level -= 1
    
    def visit_var_decl(self, node):
        """
        Print a variable declaration.
        
        Example output:
            VarDecl: x (int)
        """
        self.print_line(f"VarDecl: {node.name} ({node.type})")
    
    def visit_assignment(self, node):
        """
        Print an assignment statement.
        
        Example output:
            Assignment: x
              BinaryOp (+)
                IntegerLiteral: 3
                IntegerLiteral: 4
        """
        self.print_line(f"Assignment: {node.variable}")
        
        # Print the expression being assigned
        self.indent_level += 1
        node.expression.accept(self)
        self.indent_level -= 1
    
    def visit_if_statement(self, node):
        """
        Print an if statement.
        
        Example output:
            IfStatement
              Condition:
                BinaryOp (>)
                  ...
              Then:
                Block
                  ...
              Else:
                Block
                  ...
        """
        self.print_line("IfStatement")
        
        self.indent_level += 1
        
        # Print condition
        self.print_line("Condition:")
        self.indent_level += 1
        node.condition.accept(self)
        self.indent_level -= 1
        
        # Print then branch
        self.print_line("Then:")
        self.indent_level += 1
        node.then_statement.accept(self)
        self.indent_level -= 1
        
        # Print else branch (if exists)
        if node.else_statement:
            self.print_line("Else:")
            self.indent_level += 1
            node.else_statement.accept(self)
            self.indent_level -= 1
        
        self.indent_level -= 1
    
    def visit_while_statement(self, node):
        """
        Print a while statement.
        
        Example output:
            WhileStatement
              Condition:
                BinaryOp (>)
                  ...
              Body:
                Block
                  ...
        """
        self.print_line("WhileStatement")
        
        self.indent_level += 1
        
        # Print condition
        self.print_line("Condition:")
        self.indent_level += 1
        node.condition.accept(self)
        self.indent_level -= 1
        
        # Print body
        self.print_line("Body:")
        self.indent_level += 1
        node.body.accept(self)
        self.indent_level -= 1
        
        self.indent_level -= 1
    
    def visit_return_statement(self, node):
        """
        Print a return statement.
        
        Example output:
            ReturnStatement
              Identifier: x
        """
        self.print_line("ReturnStatement")
        
        # Print the expression being returned
        self.indent_level += 1
        node.expression.accept(self)
        self.indent_level -= 1


# ═══════════════════════════════════════════════════════════
# DEMONSTRATION: Print an AST
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    from lexer import Lexer
    from parser import Parser
    
    # Example program with various features
    source = """
    int main() {
        int x;
        int y;
        x = 10;
        y = x + 5 * 2;
        
        if (y) {
            return y;
        } else {
            return 0;
        }
    }
    
    int add(int a, int b) {
        int result;
        result = a + b;
        return result;
    }
    """
    
    print("Source Code:")
    print(source)
    print("\n" + "="*60)
    print("Abstract Syntax Tree:")
    print("="*60 + "\n")
    
    # Tokenize
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    
    # Parse
    parser = Parser(tokens)
    ast = parser.parse()
    
    # Print AST using PrintVisitor
    visitor = PrintVisitor()
    ast.accept(visitor)
