# Lexical Analyzer & Token Counter

## 1. Title

Lexical Analyzer & Token Counter

## 2. Objective

The objective of this project is to develop a lexical analyzer using Python that reads a C source-code file and identifies different types of tokens such as keywords, identifiers, operators, constants, string literals, separators, special symbols, and comments.

The program also counts the number of tokens in each category.

## 3. Problem Statement

Develop a program that reads a C source-code file and performs lexical analysis by identifying and counting different types of tokens.

The token categories are:

- Keywords
- Identifiers
- Operators
- Constants
- String Literals
- Separators
- Special Symbols
- Comments

## 4. Algorithm

1. Start the program.
2. Open the `input.c` source-code file.
3. Read the contents of the file.
4. Remove and identify comments.
5. Identify keywords.
6. Identify identifiers.
7. Identify operators.
8. Identify constants and numeric literals.
9. Identify string literals.
10. Identify separators and delimiters.
11. Identify special symbols.
12. Display each token and its token type.
13. Count the number of tokens in each category.
14. Display the token counts.
15. Stop the program.

## 5. Source Code

The source code is available in:

`lexical_analyzer.py`

The input C program is available in:

`input.c`

## 6. Sample Input

```c
int sum = a + b;
float average = sum / 2.0;

// Calculate average
if (average > 50)
printf("Pass");
```

## 7. Sample Output

```text
TOKEN TYPE
--------------------------------------------------
int                       Keyword
sum                       Identifier
=                         Operator
a                         Identifier
+                         Operator
b                         Identifier
;                         Separator
float                     Keyword
average                   Identifier
=                         Operator
sum                       Identifier
/                         Operator
2.0                       Constant
;                         Separator
// Calculate average      Comment
if                        Keyword
(                         Separator
average                   Identifier
>                         Operator
50                        Constant
)                         Separator
printf                    Identifier
(                         Separator
"Pass"                    String Literal
)                         Separator
;                         Separator

--------------------------------------------------
TOKEN COUNT
--------------------------------------------------
Keywords       : 3
Identifiers    : 7
Operators      : 5
Constants      : 2
String Literals: 1
Separators     : 7
Special Symbols: 0
Comments       : 1
```

## 8. Token Classification

| Token | Type |
|---|---|
| int | Keyword |
| sum | Identifier |
| = | Operator |
| a | Identifier |
| + | Operator |
| b | Identifier |
| ; | Separator |
| float | Keyword |
| average | Identifier |
| / | Operator |
| 2.0 | Constant |
| // Calculate average | Comment |
| if | Keyword |
| ( ) | Separator |
| > | Operator |
| 50 | Constant |
| printf | Identifier |
| "Pass" | String Literal |

## 9. Test Cases

### Test Case 1

Input:

```c
int a = 10;
```

Expected token types:

- `int` → Keyword
- `a` → Identifier
- `=` → Operator
- `10` → Constant
- `;` → Separator

### Test Case 2

Input:

```c
float x = 25.5;
```

Expected token types:

- `float` → Keyword
- `x` → Identifier
- `=` → Operator
- `25.5` → Constant
- `;` → Separator

### Test Case 3

Input:

```c
// This is a comment
printf("Hello");
```

Expected token types:

- `// This is a comment` → Comment
- `printf` → Identifier
- `(` → Separator
- `"Hello"` → String Literal
- `)` → Separator
- `;` → Separator

## 10. Conclusion

The Lexical Analyzer & Token Counter successfully reads a C source-code file, identifies different types of tokens, and counts them. This project demonstrates the basic concepts of lexical analysis and token classification used in compiler design.
