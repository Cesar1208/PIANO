# Generated from Music.g4 by ANTLR 4.13.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


def serializedATN():
    return [
        4,0,4,32,6,-1,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,1,0,1,0,3,0,12,8,0,
        1,0,1,0,1,1,4,1,17,8,1,11,1,12,1,18,1,2,3,2,22,8,2,1,2,1,2,1,3,4,
        3,27,8,3,11,3,12,3,28,1,3,1,3,0,0,4,1,1,3,2,5,3,7,4,1,0,4,1,0,65,
        71,2,0,35,35,98,98,1,0,48,57,2,0,9,9,32,32,35,0,1,1,0,0,0,0,3,1,
        0,0,0,0,5,1,0,0,0,0,7,1,0,0,0,1,9,1,0,0,0,3,16,1,0,0,0,5,21,1,0,
        0,0,7,26,1,0,0,0,9,11,7,0,0,0,10,12,7,1,0,0,11,10,1,0,0,0,11,12,
        1,0,0,0,12,13,1,0,0,0,13,14,7,2,0,0,14,2,1,0,0,0,15,17,7,2,0,0,16,
        15,1,0,0,0,17,18,1,0,0,0,18,16,1,0,0,0,18,19,1,0,0,0,19,4,1,0,0,
        0,20,22,5,13,0,0,21,20,1,0,0,0,21,22,1,0,0,0,22,23,1,0,0,0,23,24,
        5,10,0,0,24,6,1,0,0,0,25,27,7,3,0,0,26,25,1,0,0,0,27,28,1,0,0,0,
        28,26,1,0,0,0,28,29,1,0,0,0,29,30,1,0,0,0,30,31,6,3,0,0,31,8,1,0,
        0,0,5,0,11,18,21,28,1,6,0,0
    ]

class MusicLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    NOTE = 1
    DURATION = 2
    NEWLINE = 3
    WS = 4

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
 ]

    symbolicNames = [ "<INVALID>",
            "NOTE", "DURATION", "NEWLINE", "WS" ]

    ruleNames = [ "NOTE", "DURATION", "NEWLINE", "WS" ]

    grammarFileName = "Music.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


