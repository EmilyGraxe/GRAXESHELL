from basic import Lexer

text = """
VAR x = 10
VAR y = 20

FUN add(a, b) -> a + b

IF x < y THEN
    add(x, y)
ELSE
    0
END

FOR i = 0 TO 5 STEP 1 THEN
    i
END

WHILE x < 100 THEN
    VAR x = x + 1
END

[1, 2, 3, 4]
"""

lexer = Lexer("<stdin>", text)
tokens, error = lexer.make_tokens()

if error:
    print(error.as_string())
else:
    for token in tokens:
        print(token)