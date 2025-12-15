import ply.lex as lex

tokens = (
    'NUMBER',
    'IDENTIFIER',
    'LBRACE',
    'RBRACE',
    'COMMA',
    'IS',
    'CONST_EXPR',
    'PLUS',
    'LPAREN',
    'RPAREN',
    'FLOAT',
    'INTEGER',
)

# Регулярные выражения для токенов
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_COMMA = r','
t_PLUS = r'\+'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_ignore = ' \t\n'

def t_FLOAT(t):
    r'[+-]?\d+\.\d+'
    t.value = float(t.value)
    return t

def t_INTEGER(t):
    r'[+-]?\d+'
    t.value = int(t.value)
    return t

def t_CONST_EXPR(t):
    r'\#\[[^\]]+\]'
    t.value = t.value[2:-1]  # Убираем #[ и ]
    return t

def t_IS(t):
    r'is\b'
    return t

def t_IDENTIFIER(t):
    r'[a-z][a-z0-9_]*'
    return t

def t_error(t):
    print(f"Illegal character '{t.value[0]}'")
    t.lexer.skip(1)

# Создаем лексер
lexer = lex.lex()