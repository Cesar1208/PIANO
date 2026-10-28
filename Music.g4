grammar Music;

song: (noteExpr | NEWLINE)+ ;

noteExpr: NOTE (DURATION)? ;

NOTE: [A-G] [b#]? [0-9] ;
DURATION: [0-9]+ ;
NEWLINE: '\r'? '\n' ;
WS : [ \t]+ -> skip ;