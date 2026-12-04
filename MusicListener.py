# Generated from Music.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MusicParser import MusicParser
else:
    from MusicParser import MusicParser

# This class defines a complete listener for a parse tree produced by MusicParser.
class MusicListener(ParseTreeListener):

    # Enter a parse tree produced by MusicParser#prog.
    def enterProg(self, ctx:MusicParser.ProgContext):
        pass

    # Exit a parse tree produced by MusicParser#prog.
    def exitProg(self, ctx:MusicParser.ProgContext):
        pass


    # Enter a parse tree produced by MusicParser#Canal.
    def enterCanal(self, ctx:MusicParser.CanalContext):
        pass

    # Exit a parse tree produced by MusicParser#Canal.
    def exitCanal(self, ctx:MusicParser.CanalContext):
        pass


    # Enter a parse tree produced by MusicParser#Clave.
    def enterClave(self, ctx:MusicParser.ClaveContext):
        pass

    # Exit a parse tree produced by MusicParser#Clave.
    def exitClave(self, ctx:MusicParser.ClaveContext):
        pass


    # Enter a parse tree produced by MusicParser#Silencio.
    def enterSilencio(self, ctx:MusicParser.SilencioContext):
        pass

    # Exit a parse tree produced by MusicParser#Silencio.
    def exitSilencio(self, ctx:MusicParser.SilencioContext):
        pass


    # Enter a parse tree produced by MusicParser#Tempo.
    def enterTempo(self, ctx:MusicParser.TempoContext):
        pass

    # Exit a parse tree produced by MusicParser#Tempo.
    def exitTempo(self, ctx:MusicParser.TempoContext):
        pass


    # Enter a parse tree produced by MusicParser#InstrumentoTexto.
    def enterInstrumentoTexto(self, ctx:MusicParser.InstrumentoTextoContext):
        pass

    # Exit a parse tree produced by MusicParser#InstrumentoTexto.
    def exitInstrumentoTexto(self, ctx:MusicParser.InstrumentoTextoContext):
        pass


    # Enter a parse tree produced by MusicParser#InstrumentoNumero.
    def enterInstrumentoNumero(self, ctx:MusicParser.InstrumentoNumeroContext):
        pass

    # Exit a parse tree produced by MusicParser#InstrumentoNumero.
    def exitInstrumentoNumero(self, ctx:MusicParser.InstrumentoNumeroContext):
        pass


    # Enter a parse tree produced by MusicParser#NotasLinea.
    def enterNotasLinea(self, ctx:MusicParser.NotasLineaContext):
        pass

    # Exit a parse tree produced by MusicParser#NotasLinea.
    def exitNotasLinea(self, ctx:MusicParser.NotasLineaContext):
        pass


    # Enter a parse tree produced by MusicParser#NoteExpr.
    def enterNoteExpr(self, ctx:MusicParser.NoteExprContext):
        pass

    # Exit a parse tree produced by MusicParser#NoteExpr.
    def exitNoteExpr(self, ctx:MusicParser.NoteExprContext):
        pass


    # Enter a parse tree produced by MusicParser#IntExpr.
    def enterIntExpr(self, ctx:MusicParser.IntExprContext):
        pass

    # Exit a parse tree produced by MusicParser#IntExpr.
    def exitIntExpr(self, ctx:MusicParser.IntExprContext):
        pass


    # Enter a parse tree produced by MusicParser#ParensExpr.
    def enterParensExpr(self, ctx:MusicParser.ParensExprContext):
        pass

    # Exit a parse tree produced by MusicParser#ParensExpr.
    def exitParensExpr(self, ctx:MusicParser.ParensExprContext):
        pass



del MusicParser