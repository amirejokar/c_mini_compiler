# parser.py
# Implements a Recursive Descent Parser that builds an AST from tokens
#
# KEY CONCEPT:
# Each grammar rule becomes a function.
# The parser consumes tokens and builds AST nodes recursively.

from token_types import Token, TokenType
from ast_nodes import *


class Parser:
    """
    Recursive Descent Parser.
    
    Converts a list of tokens into an Abstract Syntax Tree (AST).
    Each non-terminal in the grammar has a corresponding parse method.
    """
    
    def __init__(self, tokens):
        """
        Initialize parser with list of tokens.
        
        Args:
            tokens (list[Token]): List of tokens from the lexer
        """
        self.tokens = tokens      # List of all tokens
        self.position = 0         # Current position in token list
    
    # ═══════════════════════════════════════════════════════════
    # HELPER METHODS FOR TOKEN MANAGEMENT
    # ═══════════════════════════════════════════════════════════
    
    def current_token(self):
        """
        Get the current token without advancing.
        
        Returns:
            Token: Current token at self.position
        """
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        # Return last token (should be EOF) if we're past the end
        return self.tokens[-1]
    
    def peek_token(self, offset=1):
        """
        Look ahead at future tokens without advancing.
        
        Args:
            offset (int): How many tokens ahead to look (default: 1)
            
        Returns:
            Token: Token at position + offset, or EOF if out of bounds
        """
        pos = self.position + offset
        if pos < len(self.tokens):
            return self.tokens[pos]
        return self.tokens[-1]  # Return EOF
    
    def advance(self):
        """
        Move to the next token.
        """
        if self.position < len(self.tokens) - 1:
            self.position += 1
    
    def expect(self, expected_type):
        """
        Consume a token of the expected type, or raise an error.
        
        This is used when we MUST see a specific token type.
        
        Args:
            expected_type (TokenType): The token type we expect
            
        Returns:
            Token: The consumed token
            
        Raises:
            Exception: If current token doesn't match expected type
        """
        token = self.current_token()
        
        if token.type != expected_type:
            raise Exception(
                f"Parse error at line {token.line}, column {token.column}: "
                f"Expected {expected_type.name}, but got {token.type.name} ('{token.value}')"
            )
        
        self.advance()
        return token
    
    def match(self, *token_types):
        """
        Check if current token matches any of the given types.
        Does NOT consume the token.
        
        Args:
            *token_types: One or more TokenType values to check against
            
        Returns:
            bool: True if current token matches any type, False otherwise
        """
        current = self.current_token()
        return current.type in token_types
    
    # ═══════════════════════════════════════════════════════════
    # PARSING METHODS (ONE PER GRAMMAR RULE)
    # ═══════════════════════════════════════════════════════════
    
    def parse(self):
        """
        Entry point: Parse the entire program.
        
        Grammar:
            Program → FunctionDecl*
        
        Returns:
            Program: Root AST node containing all functions
        """
        functions = []
        
        # Keep parsing functions until we hit EOF
        while not self.match(TokenType.EOF):
            function = self.parse_function_decl()
            functions.append(function)
        
        return Program(functions)
    
    def parse_function_decl(self):
        """
        Parse a function declaration.
        
        Grammar:
            FunctionDecl → Type IDENTIFIER '(' ParameterList? ')' Block
        
        Example:
            int add(int a, int b) { return a + b; }
        
        Returns:
            FunctionDecl: AST node for the function
        """
        # Parse return type (currently only 'int')
        return_type_token = self.expect(TokenType.INT)
        return_type = return_type_token.value
        
        # Parse function name
        name_token = self.expect(TokenType.IDENTIFIER)
        function_name = name_token.value
        
        # Parse opening parenthesis
        self.expect(TokenType.LPAREN)
        
        # Parse parameter list (if any)
        parameters = []
        if not self.match(TokenType.RPAREN):
            parameters = self.parse_parameter_list()
        
        # Parse closing parenthesis
        self.expect(TokenType.RPAREN)
        
        # Parse function body (a block)
        body = self.parse_block()
        
        return FunctionDecl(return_type, function_name, parameters, body)
    
    def parse_parameter_list(self):
        """
        Parse function parameters.
        
        Grammar:
            ParameterList → Parameter (',' Parameter)*
            Parameter → Type IDENTIFIER
        
        Example:
            int a, int b, int c
        
        Returns:
            list[Parameter]: List of Parameter objects
        """
        parameters = []
        
        # Parse first parameter
        param_type = self.expect(TokenType.INT).value
        param_name = self.expect(TokenType.IDENTIFIER).value
        parameters.append(Parameter(param_type, param_name))
        
        # Parse remaining parameters (comma-separated)
        while self.match(TokenType.COMMA):
            self.advance()  # consume comma
            
            param_type = self.expect(TokenType.INT).value
            param_name = self.expect(TokenType.IDENTIFIER).value
            parameters.append(Parameter(param_type, param_name))
        
        return parameters
    
    def parse_block(self):
        """
        Parse a block of statements.
        
        Grammar:
            Block → '{' Statement* '}'
        
        Example:
            {
                int x;
                x = 5;
                return x;
            }
        
        Returns:
            Block: AST node containing list of statements
        """
        self.expect(TokenType.LBRACE)
        
        statements = []
        
        # Keep parsing statements until we see closing brace
        while not self.match(TokenType.RBRACE):
            statement = self.parse_statement()
            statements.append(statement)
        
        self.expect(TokenType.RBRACE)
        
        return Block(statements)
    
    def parse_statement(self):
        """
        Parse a single statement.
        
        Grammar:
            Statement → VarDecl
                      | Assignment
                      | IfStatement
                      | WhileStatement
                      | ReturnStatement
                      | Block
        
        This function looks at the current token to decide which 
        type of statement to parse.
        
        Returns:
            Statement: An AST node for the statement
        """
        # Variable declaration: starts with 'int'
        if self.match(TokenType.INT):
            return self.parse_var_decl()
        
        # If statement: starts with 'if'
        elif self.match(TokenType.IF):
            return self.parse_if_statement()
        
        # While loop: starts with 'while'
        elif self.match(TokenType.WHILE):
            return self.parse_while_statement()
        
        # Return statement: starts with 'return'
        elif self.match(TokenType.RETURN):
            return self.parse_return_statement()
        
        # Block: starts with '{'
        elif self.match(TokenType.LBRACE):
            return self.parse_block()
        
        # Assignment: starts with identifier
        # We need to look ahead to see if it's followed by '='
        elif self.match(TokenType.IDENTIFIER):
            # Peek ahead to check if next token is '='
            if self.peek_token().type == TokenType.ASSIGN:
                return self.parse_assignment()
            else:
                token = self.current_token()
                raise Exception(
                    f"Parse error at line {token.line}, column {token.column}: "
                    f"Unexpected identifier '{token.value}'. Expected assignment or statement."
                )
        
        # Unknown statement type
        else:
            token = self.current_token()
            raise Exception(
                f"Parse error at line {token.line}, column {token.column}: "
                f"Unexpected token {token.type.name} ('{token.value}'). Expected statement."
            )
    
    def parse_var_decl(self):
        """
        Parse a variable declaration.
        
        Grammar:
            VarDecl → Type IDENTIFIER ';'
        
        Example:
            int x;
        
        Returns:
            VarDecl: AST node for variable declaration
        """
        var_type = self.expect(TokenType.INT).value
        var_name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.SEMICOLON)
        
        return VarDecl(var_type, var_name)
    
    def parse_assignment(self):
        """
        Parse an assignment statement.
        
        Grammar:
            Assignment → IDENTIFIER '=' Expression ';'
        
        Example:
            x = 10 + 5;
        
        Returns:
            Assignment: AST node for assignment
        """
        var_name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.ASSIGN)
        expression = self.parse_expression()
        self.expect(TokenType.SEMICOLON)
        
        return Assignment(var_name, expression)
    
    def parse_if_statement(self):
        """
        Parse an if-else statement.
        
        Grammar:
            IfStatement → 'if' '(' Expression ')' Statement ('else' Statement)?
        
        Example:
            if (x > 0) {
                return x;
            } else {
                return 0;
            }
        
        Returns:
            IfStatement: AST node for if statement
        """
        self.expect(TokenType.IF)
        self.expect(TokenType.LPAREN)
        condition = self.parse_expression()
        self.expect(TokenType.RPAREN)
        
        then_statement = self.parse_statement()
        
        # Check for optional 'else' clause
        else_statement = None
        if self.match(TokenType.ELSE):
            self.advance()
            else_statement = self.parse_statement()
        
        return IfStatement(condition, then_statement, else_statement)
    
    def parse_while_statement(self):
        """
        Parse a while loop.
        
        Grammar:
            WhileStatement → 'while' '(' Expression ')' Statement
        
        Example:
            while (x > 0) {
                x = x - 1;
            }
        
        Returns:
            WhileStatement: AST node for while loop
        """
        self.expect(TokenType.WHILE)
        self.expect(TokenType.LPAREN)
        condition = self.parse_expression()
        self.expect(TokenType.RPAREN)
        
        body = self.parse_statement()
        
        return WhileStatement(condition, body)
    
    def parse_return_statement(self):
        """
        Parse a return statement.
        
        Grammar:
            ReturnStatement → 'return' Expression ';'
        
        Example:
            return x + 5;
        
        Returns:
            ReturnStatement: AST node for return statement
        """
        self.expect(TokenType.RETURN)
        expression = self.parse_expression()
        self.expect(TokenType.SEMICOLON)
        
        return ReturnStatement(expression)
    
    # ═══════════════════════════════════════════════════════════
    # EXPRESSION PARSING (WITH PRECEDENCE)
    # ═══════════════════════════════════════════════════════════
    
    def parse_expression(self):
        """
        Parse an expression (addition and subtraction).
        
        Grammar:
            Expression → Term (('+' | '-') Term)*
        
        This handles left-to-right associativity and gives + and -
        the same (lowest) precedence.
        
        Example:
            5 + 3 - 2  parses as  (5 + 3) - 2
        
        Returns:
            Expression: AST node for the expression
        """
        # Parse the first term
        left = self.parse_term()
        
        # Keep parsing + or - operations
        while self.match(TokenType.PLUS, TokenType.MINUS):
            operator = self.current_token().value
            self.advance()
            right = self.parse_term()
            
            # Build left-associative tree: wrap previous result as left operand
            left = BinaryOp(left, operator, right)
        
        return left
    
    def parse_term(self):
        """
        Parse a term (multiplication and division).
        
        Grammar:
            Term → Factor (('*' | '/') Factor)*
        
        This gives * and / higher precedence than + and -.
        
        Example:
            2 * 3 / 4  parses as  (2 * 3) / 4
        
        Returns:
            Expression: AST node for the term
        """
        # Parse the first factor
        left = self.parse_factor()
        
        # Keep parsing * or / operations
        while self.match(TokenType.MULTIPLY, TokenType.DIVIDE):
            operator = self.current_token().value
            self.advance()
            right = self.parse_factor()
            
            # Build left-associative tree
            left = BinaryOp(left, operator, right)
        
        return left
    
    def parse_factor(self):
        """
        Parse a factor (the highest precedence / atomic expressions).
        
        Grammar:
            Factor → INTEGER
                   | IDENTIFIER
                   | '(' Expression ')'
        
        Examples:
            42          → IntegerLiteral(42)
            x           → Identifier('x')
            (3 + 4)     → BinaryOp(...)
        
        Returns:
            Expression: AST node for the factor
        """
        # Integer literal
        if self.match(TokenType.INTEGER):
            value = int(self.current_token().value)
            self.advance()
            return IntegerLiteral(value)
        
        # Identifier (variable reference)
        elif self.match(TokenType.IDENTIFIER):
            name = self.current_token().value
            self.advance()
            return Identifier(name)
        
        # Parenthesized expression
        elif self.match(TokenType.LPAREN):
            self.advance()  # consume '('
            expression = self.parse_expression()
            self.expect(TokenType.RPAREN)  # consume ')'
            return expression
        
        # Error: unexpected token
        else:
            token = self.current_token()
            raise Exception(
                f"Parse error at line {token.line}, column {token.column}: "
                f"Expected expression, but got {token.type.name} ('{token.value}')"
            )


# ═══════════════════════════════════════════════════════════
# DEMONSTRATION: Parse a simple program
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    from lexer import Lexer
    
    # Example program
    source = """
    int main() {
        int x;
        int y;
        x = 10;
        y = x + 5 * 2;
        return y;
    }
    """
    
    print("Source Code:")
    print(source)
    print("\n" + "="*60)
    
    # Step 1: Tokenize
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    print(f"Tokenization complete: {len(tokens)} tokens\n")
    
    # Step 2: Parse
    parser = Parser(tokens)
    try:
        ast = parser.parse()
        print("✓ Parsing successful!")
        print(f"✓ Generated AST with {len(ast.functions)} function(s)")
        print(f"✓ Main function has {len(ast.functions[0].body.statements)} statement(s)")
    except Exception as e:
        print(f"✗ Parsing failed:")
        print(f"  {e}")
