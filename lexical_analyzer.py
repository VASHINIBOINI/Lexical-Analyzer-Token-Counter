# Lexical Analyzer and Token Counter

# List of C keywords
keywords = {
    "int", "float", "char", "double", "if", "else",
    "for", "while", "do", "switch", "case", "break",
    "continue", "return", "void", "long", "short",
    "signed", "unsigned", "const", "static", "struct"
}

# Operators
operators = {
    "+", "-", "*", "/", "%", "=",
    "==", "!=", "<", ">", "<=", ">=",
    "++", "--", "+=", "-=", "*=", "/=",
    "&&", "||", "!"
}

# Separators
separators = {
    "(", ")", "{", "}", "[", "]",
    ";", ",", ":"
}


def lexical_analyzer(code):

    # Store tokens
    tokens = []

    # Token counters
    counts = {
        "Keyword": 0,
        "Identifier": 0,
        "Operator": 0,
        "Constant": 0,
        "String Literal": 0,
        "Separator": 0,
        "Special Symbol": 0,
        "Comment": 0
    }

    i = 0

    while i < len(code):

        # Ignore spaces, tabs and new lines
        if code[i].isspace():
            i += 1
            continue

        # -------------------------
        # Single-line comment
        # -------------------------
        if code[i:i + 2] == "//":

            start = i
            i += 2

            while i < len(code) and code[i] != "\n":
                i += 1

            comment = code[start:i]

            tokens.append((comment, "Comment"))
            counts["Comment"] += 1

            continue

        # -------------------------
        # Multi-line comment
        # -------------------------
        if code[i:i + 2] == "/*":

            start = i
            i += 2

            while i < len(code) - 1:
                if code[i:i + 2] == "*/":
                    i += 2
                    break
                i += 1

            comment = code[start:i]

            tokens.append((comment, "Comment"))
            counts["Comment"] += 1

            continue

        # -------------------------
        # String literal
        # -------------------------
        if code[i] == '"':

            start = i
            i += 1

            while i < len(code):

                if code[i] == '"':
                    i += 1
                    break

                i += 1

            string = code[start:i]

            tokens.append((string, "String Literal"))
            counts["String Literal"] += 1

            continue

        # -------------------------
        # Identifier or Keyword
        # -------------------------
        if code[i].isalpha() or code[i] == "_":

            start = i
            i += 1

            while i < len(code):
                if code[i].isalnum() or code[i] == "_":
                    i += 1
                else:
                    break

            word = code[start:i]

            if word in keywords:
                token_type = "Keyword"
            else:
                token_type = "Identifier"

            tokens.append((word, token_type))
            counts[token_type] += 1

            continue

        # -------------------------
        # Number / Constant
        # -------------------------
        if code[i].isdigit():

            start = i
            i += 1

            while i < len(code) and (
                code[i].isdigit() or code[i] == "."
            ):
                i += 1

            number = code[start:i]

            tokens.append((number, "Constant"))
            counts["Constant"] += 1

            continue

        # -------------------------
        # Operators
        # -------------------------

        # Check two-character operators first
        two_character = code[i:i + 2]

        if two_character in operators:

            tokens.append((two_character, "Operator"))
            counts["Operator"] += 1

            i += 2
            continue

        # Check one-character operators
        if code[i] in operators:

            tokens.append((code[i], "Operator"))
            counts["Operator"] += 1

            i += 1
            continue

        # -------------------------
        # Separators
        # -------------------------

        if code[i] in separators:

            tokens.append((code[i], "Separator"))
            counts["Separator"] += 1

            i += 1
            continue

        # -------------------------
        # Special Symbols
        # -------------------------

        if code[i] in "#@~$":

            tokens.append((code[i], "Special Symbol"))
            counts["Special Symbol"] += 1

            i += 1
            continue

        # If character is not recognized
        i += 1

    return tokens, counts


# =====================================
# MAIN PROGRAM
# =====================================

# Open input file
try:

    with open("input.c", "r") as file:
        code = file.read()

except FileNotFoundError:

    print("Error: input.c file not found!")
    print("Please create input.c in the same folder.")
    exit()


# Perform lexical analysis
tokens, counts = lexical_analyzer(code)


# Display tokens
print("\nTOKEN TYPE")
print("-" * 50)

for token, token_type in tokens:

    print(f"{token:<25} {token_type}")


# Display token counts
print("\n" + "-" * 50)
print("TOKEN COUNT")
print("-" * 50)

print("Keywords       :", counts["Keyword"])
print("Identifiers    :", counts["Identifier"])
print("Operators      :", counts["Operator"])
print("Constants      :", counts["Constant"])
print("String Literals:", counts["String Literal"])
print("Separators     :", counts["Separator"])
print("Special Symbols:", counts["Special Symbol"])
print("Comments       :", counts["Comment"])
