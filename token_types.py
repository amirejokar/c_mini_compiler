# token_types.py
# Defines all token types used by the lexer

from enum import Enum, auto

class TokenType(Enum):
    """
    Enumeration of all possible token types in our language.
    Using auto() to automatically assign unique values.
    """
    
    # Literals
    INTEGER = auto()      # 123, 456, etc.
    IDENTIFIER = auto()   # variable names, function names
    
    # Keywords
    INT = auto()          # int
    IF = auto()           # if
    ELSE = auto()         # else
    WHILE = auto()        # while
    RETURN = auto()       # return
    
    # Operators
    PLUS = auto()         # +
    MINUS = auto()        # -
    MULTIPLY = auto()     # *
    DIVIDE = auto()       # /
    ASSIGN = auto()       # =
    
    # Delimiters
    LPAREN = auto()       # (
    RPAREN = auto()       # )
    LBRACE = auto()       # {
    RBRACE = auto()       # }
    SEMICOLON = auto()    # ;
    COMMA = auto()        # ,
    
    # Special
    EOF = auto()          # End of file


class Token:
    """
    Represents a single token with its type, value, and position.
    """
    def __init__(self, token_type, value, line, column):
        self.type = token_type      # TokenType enum value
        self.value = value          # The actual text (e.g., "123", "if", "+")
        self.line = line            # Line number in source code
        self.column = column        # Column number in source code
    
    def __repr__(self):
        """String representation for debugging"""
        return f"Token({self.type.name}, '{self.value}', {self.line}:{self.column})"
