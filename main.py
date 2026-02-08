# main.py
# Main entry point for the compiler
#
# This file provides a simple interface to:
# 1. Read source code from a file or string
# 2. Tokenize it (lexical analysis)
# 3. Parse it (syntax analysis)
# 4. Print the AST (using visitor pattern)

import sys
from lexer import Lexer
from parser import Parser
from visitor import PrintVisitor


def compile_source(source_code, show_tokens=False):
    """
    Compile source code and print the AST.
    
    Args:
        source_code (str): The source code to compile
        show_tokens (bool): Whether to print tokens before parsing
    """
    print("="*70)
    print("COMPILER OUTPUT")
    print("="*70)
    
    try:
        # ─────────────────────────────────────────────
        # STEP 1: LEXICAL ANALYSIS (Tokenization)
        # ─────────────────────────────────────────────
        print("\n[1] LEXICAL ANALYSIS")
        print("-"*70)
        
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        
        print(f"✓ Tokenization successful: {len(tokens)} tokens generated")
        
        if show_tokens:
            print("\nTokens:")
            for i, token in enumerate(tokens):
                if token.type.name != 'EOF':  # Don't print EOF token
                    print(f"  {i+1:3d}. {token}")
        
        # ─────────────────────────────────────────────
        # STEP 2: SYNTAX ANALYSIS (Parsing)
        # ─────────────────────────────────────────────
        print("\n[2] SYNTAX ANALYSIS")
        print("-"*70)
        
        parser = Parser(tokens)
        ast = parser.parse()
        
        print(f"✓ Parsing successful: AST generated")
        print(f"  - Functions: {len(ast.functions)}")
        for func in ast.functions:
            stmt_count = len(func.body.statements)
            param_count = len(func.parameters)
            print(f"    • {func.name}(): {param_count} parameter(s), {stmt_count} statement(s)")
        
        # ─────────────────────────────────────────────
        # STEP 3: AST VISUALIZATION (Visitor Pattern)
        # ─────────────────────────────────────────────
        print("\n[3] ABSTRACT SYNTAX TREE")
        print("-"*70)
        
        visitor = PrintVisitor()
        ast.accept(visitor)
        
        # ─────────────────────────────────────────────
        # SUCCESS
        # ─────────────────────────────────────────────
        print("\n" + "="*70)
        print("✓✓✓ COMPILATION SUCCESSFUL ✓✓✓")
        print("="*70)
        
        return ast
    
    except Exception as e:
        # ─────────────────────────────────────────────
        # ERROR HANDLING
        # ─────────────────────────────────────────────
        print("\n" + "="*70)
        print("✗✗✗ COMPILATION FAILED ✗✗✗")
        print("="*70)
        print(f"\nError: {e}")
        print("\nPlease fix the error and try again.")
        return None


def compile_file(filename, show_tokens=False):
    """
    Compile a source file.
    
    Args:
        filename (str): Path to the source file
        show_tokens (bool): Whether to print tokens before parsing
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        print(f"Reading source file: {filename}")
        print(f"File size: {len(source_code)} bytes")
        print("\nSource Code:")
        print("-"*70)
        print(source_code)
        print("-"*70)
        
        return compile_source(source_code, show_tokens)
    
    except FileNotFoundError:
        print(f"✗ Error: File '{filename}' not found")
        return None
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        return None


def interactive_mode():
    """
    Interactive mode: Enter code line by line, type 'END' to finish.
    """
    print("="*70)
    print("INTERACTIVE MODE")
    print("="*70)
    print("\nEnter your code below.")
    print("Type 'END' on a new line when finished.\n")
    
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    
    source_code = '\n'.join(lines)
    
    if source_code.strip():
        print("\n")
        compile_source(source_code)
    else:
        print("\n✗ No code entered")


def print_usage():
    """Print usage information."""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                   RECURSIVE DESCENT PARSER                       ║
║              with AST Generation & Visitor Pattern               ║
╚══════════════════════════════════════════════════════════════════╝

USAGE:
    python main.py                    Run interactive mode
    python main.py <file>             Compile a source file
    python main.py <file> --tokens    Show tokens before parsing

EXAMPLES:
    python main.py                    Enter code interactively
    python main.py example.c          Compile example.c
    python main.py test.c --tokens    Compile and show tokens

INTERACTIVE MODE:
    Type or paste your code, then type 'END' on a new line.

LANGUAGE FEATURES:
    • Variable declarations:  int x;
    • Assignments:            x = 10;
    • Expressions:            x + y * 2
    • If-else:                if (x) { ... } else { ... }
    • While loops:            while (x) { ... }
    • Functions:              int add(int a, int b) { ... }
    • Return:                 return x;

FILES IN PROJECT:
    token_types.py   - Token type definitions
    lexer.py         - Lexical analyzer (tokenizer)
    ast_nodes.py     - AST node class definitions
    parser.py        - Recursive descent parser
    visitor.py       - Visitor pattern implementation
    test_cases.py    - Comprehensive test suite
    main.py          - This file (main entry point)
""")


# ═══════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    if len(sys.argv) == 1:
        # No arguments: run interactive mode
        interactive_mode()
    
    elif sys.argv[1] in ['-h', '--help', 'help']:
        # Help requested
        print_usage()
    
    elif sys.argv[1] == '--test':
        # Run test suite
        print("Running test suite...\n")
        import test_cases
    
    else:
        # Compile a file
        filename = sys.argv[1]
        show_tokens = '--tokens' in sys.argv or '-t' in sys.argv
        compile_file(filename, show_tokens)
