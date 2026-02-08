# lexer.py
# Tokenizes source code into a list of tokens

from token_types import Token, TokenType


class Lexer:
    """
    The Lexer (also called Scanner or Tokenizer) converts source code 
    into a sequence of tokens.
    
    It reads the input character by character and groups them into 
    meaningful tokens (keywords, identifiers, operators, etc.)
    """
    
    def __init__(self, source_code):
        """
        Initialize the lexer with source code.
        
        Args:
            source_code (str): The complete source code as a string
        """
        self.source = source_code       # The entire source code
        self.position = 0               # Current position in source
        self.line = 1                   # Current line number (for error reporting)
        self.column = 1                 # Current column number (for error reporting)
        
        # Map keywords to their token types
        self.keywords = {
            'int': TokenType.INT,
            'if': TokenType.IF,
            'else': TokenType.ELSE,
            'while': TokenType.WHILE,
            'return': TokenType.RETURN,
        }
    
    def current_char(self):
        """
        Returns the current character without advancing position.
        Returns None if we're at the end of the source.
        """
        if self.position >= len(self.source):
            return None
        return self.source[self.position]
    
    def peek_char(self):
        """
        Look at the next character without advancing position.
        Returns None if next position is beyond end.
        """
        if self.position + 1 >= len(self.source):
            return None
        return self.source[self.position + 1]
    
    def advance(self):
        """
        Move to the next character and update line/column tracking.
        """
        if self.position < len(self.source):
            # Check if we're moving to a new line
            if self.source[self.position] == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
            self.position += 1
    
    def skip_whitespace(self):
        """
        Skip over all whitespace characters (spaces, tabs, newlines).
        """
        while self.current_char() is not None and self.current_char().isspace():
            self.advance()
    
    def skip_comment(self):
        """
        Skip single-line comments that start with //
        """
        # If we see '//', skip until end of line
        if self.current_char() == '/' and self.peek_char() == '/':
            while self.current_char() is not None and self.current_char() != '\n':
                self.advance()
    
    def read_number(self):
        """
        Read a sequence of digits to form an integer.
        
        Returns:
            str: The complete number as a string (e.g., "123")
        """
        start_column = self.column
        number = ''
        
        # Keep reading digits
        while self.current_char() is not None and self.current_char().isdigit():
            number += self.current_char()
            self.advance()
        
        return number
    
    def read_identifier(self):
        """
        Read an identifier (variable name, function name) or keyword.
        Identifiers start with a letter or underscore, followed by 
        letters, digits, or underscores.
        
        Returns:
            str: The complete identifier (e.g., "myVariable", "int", "if")
        """
        identifier = ''
        
        # Keep reading alphanumeric characters and underscores
        while (self.current_char() is not None and 
               (self.current_char().isalnum() or self.current_char() == '_')):
            identifier += self.current_char()
            self.advance()
        
        return identifier
    
    def next_token(self):
        """
        Read and return the next token from the source code.
        This is the main method that drives the lexer.
        
        Returns:
            Token: The next token in the source
        """
        # Skip whitespace and comments
        while self.current_char() is not None:
            if self.current_char().isspace():
                self.skip_whitespace()
            elif self.current_char() == '/' and self.peek_char() == '/':
                self.skip_comment()
            else:
                break
        
        # Check if we reached end of file
        if self.current_char() is None:
            return Token(TokenType.EOF, '', self.line, self.column)
        
        # Save current position for token creation
        token_line = self.line
        token_column = self.column
        
        char = self.current_char()
        
        # ─────────────────────────────────────────────
        # 1. NUMBERS: If digit, read entire number
        # ─────────────────────────────────────────────
        if char.isdigit():
            number = self.read_number()
            return Token(TokenType.INTEGER, number, token_line, token_column)
        
        # ─────────────────────────────────────────────
        # 2. IDENTIFIERS/KEYWORDS: If letter or underscore
        # ─────────────────────────────────────────────
        if char.isalpha() or char == '_':
            identifier = self.read_identifier()
            
            # Check if it's a keyword
            if identifier in self.keywords:
                token_type = self.keywords[identifier]
            else:
                token_type = TokenType.IDENTIFIER
            
            return Token(token_type, identifier, token_line, token_column)
        
        # ─────────────────────────────────────────────
        # 3. OPERATORS: Single-character operators
        # ─────────────────────────────────────────────
        if char == '+':
            self.advance()
            return Token(TokenType.PLUS, '+', token_line, token_column)
        
        if char == '-':
            self.advance()
            return Token(TokenType.MINUS, '-', token_line, token_column)
        
        if char == '*':
            self.advance()
            return Token(TokenType.MULTIPLY, '*', token_line, token_column)
        
        if char == '/':
            self.advance()
            return Token(TokenType.DIVIDE, '/', token_line, token_column)
        
        if char == '=':
            self.advance()
            return Token(TokenType.ASSIGN, '=', token_line, token_column)
        
        # ─────────────────────────────────────────────
        # 4. DELIMITERS: Parentheses, braces, punctuation
        # ─────────────────────────────────────────────
        if char == '(':
            self.advance()
            return Token(TokenType.LPAREN, '(', token_line, token_column)
        
        if char == ')':
            self.advance()
            return Token(TokenType.RPAREN, ')', token_line, token_column)
        
        if char == '{':
            self.advance()
            return Token(TokenType.LBRACE, '{', token_line, token_column)
        
        if char == '}':
            self.advance()
            return Token(TokenType.RBRACE, '}', token_line, token_column)
        
        if char == ';':
            self.advance()
            return Token(TokenType.SEMICOLON, ';', token_line, token_column)
        
        if char == ',':
            self.advance()
            return Token(TokenType.COMMA, ',', token_line, token_column)
        
        # ─────────────────────────────────────────────
        # 5. ERROR: Unrecognized character
        # ─────────────────────────────────────────────
        raise Exception(f"Unexpected character '{char}' at line {token_line}, column {token_column}")
    
    def tokenize(self):
        """
        Tokenize the entire source code and return a list of all tokens.
        
        Returns:
            list[Token]: List of all tokens including EOF at the end
        """
        tokens = []
        
        # Keep reading tokens until we hit EOF
        while True:
            token = self.next_token()
            tokens.append(token)
            
            # Stop when we reach end of file
            if token.type == TokenType.EOF:
                break
        
        return tokens


# ═══════════════════════════════════════════════════════════
# DEMONSTRATION: Show how the lexer works
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    # Example source code
    source = """
    int main() {
        int x;
        x = 10 + 20;
        return x;
    }
    """
    
    print("Source Code:")
    print(source)
    print("\n" + "="*60)
    print("Tokens:")
    print("="*60)
    
    # Create lexer and tokenize
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    
    # Print all tokens
    for token in tokens:
        print(token)
