# Generated from Music.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MusicParser import MusicParser
else:
    from MusicParser import MusicParser

# This class defines a complete generic visitor for a parse tree produced by MusicParser.

class MusicVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MusicParser#prog.
    def visitProg(self, ctx:MusicParser.ProgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#Canal.
    def visitCanal(self, ctx:MusicParser.CanalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#Clave.
    def visitClave(self, ctx:MusicParser.ClaveContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#Silencio.
    def visitSilencio(self, ctx:MusicParser.SilencioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#Tempo.
    def visitTempo(self, ctx:MusicParser.TempoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#InstrumentoTexto.
    def visitInstrumentoTexto(self, ctx:MusicParser.InstrumentoTextoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#InstrumentoNumero.
    def visitInstrumentoNumero(self, ctx:MusicParser.InstrumentoNumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#NotasLinea.
    def visitNotasLinea(self, ctx:MusicParser.NotasLineaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#NoteExpr.
    def visitNoteExpr(self, ctx:MusicParser.NoteExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#IntExpr.
    def visitIntExpr(self, ctx:MusicParser.IntExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MusicParser#ParensExpr.
    def visitParensExpr(self, ctx:MusicParser.ParensExprContext):
        return self.visitChildren(ctx)



del MusicParser