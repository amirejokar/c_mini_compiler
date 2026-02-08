# Recursive Descent Parser with AST Generation

A complete implementation of a compiler front-end for a simplified C-like language.

## 📚 Project Overview

This project implements:
- **Lexical Analysis** (Tokenization)
- **Syntax Analysis** (Recursive Descent Parsing)
- **AST Generation** (Abstract Syntax Tree)
- **Visitor Pattern** (For AST traversal and operations)

### Educational Goals
✓ Understand how compilers work  
✓ Learn recursive descent parsing  
✓ Practice the Visitor design pattern  
✓ Build clean, readable code  

---

## 🗂️ Project Structure

```
project/
│
├── token_types.py      # Token definitions (TokenType enum, Token class)
├── lexer.py            # Lexical analyzer - converts source to tokens
├── ast_nodes.py        # AST node classes (Expression, Statement, etc.)
├── parser.py           # Recursive descent parser - builds AST from tokens
├── visitor.py          # Visitor pattern (base class + PrintVisitor)
├── test_cases.py       # Comprehensive test suite
├── main.py             # Main entry point
│
├── example1.c          # Simple example program
├── example2.c          # Complex example with control flow
├── example3.c          # Operator precedence example
│
└── README.md           # This file
```

---

## 🚀 How to Run

### Method 1: Compile a File
```bash
python main.py example1.c
```

### Method 2: Compile with Token Display
```bash
python main.py example1.c --tokens
```

### Method 3: Interactive Mode
```bash
python main.py
```
Then enter code, type `END` when finished.

### Method 4: Run Test Suite
```bash
python test_cases.py
```

### Method 5: Show Help
```bash
python main.py --help
```

---

## 📖 Language Features

The compiler supports a simplified C-like language:

### 1. Variable Declaration
```c
int x;
int y;
```

### 2. Assignment
```c
x = 10;
y = x + 5;
```

### 3. Arithmetic Expressions
```c
result = 2 + 3 * 4;     // Correct precedence: * before +
value = (a + b) / 2;    // Parentheses supported
```

Operators: `+`, `-`, `*`, `/`

### 4. If-Else Statements
```c
if (x) {
    y = 10;
} else {
    y = 0;
}
```

### 5. While Loops
```c
while (n) {
    result = result * n;
    n = n - 1;
}
```

### 6. Functions
```c
int add(int a, int b) {
    return a + b;
}
```

### 7. Return Statements
```c
return x + y;
```

### 8. Comments
```c
// Single-line comments are supported
```

---

## 🔍 Example Output

### Input (example1.c):
```c
int main() {
    int x;
    x = 10;
    return x;
}
```

### Output:
```
[1] LEXICAL ANALYSIS
✓ Tokenization successful: 16 tokens generated

[2] SYNTAX ANALYSIS
✓ Parsing successful: AST generated
  - Functions: 1
    • main(): 0 parameter(s), 3 statement(s)

[3] ABSTRACT SYNTAX TREE
Program
  FunctionDecl: main (returns int)
    Parameters: (none)
    Body:
      Block
        VarDecl: x (int)
        Assignment: x
          IntegerLiteral: 10
        ReturnStatement
          Identifier: x

✓✓✓ COMPILATION SUCCESSFUL ✓✓✓
```

---

## 🧪 Testing

Run the comprehensive test suite:
```bash
python test_cases.py
```

This runs 7 tests:
- ✅ 3 valid programs (simple, complex, precedence)
- ✅ 4 invalid programs (error detection)

---

## 📐 Grammar

The formal grammar (EBNF):

```ebnf
Program         → FunctionDecl*
FunctionDecl    → Type IDENTIFIER '(' ParameterList? ')' Block
ParameterList   → Parameter (',' Parameter)*
Parameter       → Type IDENTIFIER
Block           → '{' Statement* '}'
Statement       → VarDecl | Assignment | IfStatement 
                | WhileStatement | ReturnStatement | Block
VarDecl         → Type IDENTIFIER ';'
Assignment      → IDENTIFIER '=' Expression ';'
IfStatement     → 'if' '(' Expression ')' Statement ('else' Statement)?
WhileStatement  → 'while' '(' Expression ')' Statement
ReturnStatement → 'return' Expression ';'
Expression      → Term (('+' | '-') Term)*
Term            → Factor (('*' | '/') Factor)*
Factor          → INTEGER | IDENTIFIER | '(' Expression ')'
Type            → 'int'
```

---

## 🏗️ Architecture

### Lexer (lexer.py)
- Reads source code character by character
- Groups characters into tokens
- Skips whitespace and comments
- Tracks line/column for error reporting

### Parser (parser.py)
- Implements recursive descent parsing
- One function per grammar rule
- Builds AST while parsing
- Validates syntax and reports errors

### AST Nodes (ast_nodes.py)
- Pure data classes
- Represent program structure
- Support Visitor pattern via `accept()` method

### Visitor Pattern (visitor.py)
- Separates operations from AST structure
- `PrintVisitor` prints AST as tree
- Easy to add new visitors (interpreter, code generator, etc.)

---

## 🎯 Key Concepts Demonstrated

### 1. Recursive Descent Parsing
Each grammar rule becomes a function that:
- Looks at current token(s)
- Decides what to parse
- Recursively calls other parsing functions
- Builds and returns AST node

### 2. Operator Precedence
Handled by layered parsing:
- `parse_expression()` - addition/subtraction (lowest)
- `parse_term()` - multiplication/division (higher)
- `parse_factor()` - literals/identifiers (highest)

### 3. Visitor Pattern
- AST nodes contain only data
- Operations (print, evaluate, etc.) are in visitor classes
- Add new operations without modifying AST nodes

---

## 🔧 Extending the Project

Ideas for further development:

1. **Add More Operators**
   - Comparison: `<`, `>`, `==`, `!=`
   - Logical: `&&`, `||`, `!`

2. **Symbol Table**
   - Track variable declarations
   - Detect undefined variables
   - Type checking

3. **Interpreter**
   - Create `EvaluatorVisitor`
   - Execute the program

4. **Code Generation**
   - Create `CodeGenVisitor`
   - Generate assembly or bytecode

5. **More Types**
   - Add `float`, `char`, `bool`
   - Array support

6. **Function Calls**
   - Parse and execute function calls
   - Add to grammar and AST

---

## 📝 Requirements

- Python 3.6 or higher
- No external dependencies (pure Python)

---

## 🎓 Academic Use

This project is designed for learning compiler design concepts. It prioritizes:
- **Clarity** over efficiency
- **Simplicity** over features
- **Education** over production use

Perfect for:
- Compiler design courses
- Programming language theory
- Software engineering practice

---

## 📄 License

Educational project - free to use and modify for learning purposes.

---

## ✨ Author Notes

This implementation focuses on:
- Clean, readable code with extensive comments
- Clear error messages
- Step-by-step processing (tokenize → parse → visualize)
- Educational value

The code is intentionally verbose to help students understand each step.

---

**Happy Compiling! 🚀**
