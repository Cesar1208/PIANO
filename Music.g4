grammar Music;

prog
    : instruccion+ EOF
    ;

instruccion
    : CANAL expr          # Canal
    | CLAVE TEXTO         # Clave
    | SILENCIO            # Silencio
    | TEMPO INT           # Tempo
    | INSTRUMENTO TEXTO   # InstrumentoTexto
    | INSTRUMENTO INT     # InstrumentoNumero
    | notaExpr+           # NotasLinea
    ;

notaExpr
    : NOTA              # NoteExpr
    ;

expr
    : INT               # IntExpr
    | '(' expr ')'      # ParensExpr
    ;

CANAL       : 'canal' ;
CLAVE       : 'clave' ;
SILENCIO    : 'silencio' ;
TEMPO       : 'tempo' ;
INSTRUMENTO : 'instrumento' ;

NOTA
    : [A-Ga-g] ('#' | 'b')? [0-8]
    ;

TEXTO
    : '"' (~["\r\n])* '"'
    ;

INT
    : [0-9]+
    ;

COMENTARIO_LINEA
    : '//' ~[\r\n]* -> skip
    ;

COMENTARIO_BLOQUE
    : '###' .*? '###' -> skip
    ;

WS
    : [ \t\r\n]+ -> skip
    ;
