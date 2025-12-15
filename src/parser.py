import ply.yacc as yacc
from lexer import tokens

# Грамматика
def p_config(p):
    '''
    config : statements
    '''
    p[0] = p[1]

def p_statements(p):
    '''
    statements : statement
               | statements statement
    '''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[2]]

def p_statement_const(p):
    '''
    statement : IDENTIFIER IS expression
    '''
    p[0] = ('const', p[1], p[3])

def p_statement_array(p):
    '''
    statement : array
    '''
    p[0] = ('array', p[1])

def p_expression(p):
    '''
    expression : value
               | const_expr
    '''
    p[0] = p[1]

def p_value(p):
    '''
    value : FLOAT
          | INTEGER
          | array
    '''
    p[0] = p[1]

def p_array(p):
    '''
    array : LBRACE values RBRACE
    '''
    p[0] = p[2]

def p_values(p):
    '''
    values : value
           | values COMMA value
    '''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[3]]

def p_const_expr(p):
    '''
    const_expr : CONST_EXPR
    '''
    p[0] = ('const_expr', p[1])

def p_error(p):
    if p:
        print(f"Syntax error at '{p.value}'")
    else:
        print("Syntax error at EOF")

parser = yacc.yacc()