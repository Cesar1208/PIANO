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
        4,1,13,43,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,1,0,4,0,10,8,0,11,0,12,
        0,11,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,4,1,
        28,8,1,11,1,12,1,29,3,1,32,8,1,1,2,1,2,1,3,1,3,1,3,1,3,1,3,3,3,41,
        8,3,1,3,0,0,4,0,2,4,6,0,0,47,0,9,1,0,0,0,2,31,1,0,0,0,4,33,1,0,0,
        0,6,40,1,0,0,0,8,10,3,2,1,0,9,8,1,0,0,0,10,11,1,0,0,0,11,9,1,0,0,
        0,11,12,1,0,0,0,12,13,1,0,0,0,13,14,5,0,0,1,14,1,1,0,0,0,15,16,5,
        3,0,0,16,32,3,6,3,0,17,18,5,4,0,0,18,32,5,9,0,0,19,32,5,5,0,0,20,
        21,5,6,0,0,21,32,5,10,0,0,22,23,5,7,0,0,23,32,5,9,0,0,24,25,5,7,
        0,0,25,32,5,10,0,0,26,28,3,4,2,0,27,26,1,0,0,0,28,29,1,0,0,0,29,
        27,1,0,0,0,29,30,1,0,0,0,30,32,1,0,0,0,31,15,1,0,0,0,31,17,1,0,0,
        0,31,19,1,0,0,0,31,20,1,0,0,0,31,22,1,0,0,0,31,24,1,0,0,0,31,27,
        1,0,0,0,32,3,1,0,0,0,33,34,5,8,0,0,34,5,1,0,0,0,35,41,5,10,0,0,36,
        37,5,1,0,0,37,38,3,6,3,0,38,39,5,2,0,0,39,41,1,0,0,0,40,35,1,0,0,
        0,40,36,1,0,0,0,41,7,1,0,0,0,4,11,29,31,40
    ]

class MusicParser ( Parser ):

    grammarFileName = "Music.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'('", "')'", "'canal'", "'clave'", "'silencio'", 
                     "'tempo'", "'instrumento'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "CANAL", "CLAVE", 
                      "SILENCIO", "TEMPO", "INSTRUMENTO", "NOTA", "TEXTO", 
                      "INT", "COMENTARIO_LINEA", "COMENTARIO_BLOQUE", "WS" ]

    RULE_prog = 0
    RULE_instruccion = 1
    RULE_notaExpr = 2
    RULE_expr = 3

    ruleNames =  [ "prog", "instruccion", "notaExpr", "expr" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    CANAL=3
    CLAVE=4
    SILENCIO=5
    TEMPO=6
    INSTRUMENTO=7
    NOTA=8
    TEXTO=9
    INT=10
    COMENTARIO_LINEA=11
    COMENTARIO_BLOQUE=12
    WS=13

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MusicParser.EOF, 0)

        def instruccion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicParser.InstruccionContext)
            else:
                return self.getTypedRuleContext(MusicParser.InstruccionContext,i)


        def getRuleIndex(self):
            return MusicParser.RULE_prog

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProg" ):
                listener.enterProg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProg" ):
                listener.exitProg(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProg" ):
                return visitor.visitProg(self)
            else:
                return visitor.visitChildren(self)




    def prog(self):

        localctx = MusicParser.ProgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_prog)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 9 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 8
                self.instruccion()
                self.state = 11 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 504) != 0)):
                    break

            self.state = 13
            self.match(MusicParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstruccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MusicParser.RULE_instruccion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SilencioContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SILENCIO(self):
            return self.getToken(MusicParser.SILENCIO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSilencio" ):
                listener.enterSilencio(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSilencio" ):
                listener.exitSilencio(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSilencio" ):
                return visitor.visitSilencio(self)
            else:
                return visitor.visitChildren(self)


    class TempoContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def TEMPO(self):
            return self.getToken(MusicParser.TEMPO, 0)
        def INT(self):
            return self.getToken(MusicParser.INT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTempo" ):
                listener.enterTempo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTempo" ):
                listener.exitTempo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTempo" ):
                return visitor.visitTempo(self)
            else:
                return visitor.visitChildren(self)


    class ClaveContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CLAVE(self):
            return self.getToken(MusicParser.CLAVE, 0)
        def TEXTO(self):
            return self.getToken(MusicParser.TEXTO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClave" ):
                listener.enterClave(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClave" ):
                listener.exitClave(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClave" ):
                return visitor.visitClave(self)
            else:
                return visitor.visitChildren(self)


    class CanalContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CANAL(self):
            return self.getToken(MusicParser.CANAL, 0)
        def expr(self):
            return self.getTypedRuleContext(MusicParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCanal" ):
                listener.enterCanal(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCanal" ):
                listener.exitCanal(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCanal" ):
                return visitor.visitCanal(self)
            else:
                return visitor.visitChildren(self)


    class InstrumentoNumeroContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INSTRUMENTO(self):
            return self.getToken(MusicParser.INSTRUMENTO, 0)
        def INT(self):
            return self.getToken(MusicParser.INT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInstrumentoNumero" ):
                listener.enterInstrumentoNumero(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInstrumentoNumero" ):
                listener.exitInstrumentoNumero(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrumentoNumero" ):
                return visitor.visitInstrumentoNumero(self)
            else:
                return visitor.visitChildren(self)


    class NotasLineaContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def notaExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MusicParser.NotaExprContext)
            else:
                return self.getTypedRuleContext(MusicParser.NotaExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNotasLinea" ):
                listener.enterNotasLinea(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNotasLinea" ):
                listener.exitNotasLinea(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotasLinea" ):
                return visitor.visitNotasLinea(self)
            else:
                return visitor.visitChildren(self)


    class InstrumentoTextoContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INSTRUMENTO(self):
            return self.getToken(MusicParser.INSTRUMENTO, 0)
        def TEXTO(self):
            return self.getToken(MusicParser.TEXTO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInstrumentoTexto" ):
                listener.enterInstrumentoTexto(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInstrumentoTexto" ):
                listener.exitInstrumentoTexto(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrumentoTexto" ):
                return visitor.visitInstrumentoTexto(self)
            else:
                return visitor.visitChildren(self)



    def instruccion(self):

        localctx = MusicParser.InstruccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_instruccion)
        try:
            self.state = 31
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                localctx = MusicParser.CanalContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 15
                self.match(MusicParser.CANAL)
                self.state = 16
                self.expr()
                pass

            elif la_ == 2:
                localctx = MusicParser.ClaveContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 17
                self.match(MusicParser.CLAVE)
                self.state = 18
                self.match(MusicParser.TEXTO)
                pass

            elif la_ == 3:
                localctx = MusicParser.SilencioContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 19
                self.match(MusicParser.SILENCIO)
                pass

            elif la_ == 4:
                localctx = MusicParser.TempoContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 20
                self.match(MusicParser.TEMPO)
                self.state = 21
                self.match(MusicParser.INT)
                pass

            elif la_ == 5:
                localctx = MusicParser.InstrumentoTextoContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 22
                self.match(MusicParser.INSTRUMENTO)
                self.state = 23
                self.match(MusicParser.TEXTO)
                pass

            elif la_ == 6:
                localctx = MusicParser.InstrumentoNumeroContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 24
                self.match(MusicParser.INSTRUMENTO)
                self.state = 25
                self.match(MusicParser.INT)
                pass

            elif la_ == 7:
                localctx = MusicParser.NotasLineaContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 27 
                self._errHandler.sync(self)
                _alt = 1
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt == 1:
                        self.state = 26
                        self.notaExpr()

                    else:
                        raise NoViableAltException(self)
                    self.state = 29 
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,1,self._ctx)

                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NotaExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MusicParser.RULE_notaExpr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NoteExprContext(NotaExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.NotaExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NOTA(self):
            return self.getToken(MusicParser.NOTA, 0)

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



    def notaExpr(self):

        localctx = MusicParser.NotaExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_notaExpr)
        try:
            localctx = MusicParser.NoteExprContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 33
            self.match(MusicParser.NOTA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MusicParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ParensExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(MusicParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParensExpr" ):
                listener.enterParensExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParensExpr" ):
                listener.exitParensExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParensExpr" ):
                return visitor.visitParensExpr(self)
            else:
                return visitor.visitChildren(self)


    class IntExprContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MusicParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INT(self):
            return self.getToken(MusicParser.INT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIntExpr" ):
                listener.enterIntExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIntExpr" ):
                listener.exitIntExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIntExpr" ):
                return visitor.visitIntExpr(self)
            else:
                return visitor.visitChildren(self)



    def expr(self):

        localctx = MusicParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_expr)
        try:
            self.state = 40
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10]:
                localctx = MusicParser.IntExprContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 35
                self.match(MusicParser.INT)
                pass
            elif token in [1]:
                localctx = MusicParser.ParensExprContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 36
                self.match(MusicParser.T__0)
                self.state = 37
                self.expr()
                self.state = 38
                self.match(MusicParser.T__1)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





