# Generated from Music.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,4,15,2,0,7,0,2,1,7,1,1,0,1,0,4,0,7,8,0,11,0,12,0,8,1,1,1,1,3,
        1,13,8,1,1,1,0,0,2,0,2,0,0,15,0,6,1,0,0,0,2,10,1,0,0,0,4,7,3,2,1,
        0,5,7,5,3,0,0,6,4,1,0,0,0,6,5,1,0,0,0,7,8,1,0,0,0,8,6,1,0,0,0,8,
        9,1,0,0,0,9,1,1,0,0,0,10,12,5,1,0,0,11,13,5,2,0,0,12,11,1,0,0,0,
        12,13,1,0,0,0,13,3,1,0,0,0,3,6,8,12
    ]

class MusicParser ( Parser ):

    grammarFileName = "Music.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [  ]

    symbolicNames = [ "<INVALID>", "NOTE", "DURATION", "NEWLINE", "WS" ]

    RULE_song = 0
    RULE_noteExpr = 1

    ruleNames =  [ "song", "noteExpr" ]

    EOF = Token.EOF
    NOTE=1
    DURATION=2
    NEWLINE=3
    WS=4

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class SongContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def noteExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicParser.NoteExprContext)
            else:
                return self.getTypedRuleContext(MusicParser.NoteExprContext,i)


        def NEWLINE(self, i:int=None):
            if i is None:
                return self.getTokens(MusicParser.NEWLINE)
            else:
                return self.getToken(MusicParser.NEWLINE, i)

        def getRuleIndex(self):
            return MusicParser.RULE_song

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSong" ):
                listener.enterSong(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSong" ):
                listener.exitSong(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSong" ):
                return visitor.visitSong(self)
            else:
                return visitor.visitChildren(self)




    def song(self):

        localctx = MusicParser.SongContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_song)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 6 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 6
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [1]:
                    self.state = 4
                    self.noteExpr()
                    pass
                elif token in [3]:
                    self.state = 5
                    self.match(MusicParser.NEWLINE)
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 8 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==1 or _la==3):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NoteExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOTE(self):
            return self.getToken(MusicParser.NOTE, 0)

        def DURATION(self):
            return self.getToken(MusicParser.DURATION, 0)

        def getRuleIndex(self):
            return MusicParser.RULE_noteExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNoteExpr" ):
                listener.enterNoteExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNoteExpr" ):
                listener.exitNoteExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNoteExpr" ):
                return visitor.visitNoteExpr(self)
            else:
                return visitor.visitChildren(self)




    def noteExpr(self):

        localctx = MusicParser.NoteExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_noteExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 10
            self.match(MusicParser.NOTE)
            self.state = 12
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==2:
                self.state = 11
                self.match(MusicParser.DURATION)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





