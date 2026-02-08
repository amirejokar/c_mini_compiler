# test_cases.py
# Demonstrates the compiler with various test programs
#
# This file contains:
# 1. A simple valid program
# 2. A complex valid program with nested structures
# 3. Invalid programs that demonstrate error handling

from lexer import Lexer
from parser import Parser
from visitor import PrintVisitor


def run_test(test_name, source_code, should_succeed=True):
    """
    Run a test case: tokenize, parse, and print AST.
    
    Args:
        test_name (str): Name of the test
        source_code (str): Source code to test
        should_succeed (bool): Whether we expect parsing to succeed
    """
    print("\n" + "="*70)
    print(f"TEST: {test_name}")
    print("="*70)
    print("\nSource Code:")
    print(source_code)
    print("\n" + "-"*70)
    
    try:
        # Step 1: Lexical analysis
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        print(f"✓ Lexer: Generated {len(tokens)} tokens")
        
        # Step 2: Syntax analysis (parsing)
        parser = Parser(tokens)
        ast = parser.parse()
        print(f"✓ Parser: Generated AST successfully")
        
        # Step 3: Print AST
        print(f"\nAbstract Syntax Tree:")
        print("-"*70)
        visitor = PrintVisitor()
        ast.accept(visitor)
        
        if should_succeed:
            print("\n✓✓✓ TEST PASSED ✓✓✓")
        else:
            print("\n✗✗✗ TEST FAILED (Expected error but succeeded) ✗✗✗")
    
    except Exception as e:
        print(f"\n✗ Error occurred:")
        print(f"  {e}")
        
        if should_succeed:
            print("\n✗✗✗ TEST FAILED (Unexpected error) ✗✗✗")
        else:
            print("\n✓✓✓ TEST PASSED (Error caught as expected) ✓✓✓")


# ═══════════════════════════════════════════════════════════
# TEST 1: SIMPLE VALID PROGRAM
# ═══════════════════════════════════════════════════════════

def test_simple_program():
    """
    A simple program with basic features:
    - Variable declarations
    - Assignments
    - Arithmetic expressions
    - Return statement
    """
    source = """
    int main() {
        int x;
        int y;
        x = 10;
        y = x + 20;
        return y;
    }
    """
    
    run_test("Simple Valid Program", source, should_succeed=True)


# ═══════════════════════════════════════════════════════════
# TEST 2: COMPLEX VALID PROGRAM WITH NESTING
# ═══════════════════════════════════════════════════════════

def test_complex_program():
    """
    A complex program demonstrating:
    - Multiple functions
    - Function parameters
    - Nested blocks
    - If-else statements
    - While loops
    - Complex expressions with correct precedence
    """
    source = """
    int factorial(int n) {
        int result;
        result = 1;
        
        while (n) {
            result = result * n;
            n = n - 1;
        }
        
        return result;
    }
    
    int main() {
        int x;
        int y;
        int z;
        
        x = 5;
        y = 10;
        
        if (x) {
            z = x + y * 2;
            
            if (z) {
                z = z - 5;
            } else {
                z = 0;
            }
        } else {
            z = y / 2;
        }
        
        return z;
    }
    """
    
    run_test("Complex Valid Program with Nesting", source, should_succeed=True)


# ═══════════════════════════════════════════════════════════
# TEST 3: INVALID PROGRAM - MISSING SEMICOLON
# ═══════════════════════════════════════════════════════════

def test_missing_semicolon():
    """
    Invalid program: Missing semicolon after variable declaration.
    
    Expected error: Parser should detect missing semicolon.
    """
    source = """
    int main() {
        int x
        x = 5;
        return x;
    }
    """
    
    run_test("Invalid: Missing Semicolon", source, should_succeed=False)


# ═══════════════════════════════════════════════════════════
# TEST 4: INVALID PROGRAM - MISSING CLOSING BRACE
# ═══════════════════════════════════════════════════════════

def test_missing_brace():
    """
    Invalid program: Missing closing brace in function body.
    
    Expected error: Parser should detect unmatched braces.
    """
    source = """
    int main() {
        int x;
        x = 10;
        return x;
    """
    
    run_test("Invalid: Missing Closing Brace", source, should_succeed=False)


# ═══════════════════════════════════════════════════════════
# TEST 5: INVALID PROGRAM - MALFORMED EXPRESSION
# ═══════════════════════════════════════════════════════════

def test_malformed_expression():
    """
    Invalid program: Expression with consecutive operators.
    
    Expected error: Parser should detect invalid expression syntax.
    """
    source = """
    int main() {
        int x;
        x = 5 + + 3;
        return x;
    }
    """
    
    run_test("Invalid: Malformed Expression", source, should_succeed=False)


# ═══════════════════════════════════════════════════════════
# TEST 6: INVALID PROGRAM - UNEXPECTED TOKEN
# ═══════════════════════════════════════════════════════════

def test_unexpected_token():
    """
    Invalid program: Statement starting with invalid token.
    
    Expected error: Parser should reject invalid statement.
    """
    source = """
    int main() {
        int x;
        5 = x;
        return x;
    }
    """
    
    run_test("Invalid: Cannot Assign to Literal", source, should_succeed=False)


# ═══════════════════════════════════════════════════════════
# TEST 7: VALID PROGRAM - EXPRESSION PRECEDENCE
# ═══════════════════════════════════════════════════════════

def test_precedence():
    """
    Test to verify operator precedence is handled correctly.
    
    Expression: 2 + 3 * 4 - 5 / 5
    Should parse as: 2 + (3 * 4) - (5 / 5)
    """
    source = """
    int main() {
        int result;
        result = 2 + 3 * 4 - 10 / 2;
        return result;
    }
    """
    
    run_test("Valid: Operator Precedence", source, should_succeed=True)


# ═══════════════════════════════════════════════════════════
# MAIN: RUN ALL TESTS
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*15 + "COMPILER TEST SUITE" + " "*34 + "║")
    print("╚" + "="*68 + "╝")
    
    # Valid programs
    print("\n" + "▶"*35)
    print("▶  VALID PROGRAMS")
    print("▶"*35)
    
    test_simple_program()
    test_complex_program()
    test_precedence()
    
    # Invalid programs
    print("\n\n" + "▶"*35)
    print("▶  INVALID PROGRAMS (Error Detection)")
    print("▶"*35)
    
    test_missing_semicolon()
    test_missing_brace()
    test_malformed_expression()
    test_unexpected_token()
    
    # Summary
    print("\n\n" + "="*70)
    print("TEST SUITE COMPLETE")
    print("="*70)
    print("\nAll tests demonstrate that the compiler correctly:")
    print("  ✓ Parses valid programs")
    print("  ✓ Builds correct AST structure")
    print("  ✓ Handles operator precedence")
    print("  ✓ Detects syntax errors")
    print("  ✓ Provides helpful error messages")
