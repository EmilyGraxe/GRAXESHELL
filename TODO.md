# NovaScript — Project Backlog & Planning

## Project Overview
NovaScript is a general-purpose interpreted mini-programming language built to demonstrate core compiler construction stages: Lexical Analysis, Syntax Analysis, and Tree-Walk Interpretation.

---

## Status Legend
- [x] Completed
- [~] In Progress
- [ ] Planned / Future

---

## Milestone 1 — Project Setup & Planning
- [x] Define language purpose and target domain
- [x] Choose language paradigm (interpreted, imperative, expression-based)
- [x] Design keyword set (VAR, IF, FOR, WHILE, FUN, THEN, END, RETURN, BREAK, CONTINUE)
- [x] Set up Python project structure
- [x] Create GitHub repository and initial README
- [x] Add `strings_with_arrows.py` utility for error display

---

## Milestone 2 — Lexical Analysis (Lexer)
- [x] Implement `Position` class for line/column tracking
- [x] Implement `Token` class with type and value fields
- [x] Define all token type constants (TT_INT, TT_FLOAT, TT_STRING, TT_IDENTIFIER, etc.)
- [x] Define reserved KEYWORDS list
- [x] Implement `Lexer` class with character-by-character scanning
- [x] Handle integer and float literals (`make_number`)
- [x] Handle string literals with escape sequences (`make_string` — `\n`, `\t`, `\"`)
- [x] Handle identifiers and keyword recognition (`make_identifier`)
- [x] Handle all arithmetic operators: `+`, `-`, `*`, `/`, `^`
- [x] Handle comparison operators: `==`, `!=`, `<`, `>`, `<=`, `>=`
- [x] Handle arrow token `->` for inline function syntax
- [x] Handle delimiters: `(`, `)`, `[`, `]`, `,`, `=`
- [x] Handle newline and semicolon as statement terminators (TT_NEWLINE)
- [x] Skip whitespace and tab characters
- [x] Implement single-line comment skipping (`#`)
- [x] Implement `IllegalCharError` for unrecognised characters
- [x] Implement `ExpectedCharError` for malformed tokens (e.g. `!` not followed by `=`)
- [x] Append TT_EOF token at end of token stream

---

## Milestone 3 — Syntax Analysis (Parser)
- [x] Implement `ParseResult` class with error propagation and backtracking support
- [x] Implement `Parser` class with recursive-descent strategy
- [x] Define all AST node classes:
  - [x] `NumberNode`, `StringNode`, `ListNode`
  - [x] `VarAccessNode`, `VarAssignNode`
  - [x] `BinOpNode`, `UnaryOpNode`
  - [x] `IfNode`, `ForNode`, `WhileNode`
  - [x] `FuncDefNode`, `CallNode`
  - [x] `ReturnNode`, `ContinueNode`, `BreakNode`
- [x] Implement `statements()` — top-level multi-statement parsing
- [x] Implement `statement()` — handles RETURN, CONTINUE, BREAK, and expressions
- [x] Implement `expr()` — handles VAR assignment and AND/OR logic
- [x] Implement `comp_expr()` — handles NOT and comparison operators
- [x] Implement `arith_expr()` — handles `+` and `-`
- [x] Implement `term()` — handles `*` and `/`
- [x] Implement `factor()` — handles unary `+`/`-`
- [x] Implement `power()` — handles `^` (right-associative via `factor` as right-side func)
- [x] Implement `call()` — handles function call syntax with argument list
- [x] Implement `atom()` — handles literals, identifiers, parenthesised expressions, and keyword-expressions
- [x] Implement `list_expr()` — handles `[a, b, c]` list literals
- [x] Implement `if_expr()` / `if_expr_cases()` / `if_expr_b_or_c()` — full IF/ELIF/ELSE
- [x] Implement `for_expr()` — FOR with optional STEP
- [x] Implement `while_expr()` — WHILE loop
- [x] Implement `func_def()` — named and anonymous FUN with `->` inline or block body
- [x] Implement `bin_op()` helper for left-associative binary operations
- [x] Implement `try_register` / `reverse` for one-level backtracking
- [x] Raise `InvalidSyntaxError` with descriptive messages on parse failure

---

## Milestone 4 — Runtime & Interpreter
- [x] Implement `RTResult` class with value, error, return, continue, and break signals
- [x] Implement `Value` base class with default illegal-operation stubs
- [x] Implement `Number` value class with full arithmetic, comparison, and logical operations
- [x] Implement `String` value class with concatenation (`+`), repetition (`*`), and index access (`/`)
- [x] Implement `List` value class with append (`+`), remove (`-`), merge (`*`), and index (`/`)
- [x] Implement `BaseFunction`, `Function`, and `BuiltInFunction` classes
- [x] Implement `Context` class for execution scope tracking
- [x] Implement `SymbolTable` with parent-chaining for lexical scoping
- [x] Implement `Interpreter` class using Visitor pattern (`visit_*` methods)
- [x] Implement all visitor methods:
  - [x] `visit_NumberNode`, `visit_StringNode`, `visit_ListNode`
  - [x] `visit_VarAccessNode`, `visit_VarAssignNode`
  - [x] `visit_BinOpNode`, `visit_UnaryOpNode`
  - [x] `visit_IfNode`, `visit_ForNode`, `visit_WhileNode`
  - [x] `visit_FuncDefNode`, `visit_CallNode`
  - [x] `visit_ReturnNode`, `visit_ContinueNode`, `visit_BreakNode`
- [x] Handle division by zero with `RTError`
- [x] Handle out-of-bounds list/string index with `RTError`

---

## Milestone 5 — Built-in Functions
- [x] `PRINT(value)` — print to stdout
- [x] `PRINT_RET(value)` — return value as string
- [x] `INPUT()` — read line from stdin
- [x] `INPUT_INT()` — read and validate integer from stdin
- [x] `CLEAR` / `CLS` — clear terminal screen
- [x] `IS_NUM(value)`, `IS_STR(value)`, `IS_LIST(value)`, `IS_FUN(value)` — type checks
- [x] `APPEND(list, value)` — append element to list
- [x] `POP(list, index)` — remove element at index
- [x] `EXTEND(listA, listB)` — merge two lists
- [x] `LEN(list_or_string)` — return length
- [x] `RUN(filename)` — execute a `.ns` script file
- [x] Register global constants: `NULL`, `TRUE`, `FALSE`, `MATH_PI`

---

## Milestone 6 — Error Handling & UX
- [x] Implement `Error` base class with position-aware formatting
- [x] Implement `IllegalCharError` — unrecognised character in source
- [x] Implement `ExpectedCharError` — incomplete token (e.g. lone `!`)
- [x] Implement `InvalidSyntaxError` — unexpected token during parsing
- [x] Implement `RTError` — runtime error with full traceback generation
- [x] Arrow indicator in error output (via `strings_with_arrows.py`)

---

## Milestone 7 — Testing & Documentation
- [x] Test arithmetic expressions: `3 + 4 * 2`, `(10 - 3) ^ 2`
- [x] Test variable assignment and access: `VAR x = 5`
- [x] Test IF/ELIF/ELSE: single-line and multi-line block forms
- [x] Test FOR loop with and without STEP
- [x] Test WHILE loop with BREAK and CONTINUE
- [x] Test function definition and recursive calls
- [x] Test list operations: create, APPEND, POP, EXTEND, index
- [x] Test string operations: concatenation, repetition, index
- [x] Test error cases: division by zero, undefined variable, wrong arg count
- [x] Write README.md with language overview and usage instructions
- [x] Add code comments to major classes and methods

---

## Future Improvements (Post-Exam)
- [ ] Add dictionary / hash-map data type
- [ ] Add type coercion (e.g. NUM + STR auto-converts)
- [ ] Add multi-line string literals (triple-quote syntax)
- [ ] Add standard library file (`stdlib.ns`)
- [ ] Add import/module system
- [ ] Add proper REPL with history support
- [ ] Add optional static type annotations
- [ ] Improve error recovery (continue parsing after first error)
- [ ] Compile to bytecode instead of tree-walking for better performance
